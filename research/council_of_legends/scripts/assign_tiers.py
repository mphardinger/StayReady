"""Stage 3 -- assign tiers FROM measured_words and write the registry files.

Tier is an output. Nothing here accepts a preassigned tier.
NOTHING IS DROPPED: every measured figure lands in exactly one of A/B/C, and every
figure that could not be measured lands in the unmeasured file with a reason.

Usage:
    python assign_tiers.py --config config.json
    python assign_tiers.py --selftest
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from col_common import JsonlCheckpoint, load_config, resolve_path  # noqa: E402


def assign_tier(measured_words: int, cfg: dict) -> str:
    t = cfg["tiers"]
    if measured_words < t["tier_c_max_exclusive"]:
        return "C"
    if measured_words < t["tier_b_max_exclusive"]:
        return "B"
    return "A"


def boundary_note(measured_words: int, cfg: dict) -> str:
    """A figure near a boundary is logged ONCE, in the tier the number puts him in,
    with the proximity noted. It is never listed twice."""
    t = cfg["tiers"]
    pct = t.get("boundary_proximity_pct", 10) / 100.0
    notes = []
    for name, edge in (("50k", t["tier_c_max_exclusive"]),
                       ("250k", t["tier_b_max_exclusive"])):
        if edge * (1 - pct) <= measured_words <= edge * (1 + pct):
            side = "below" if measured_words < edge else "at/above"
            notes.append(f"within {t['boundary_proximity_pct']}% of the {name} "
                         f"boundary ({side}); tier assigned from the number, not judgment")
    return "; ".join(notes)


def is_measurable(rec: dict) -> tuple[bool, str]:
    if rec.get("method") == "ESTIMATED":
        return False, "no downloadable full text; nothing was counted"
    if not rec.get("measured_words"):
        return False, "measured_words is zero after apparatus and index exclusion"
    errs = rec.get("errors") or []
    if errs and not rec.get("measured_words"):
        return False, f"download errors: {errs[0]}"
    return True, ""


HEADER = """# {title}

Run date: {run_date}
Tier boundary: {boundary}
Source: measurements_{run_date}.jsonl (Stage 2), assigned by assign_tiers.py

CORRECTIONS: {corrections}

Every number below carries its method label. A number without a label is a bug.
`corpus_scope` SET-TOTAL means the source did not mark author per document, so
letters written TO the figure are inside the number. A SET-TOTAL is never a corpus
number; it is an upper bound.

| Figure | Measured words | Method | Coverage | Scope | Concentration | Boundary |
|---|---:|---|---:|---|---:|---|
"""


def write_tier_file(path: Path, title: str, boundary: str, rows: list[dict],
                    cfg: dict, corrections: str) -> None:
    lines = [HEADER.format(title=title, run_date=cfg.get("run_date", "undated"),
                           boundary=boundary, corrections=corrections)]
    for r in sorted(rows, key=lambda x: -x.get("measured_words", 0)):
        lines.append(
            "| {name} | {mw:,} | {method} | {cov:.2f} | {scope} | {conc:.1f}% | {bn} |".format(
                name=r.get("name") or r.get("qid") or "(unnamed)",
                mw=r.get("measured_words", 0), method=r.get("method", "?"),
                cov=r.get("coverage", 0.0),
                scope=r.get("corpus_scope", "?"),
                conc=r.get("concentration_pct", 0.0),
                bn=boundary_note(r.get("measured_words", 0), cfg) or "-",
            )
        )
    lines.append(f"\nFigures in this tier: {len(rows)}\n")
    path.write_text("\n".join(lines), encoding="utf-8")


def run_stage3(cfg: dict, corrections: str = "none.") -> dict:
    src = JsonlCheckpoint(resolve_path(cfg, "measurements_file"), "qid")
    buckets: dict[str, list[dict]] = {"A": [], "B": [], "C": []}
    unmeasured: list[tuple[dict, str]] = []

    for rec in src.read_all():
        ok, reason = is_measurable(rec)
        if not ok:
            unmeasured.append((rec, reason))
            continue
        buckets[assign_tier(rec["measured_words"], cfg)].append(rec)

    write_tier_file(resolve_path(cfg, "tier_a_file"),
                    "COL Tier A -- Deep Corpus", "250,000 measured words and above",
                    buckets["A"], cfg, corrections)
    write_tier_file(resolve_path(cfg, "tier_b_file"),
                    "COL Tier B -- Mid Corpus", "50,000 to 250,000 measured words",
                    buckets["B"], cfg, corrections)
    write_tier_file(resolve_path(cfg, "tier_c_file"),
                    "COL Tier C -- Floor Corpus", "under 50,000 measured words",
                    buckets["C"], cfg, corrections)

    up = resolve_path(cfg, "unmeasured_file")
    lines = [f"# COL Unmeasured -- {cfg.get('run_date')}\n",
             f"\nCORRECTIONS: {corrections}\n",
             "\nEnumerated but not measured. Nothing is dropped: a figure who does "
             "not fit a tier appears here with a reason.\n\n",
             "| Figure | Reason not measured |\n|---|---|\n"]
    for rec, reason in unmeasured:
        lines.append(f"| {rec.get('name') or rec.get('qid')} | {reason} |\n")
    lines.append(f"\nFigures unmeasured: {len(unmeasured)}\n")
    up.write_text("".join(lines), encoding="utf-8")

    return {"A": len(buckets["A"]), "B": len(buckets["B"]),
            "C": len(buckets["C"]), "unmeasured": len(unmeasured)}


def _selftest() -> int:
    cfg = {"tiers": {"tier_c_max_exclusive": 50000, "tier_b_max_exclusive": 250000,
                     "boundary_proximity_pct": 10, "reference_only_max_words": 30000}}
    fails = []

    def ck(label, got, want):
        if got == want:
            print(f"  PASS  {label}")
        else:
            print(f"  FAIL  {label}: {got!r} != {want!r}")
            fails.append(label)

    print("assign_tiers selftest")
    ck("0 -> C", assign_tier(0, cfg), "C")
    ck("49,999 -> C", assign_tier(49_999, cfg), "C")
    ck("50,000 -> B (boundary is inclusive-low)", assign_tier(50_000, cfg), "B")
    ck("249,999 -> B", assign_tier(249_999, cfg), "B")
    ck("250,000 -> A", assign_tier(250_000, cfg), "A")
    ck("1,000,000 -> A", assign_tier(1_000_000, cfg), "A")
    ck("near-50k flagged", bool(boundary_note(48_000, cfg)), True)
    ck("mid-range not flagged", boundary_note(150_000, cfg), "")
    ck("estimated is unmeasurable",
       is_measurable({"method": "ESTIMATED", "measured_words": 0})[0], False)
    ck("measured is measurable",
       is_measurable({"method": "MEASURED", "measured_words": 60_000})[0], True)
    print("PASSED" if not fails else f"FAILED ({len(fails)})")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="COL Stage 3 tier assignment")
    ap.add_argument("--config")
    ap.add_argument("--corrections", default="none.")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return _selftest()
    counts = run_stage3(load_config(args.config), args.corrections)
    print(f"Tier A={counts['A']} B={counts['B']} C={counts['C']} "
          f"unmeasured={counts['unmeasured']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
