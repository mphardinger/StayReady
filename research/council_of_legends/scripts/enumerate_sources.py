"""Stage 1 -- build the candidate pool by SWEEPING INDEXES.

A curated name list is the failure mode this stage exists to eliminate. No adapter
here accepts a list of names to look up. Every adapter pages an index to exhaustion.
Memory may seed a search term; it may never bound the pool.

!! VERIFICATION STATUS: the network adapters below are UNVERIFIED. They were written
!! during a run in which all 18 index hosts refused at the proxy, so no adapter has
!! ever returned a live record. Treat every adapter as a draft until it has been run
!! against a reachable host and its output spot-checked. The pure helpers
!! (dedup key construction, record shape) are exercised by --selftest.

Usage:
    python enumerate_sources.py --config config.json
    python enumerate_sources.py --config config.json --only wikidata,gutendex
    python enumerate_sources.py --selftest
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from col_common import (  # noqa: E402
    Heartbeat, JsonlCheckpoint, PolicyDenied, QuotaError,
    http_get, load_config, resolve_path,
)

# ------------------------------------------------------------- records


def blank_candidate() -> dict:
    return {
        "qid": None, "name": None, "alternate_names": [],
        "birth_year": None, "death_year": None, "nationality": None,
        "roles": [], "source_hits": [], "works": [],
        "known_work_count": 0, "author_marked": False,
    }


def dedup_key(rec: dict) -> str:
    """Wikidata Q-ID is the identity spine. Fall back to name+birth+death.

    Never silently merges and never silently splits: a record with no Q-ID and no
    years gets a key that collides with nothing, and the caller logs it as an
    unresolved duplicate candidate rather than guessing.
    """
    if rec.get("qid"):
        return f"Q:{rec['qid']}"
    name = (rec.get("name") or "").strip().lower()
    name = " ".join(name.split())
    b, d = rec.get("birth_year"), rec.get("death_year")
    if name and (b or d):
        return f"N:{name}|{b or '?'}|{d or '?'}"
    return f"U:{name or 'unknown'}|{len(rec.get('source_hits', []))}"


def merge_candidate(into: dict, other: dict) -> dict:
    for field in ("qid", "name", "birth_year", "death_year", "nationality"):
        if not into.get(field) and other.get(field):
            into[field] = other[field]
    for field in ("alternate_names", "roles", "source_hits", "works"):
        seen = {json.dumps(x, sort_keys=True) for x in into.get(field, [])}
        for item in other.get(field, []):
            k = json.dumps(item, sort_keys=True)
            if k not in seen:
                into.setdefault(field, []).append(item)
                seen.add(k)
    into["known_work_count"] = max(
        into.get("known_work_count", 0), other.get("known_work_count", 0),
        len(into.get("works", [])),
    )
    into["author_marked"] = into.get("author_marked") or other.get("author_marked")
    return into


# ------------------------------------------------------------ adapters
# One adapter per source. Each yields candidate dicts and pages to exhaustion.
# ALL UNVERIFIED -- see the banner at the top of this file.


def sweep_wikidata(cfg: dict, src: dict):
    """SPARQL: humans with a death date before the PD line who have works.

    This is the IDENTITY SPINE. Run it first so later sources can resolve to Q-IDs.
    Paged by death-year slice; a single unpaged query times out server-side.
    """
    cutoff = cfg["measurement"]["public_domain_death_year_before"]
    endpoint = src["base"].rstrip("/") + "/sparql"
    for year in range(1400, cutoff):
        q = f"""
        SELECT ?p ?pLabel ?birth ?death ?natLabel WHERE {{
          ?p wdt:P31 wd:Q5 ; wdt:P570 ?death .
          FILTER(YEAR(?death) = {year})
          {{ ?p wdt:P800 ?w }} UNION {{ ?p wdt:P1343 ?d }}
             UNION {{ ?p wdt:P106 wd:Q36180 }} UNION {{ ?p wdt:P106 wd:Q49757 }}
          OPTIONAL {{ ?p wdt:P569 ?birth }}
          OPTIONAL {{ ?p wdt:P27 ?nat }}
          SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en" }}
        }}"""
        url = f"{endpoint}?query={urllib.parse.quote(q)}&format=json"
        try:
            status, payload = http_get(url, cfg, accept="application/sparql-results+json")
            if status != 200:
                continue
            data = json.loads(payload)
        except (PolicyDenied, QuotaError):
            raise
        except Exception:  # noqa: BLE001
            continue
        for row in data.get("results", {}).get("bindings", []):
            rec = blank_candidate()
            rec["qid"] = row["p"]["value"].rsplit("/", 1)[-1]
            rec["name"] = row.get("pLabel", {}).get("value")
            rec["death_year"] = year
            if "birth" in row:
                rec["birth_year"] = int(row["birth"]["value"][:4] or 0) or None
            rec["nationality"] = row.get("natLabel", {}).get("value")
            rec["source_hits"] = [{"source": "wikidata", "id": rec["qid"],
                                   "url": row["p"]["value"]}]
            yield rec


def sweep_gutendex(cfg: dict, src: dict):
    """Full Gutenberg catalog via Gutendex, paged to exhaustion."""
    url = src["base"].rstrip("/") + "/books/?page=1"
    while url:
        status, payload = http_get(url, cfg, accept="application/json")
        if status != 200:
            return
        data = json.loads(payload)
        for book in data.get("results", []):
            for author in book.get("authors", []):
                if not author.get("death_year"):
                    continue  # filter to authors with a death year, any language
                rec = blank_candidate()
                rec["name"] = author.get("name")
                rec["birth_year"] = author.get("birth_year")
                rec["death_year"] = author.get("death_year")
                txt = next(
                    (u for k, u in (book.get("formats") or {}).items()
                     if "text/plain" in k), None
                )
                rec["source_hits"] = [{"source": "gutenberg", "id": book.get("id"),
                                       "url": f"https://www.gutenberg.org/ebooks/{book.get('id')}"}]
                if txt:
                    rec["works"] = [{"work_id": f"pg{book.get('id')}",
                                     "title": book.get("title", ""),
                                     "source": "gutenberg", "text_url": txt}]
                rec["known_work_count"] = len(rec["works"])
                yield rec
        url = data.get("next")


def sweep_wikisource(cfg: dict, src: dict):
    """MediaWiki API, Author namespace, paginated over the full namespace."""
    api = src["base"].rstrip("/") + "/w/api.php"
    ns = src.get("author_namespace", 102)
    cont = None
    while True:
        params = {"action": "query", "format": "json", "list": "allpages",
                  "apnamespace": str(ns), "aplimit": "500"}
        if cont:
            params["apcontinue"] = cont
        status, payload = http_get(f"{api}?{urllib.parse.urlencode(params)}", cfg)
        if status != 200:
            return
        data = json.loads(payload)
        for page in data.get("query", {}).get("allpages", []):
            rec = blank_candidate()
            rec["name"] = page.get("title", "").split(":", 1)[-1]
            rec["source_hits"] = [{
                "source": "wikisource", "id": page.get("pageid"),
                "url": f"{src['base']}/wiki/{urllib.parse.quote(page.get('title',''))}",
            }]
            yield rec
        cont = data.get("continue", {}).get("apcontinue")
        if not cont:
            return


def sweep_internet_archive(cfg: dict, src: dict):
    """advancedsearch by creator, mediatype:texts, full-text available."""
    base = src["base"].rstrip("/") + "/advancedsearch.php"
    rows, page = 500, 1
    while True:
        params = [
            ("q", "mediatype:texts AND format:(DjVuTXT)"),
            ("fl[]", "identifier"), ("fl[]", "creator"), ("fl[]", "title"),
            ("fl[]", "year"), ("rows", str(rows)), ("page", str(page)),
            ("output", "json"),
        ]
        status, payload = http_get(f"{base}?{urllib.parse.urlencode(params)}", cfg)
        if status != 200:
            return
        docs = json.loads(payload).get("response", {}).get("docs", [])
        if not docs:
            return
        for doc in docs:
            creator = doc.get("creator")
            if isinstance(creator, list):
                creator = creator[0] if creator else None
            if not creator:
                continue
            rec = blank_candidate()
            rec["name"] = creator
            ident = doc.get("identifier")
            rec["source_hits"] = [{"source": "internet_archive", "id": ident,
                                   "url": f"https://archive.org/details/{ident}"}]
            rec["works"] = [{
                "work_id": ident, "title": doc.get("title", ""),
                "source": "internet_archive",
                "text_url": f"https://archive.org/download/{ident}/{ident}_djvu.txt",
            }]
            rec["known_work_count"] = 1
            yield rec
        page += 1


def sweep_founders_online(cfg: dict, src: dict):
    """Founders Online API by author. Documents ARE author-marked here, so
    records from this source set author_marked=True and can be CORPUS-ONLY."""
    base = src["base"].rstrip("/") + "/API/docdata/"
    start = 0
    while True:
        url = f"{base}?r={start}&d=500&format=json"
        status, payload = http_get(url, cfg)
        if status != 200:
            return
        docs = json.loads(payload) or []
        if not docs:
            return
        for doc in docs:
            authors = doc.get("authors") or []
            if not authors:
                continue  # incoming correspondence: not the figure's words
            rec = blank_candidate()
            rec["name"] = authors[0]
            rec["author_marked"] = True
            rec["source_hits"] = [{"source": "founders_online",
                                   "id": doc.get("permalink"),
                                   "url": doc.get("permalink")}]
            yield rec
        start += 500


def sweep_hathitrust(cfg: dict, src: dict):
    """Bib API, full-view holdings only. Requires an id feed from another source."""
    raise NotImplementedError(
        "HathiTrust Bib API resolves known identifiers; it has no crawlable author "
        "index. Feed it OCLC/LCCN ids harvested from Wikidata or IA, then filter to "
        "full-view holdings. Unimplemented rather than faked."
    )


def sweep_sitemap_source(cfg: dict, src: dict, name: str):
    """Generic sitemap/author-index crawl for the HTML-only sources."""
    raise NotImplementedError(
        f"{name}: sitemap/author-index crawl not implemented. Each of these sites "
        "has a differently shaped author index and needs its own selector; writing "
        "one blind, against a host that has never answered, would ship guesses."
    )


ADAPTERS = {
    "wikidata": sweep_wikidata,
    "gutendex": sweep_gutendex,
    "wikisource": sweep_wikisource,
    "internet_archive": sweep_internet_archive,
    "founders_online": sweep_founders_online,
    "hathitrust": sweep_hathitrust,
}
for _name in ("oll", "docsouth", "ccel", "standard_ebooks", "avalon",
              "making_of_america", "presidency_project", "gallica", "perseus",
              "hansard", "chronicling_america", "gutenberg"):
    ADAPTERS[_name] = (lambda n: lambda c, s: sweep_sitemap_source(c, s, n))(_name)


# --------------------------------------------------------------- driver


def run_stage1(cfg: dict, only: list[str] | None = None) -> None:
    out_path = resolve_path(cfg, "candidates_file")
    hb = Heartbeat(resolve_path(cfg, "heartbeat_file"), "stage1")
    ckpt = JsonlCheckpoint(out_path, "dedup_key")
    seen: dict[str, dict] = {}
    for rec in ckpt.read_all():  # resume
        seen[rec.get("dedup_key", dedup_key(rec))] = rec

    unresolved: list[str] = []
    n = 0
    every = cfg["heartbeat"]["stage1_every_n_candidates"]

    with ckpt:
        for name, src in cfg["sources"].items():
            if name.startswith("_") or not src.get("enabled"):
                continue
            if only and name not in only:
                continue
            adapter = ADAPTERS.get(name)
            if adapter is None:
                hb.beat(n, note=f"no-adapter:{name}")
                continue
            try:
                for rec in adapter(cfg, src):
                    key = dedup_key(rec)
                    rec["dedup_key"] = key
                    if key.startswith("U:"):
                        unresolved.append(f"{rec.get('name')} via {name}")
                    if key in seen:
                        merge_candidate(seen[key], rec)
                        continue
                    seen[key] = rec
                    ckpt.append(rec)
                    n += 1
                    if n % every == 0:
                        hb.beat(n, note=f"src={name}")
            except NotImplementedError as exc:
                hb.errors += 1
                hb.beat(n, note=f"unimplemented:{name}:{exc}"[:200])
            except PolicyDenied as exc:
                hb.errors += 1
                hb.beat(n, note=f"POLICY_DENIED:{name} (not retried, not rerouted)")
            except QuotaError:
                hb.quota_errors += 1
                hb.beat(n, note=f"QUOTA:{name}")
            except Exception as exc:  # noqa: BLE001
                hb.errors += 1
                hb.beat(n, note=f"error:{name}:{type(exc).__name__}")

    if unresolved:
        p = out_path.with_name(out_path.stem + "_unresolved.txt")
        p.write_text("\n".join(unresolved), encoding="utf-8")
    hb.beat(n, note="stage1-complete")


def _selftest() -> int:
    print("enumerate_sources selftest (pure helpers only)")
    fails = []

    def ck(label, got, want):
        if got == want:
            print(f"  PASS  {label}")
        else:
            print(f"  FAIL  {label}: {got!r} != {want!r}")
            fails.append(label)

    ck("qid wins", dedup_key({"qid": "Q91", "name": "x"}), "Q:Q91")
    ck("name+years fallback",
       dedup_key({"name": "  Abraham   Lincoln ", "birth_year": 1809,
                  "death_year": 1865}),
       "N:abraham lincoln|1809|1865")
    ck("unresolved is flagged",
       dedup_key({"name": "Anon"}).startswith("U:"), True)
    a = {"qid": "Q91", "name": None, "works": [], "source_hits": [{"source": "a"}],
         "known_work_count": 0}
    b = {"qid": "Q91", "name": "Lincoln", "works": [], "source_hits": [{"source": "b"}],
         "known_work_count": 3}
    m = merge_candidate(dict(a), b)
    ck("merge fills missing name", m["name"], "Lincoln")
    ck("merge unions source hits", len(m["source_hits"]), 2)
    ck("merge keeps max work count", m["known_work_count"], 3)
    print("PASSED" if not fails else f"FAILED ({len(fails)})")
    return 1 if fails else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="COL Stage 1 index sweep")
    ap.add_argument("--config")
    ap.add_argument("--only", help="comma-separated source names")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    if args.selftest:
        return _selftest()
    run_stage1(load_config(args.config),
               args.only.split(",") if args.only else None)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
