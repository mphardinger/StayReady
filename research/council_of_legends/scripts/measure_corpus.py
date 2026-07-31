"""Stage 2 -- download, strip, separate apparatus, and COUNT.

Counts. Does not estimate anything it could have downloaded.

The text-processing core (boilerplate stripping, apparatus separation, index-volume
detection, word counting) is pure and offline-testable; see tests/test_measure_corpus.py.
The download layer is a thin shell around it.

Usage:
    python measure_corpus.py --config config.json                 # full stage 2
    python measure_corpus.py --selftest                           # offline reproduction test
    python measure_corpus.py --count-file PATH [--title TITLE]    # measure one local file
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from col_common import (  # noqa: E402
    Heartbeat, JsonlCheckpoint, PolicyDenied, QuotaError,
    http_get, load_config, resolve_path,
)

# ------------------------------------------------------ boilerplate

# Gutenberg has used several marker forms across its history. Match all of them.
GUT_START = re.compile(
    r"^\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*\s*$",
    re.IGNORECASE | re.MULTILINE,
)
GUT_END = re.compile(
    r"^\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG EBOOK.*?\*\*\*\s*$",
    re.IGNORECASE | re.MULTILINE,
)
GUT_SMALLPRINT = re.compile(
    r"^\*END\*\s*THE SMALL PRINT.*$", re.IGNORECASE | re.MULTILINE
)

# Apparatus headings. Structurally detectable only -- a heading on its own line.
APPARATUS_HEADINGS = [
    "introduction", "introductory note", "preface", "editor's preface",
    "editors' preface", "editor's note", "editorial note", "editorial method",
    "foreword", "publisher's note", "translator's note", "translator's preface",
    "note on the text", "textual note", "acknowledgments", "acknowledgements",
    "index", "general index", "index of names", "bibliography",
    "list of illustrations", "illustrations", "contents", "table of contents",
    "chronology", "biographical note", "biographical sketch", "memoir of the author",
    "life of the author", "appendix", "appendices", "editorial notes", "notes",
    "abbreviations", "glossary", "errata", "colophon",
]
_HEADING_RE = re.compile(
    r"^[\s]{0,8}(?:(?:chapter|part|section)\s+)?"
    r"(?P<title>" + "|".join(re.escape(h) for h in APPARATUS_HEADINGS) + r")"
    r"[\s.:;,\-—]*$",
    re.IGNORECASE,
)

# A heading that resumes the figure's own text after an apparatus block.
_BODY_RESUME_RE = re.compile(
    r"^[\s]{0,8}(?:chapter|book|part|letter|volume|section|essay|speech|address|"
    r"diary|journal|to\s+[A-Z]|from\s+[A-Z])\b.{0,80}$",
    re.IGNORECASE,
)

# Gutenberg-style inline footnote blocks are editorial apparatus.
_FOOTNOTE_BLOCK_RE = re.compile(
    r"\[Footnote[^\]]{0,4000}\]", re.IGNORECASE | re.DOTALL
)

_INDEX_VOLUME_TITLE_RE = re.compile(
    r"\b(general\s+index|index\s+volume|cumulative\s+index|"
    r"index\s+to\s+(?:the\s+)?(?:volumes?|papers|works|writings)|"
    r"volume\s+\w+\s*[:.\-]\s*index)\b",
    re.IGNORECASE,
)

_WORD_RE = re.compile(r"[^\W\d_]+(?:['’-][^\W\d_]+)*|\d+(?:[.,]\d+)*", re.UNICODE)


def count_words(text: str) -> int:
    """Count word tokens. Punctuation-only and whitespace runs are not words."""
    return len(_WORD_RE.findall(text or ""))


def strip_gutenberg_boilerplate(text: str) -> tuple[str, int]:
    """Return (body_text, boilerplate_words_removed).

    Removes the Gutenberg header and license footer. If markers are absent the text
    is returned unchanged -- never guess a boundary that is not marked.
    """
    original_words = count_words(text)
    body = text

    start_match = None
    for m in GUT_START.finditer(body):
        start_match = m  # last START marker wins; the header can quote the phrase
    if start_match:
        body = body[start_match.end():]
    else:
        sp = None
        for m in GUT_SMALLPRINT.finditer(body):
            sp = m
        if sp:
            body = body[sp.end():]

    end_match = GUT_END.search(body)
    if end_match:
        body = body[: end_match.start()]

    body = body.strip("\n")
    return body, original_words - count_words(body)


def is_index_volume(title: str, text: str = "") -> bool:
    """An index volume is apparatus, not the figure's words. Exclude entirely."""
    if title and _INDEX_VOLUME_TITLE_RE.search(title):
        return True
    if text:
        head = text[:6000]
        # A real index is dominated by 'Name, 12, 44, 301' lines.
        lines = [ln for ln in head.splitlines() if ln.strip()]
        if len(lines) >= 20:
            pagey = sum(
                1 for ln in lines
                if re.search(r",\s*\d+(\s*[,-]\s*\d+)*\s*\.?\s*$", ln.strip())
            )
            if pagey / len(lines) > 0.6:
                return True
    return False


@dataclass
class WorkMeasurement:
    """One work, counted. Apparatus never folded into the figure's number."""
    work_id: str = ""
    title: str = ""
    source: str = ""
    url: str = ""
    measured_words: int = 0
    apparatus_words: int = 0
    boilerplate_words: int = 0
    excluded_as_index_volume: bool = False
    apparatus_sections: list = field(default_factory=list)
    notes: list = field(default_factory=list)


def separate_apparatus(body: str) -> tuple[str, str, list[str]]:
    """Split body into (figure_text, apparatus_text, section_labels).

    Detects apparatus only where it is STRUCTURALLY marked -- a recognised heading
    alone on a line, or a bracketed footnote block. Prose that merely discusses an
    introduction is not apparatus. Where structure is absent, text stays with the
    figure and the caller labels the result SET-TOTAL rather than guessing.
    """
    apparatus_chunks: list[str] = []
    labels: list[str] = []

    # 1. Bracketed footnote blocks, wherever they sit.
    def _grab_footnote(m: re.Match) -> str:
        apparatus_chunks.append(m.group(0))
        return "\n"

    body = _FOOTNOTE_BLOCK_RE.sub(_grab_footnote, body)
    if apparatus_chunks:
        labels.append(f"footnote blocks x{len(apparatus_chunks)}")

    # 2. Heading-delimited apparatus sections.
    lines = body.splitlines()
    kept: list[str] = []
    current: list[str] = []
    in_apparatus = False
    current_label = ""

    for line in lines:
        head = _HEADING_RE.match(line)
        if head:
            if in_apparatus and current:
                apparatus_chunks.append("\n".join(current))
                current = []
            in_apparatus = True
            current_label = head.group("title").strip().lower()
            labels.append(current_label)
            continue
        if in_apparatus and _BODY_RESUME_RE.match(line):
            if current:
                apparatus_chunks.append("\n".join(current))
                current = []
            in_apparatus = False
            current_label = ""
            kept.append(line)
            continue
        (current if in_apparatus else kept).append(line)

    if current:
        apparatus_chunks.append("\n".join(current))

    return "\n".join(kept), "\n\n".join(apparatus_chunks), labels


def measure_text(raw_text: str, title: str = "") -> WorkMeasurement:
    """The whole per-work pipeline, pure and offline-testable."""
    out = WorkMeasurement(title=title)

    body, boiler = strip_gutenberg_boilerplate(raw_text)
    out.boilerplate_words = boiler

    if is_index_volume(title, body):
        out.excluded_as_index_volume = True
        out.apparatus_words = count_words(body)
        out.measured_words = 0
        out.notes.append("EXCLUDED: index volume is apparatus, not the figure's words")
        return out

    figure_text, apparatus_text, labels = separate_apparatus(body)
    out.measured_words = count_words(figure_text)
    out.apparatus_words = count_words(apparatus_text)
    out.apparatus_sections = labels
    return out


# ------------------------------------------------------------- stage 2


def measure_figure(candidate: dict, cfg: dict) -> dict:
    """Download every reachable work for one candidate and count."""
    works: list[WorkMeasurement] = []
    errors: list[str] = []
    known = candidate.get("known_work_count") or len(candidate.get("works", []))

    for work in candidate.get("works", []):
        url = work.get("text_url")
        if not url:
            errors.append(f"no text url: {work.get('work_id')}")
            continue
        try:
            status, payload = http_get(url, cfg)
            if status != 200:
                errors.append(f"HTTP {status}: {url}")
                continue
            wm = measure_text(payload.decode("utf-8", errors="replace"),
                              work.get("title", ""))
            wm.work_id = work.get("work_id", "")
            wm.source = work.get("source", "")
            wm.url = url
            works.append(wm)
        except PolicyDenied as exc:
            errors.append(f"POLICY_DENIED (not retried, not rerouted): {exc}")
        except QuotaError as exc:
            errors.append(f"QUOTA: {exc}")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"ERROR: {type(exc).__name__}: {exc}")

    counted = [w for w in works if not w.excluded_as_index_volume]
    measured_words = sum(w.measured_words for w in counted)
    apparatus_words = sum(w.apparatus_words for w in works)
    obtained = len(counted)
    coverage = (obtained / known) if known else 0.0

    if obtained == 0:
        method = "ESTIMATED"
    elif coverage >= 0.95:
        method = "MEASURED"
    else:
        method = "PARTIAL"

    largest = max((w.measured_words for w in counted), default=0)
    concentration = (largest / measured_words * 100) if measured_words else 0.0

    return {
        "qid": candidate.get("qid"),
        "name": candidate.get("name"),
        "measured_words": measured_words,
        "apparatus_words": apparatus_words,
        "coverage": round(coverage, 4),
        "works_obtained": obtained,
        "works_known": known,
        "method": method,
        # Author-per-document marking is what distinguishes these. The enumerator
        # sets author_marked; absent it, a collected-papers set is SET-TOTAL and
        # says so plainly rather than passing set totals off as corpus numbers.
        "corpus_scope": "CORPUS-ONLY" if candidate.get("author_marked") else "SET-TOTAL",
        "concentration_pct": round(concentration, 1),
        "works": [asdict(w) for w in works],
        "errors": errors,
    }


def run_stage2(cfg: dict) -> None:
    candidates_path = resolve_path(cfg, "candidates_file")
    out_path = resolve_path(cfg, "measurements_file")
    hb = Heartbeat(resolve_path(cfg, "heartbeat_file"), "stage2")

    if not candidates_path.exists():
        raise SystemExit(
            f"no candidates file at {candidates_path} -- run enumerate_sources.py first"
        )

    src = JsonlCheckpoint(candidates_path, "qid")
    dst = JsonlCheckpoint(out_path, "qid")
    done = dst.existing_keys()  # resume from the last durable record
    every = cfg["heartbeat"]["stage2_every_n_figures"]

    n = 0
    with dst:
        for cand in src.read_all():
            key = str(cand.get("qid"))
            if key in done:
                continue
            try:
                dst.append(measure_figure(cand, cfg))
            except Exception as exc:  # noqa: BLE001
                hb.errors += 1
                dst.append({"qid": key, "name": cand.get("name"),
                            "method": "ESTIMATED", "measured_words": 0,
                            "errors": [f"FATAL: {type(exc).__name__}: {exc}"]})
            n += 1
            if n % every == 0:
                hb.beat(n)
    hb.beat(n, note="stage2-complete")


# ------------------------------------------------------------- selftest


def _selftest() -> int:
    """Reproduction test against fixtures with known answers. No network."""
    from test_measure_corpus import main as test_main
    return test_main()


def main() -> int:
    ap = argparse.ArgumentParser(description="COL Stage 2 corpus measurement")
    ap.add_argument("--config")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--count-file")
    ap.add_argument("--title", default="")
    args = ap.parse_args()

    if args.selftest:
        sys.path.insert(0, str(Path(__file__).resolve().parent / "tests"))
        return _selftest()

    if args.count_file:
        raw = Path(args.count_file).read_text(encoding="utf-8", errors="replace")
        wm = measure_text(raw, args.title)
        print(f"title:            {wm.title or '(none)'}")
        print(f"measured_words:   {wm.measured_words}")
        print(f"apparatus_words:  {wm.apparatus_words}")
        print(f"boilerplate:      {wm.boilerplate_words}")
        print(f"index volume:     {wm.excluded_as_index_volume}")
        print(f"apparatus found:  {', '.join(wm.apparatus_sections) or '(none)'}")
        return 0

    run_stage2(load_config(args.config))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
