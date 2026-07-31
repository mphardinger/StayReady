# RUN FAILED — 2026-07-31

Run: COUNCIL OF LEGENDS — Corpus Measurement and Tier Assignment

```
RUN FAILED
What was attempted: Measure surviving public-domain first-person corpus size for every
  historical figure reachable through the whitelisted indexes, then assign tiers from
  the measured counts.
Where it stopped: Stage 0 preflight, the CONNECT tunnel-establishment step of the host
  reachability probe. 18 of 18 allowlisted hosts refused, including 5 of 5 named
  STOP-CONDITION hosts. Stage 1 enumeration never began.
Observed error: curl: (56) CONNECT tunnel failed, response 403
  — identical for all 18 hosts. Proxy-side record, verbatim from
  http://127.0.0.1:44951/__agentproxy/status, one entry per host, all identical in
  kind and detail:
  {"ts":"2026-07-31T02:15:12.055Z","kind":"connect_rejected",
   "detail":"gateway answered 403 to CONNECT (policy denial or upstream failure)",
   "host":"www.gutenberg.org:443"}
State on disk: research/council_of_legends/
  reachability_2026-07-31.md    written, complete, 18 hosts probed and recorded
  heartbeat_2026-07-31.log      written, records the halt
  RUN_FAILED_2026-07-31.md      this file
  corrections_carried_2026-07-31.md  written, carries forward the two mandated
                                corrections so they are not lost with the failed run
  run_summary_2026-07-31.md     written
  scripts/                      written; see its README for per-script verification
                                status. measure_corpus.py passed an offline
                                reproduction test. The network adapters in
                                enumerate_sources.py are UNVERIFIED — no reachable
                                host existed to test them against.
  NOT written, because nothing was measured: candidates_2026-07-31.jsonl,
  measurements_2026-07-31.jsonl, col_tier_a_deep_2026-07-31.md,
  col_tier_b_mid_2026-07-31.md, col_tier_c_floor_2026-07-31.md,
  col_unmeasured_2026-07-31.md
Root cause: NOT DETERMINED. Requires an attended diagnostic.
```

## Why no root cause is written here

The gateway's own failure string is `policy denial or upstream failure`. It does not
distinguish between those two. Naming either one would be a guess, and a guessed cause
in the record becomes a false constraint that nobody questions later. The observation
is that every allowlisted host was refused at CONNECT with 403. That is the whole of
what is known.

## Why the tier registry files are absent rather than empty

Stage 3's "NOTHING IS DROPPED" rule routes any enumerated-but-unmeasured figure into
`col_unmeasured_*.md` with a per-figure reason. Stage 1 never ran, so the candidate
pool is empty — not partial, empty. Writing four registry files containing zero figures
would put artifacts in the record that look like completed stages on a directory
listing. Writing an unmeasured-file populated from memory would be exactly the curated
name list Stage 1 exists to eliminate, laundered through a filename that claims it was
enumerated. Neither is written.

## What the next run must do first

1. Resolve host access with an attended diagnostic before spending any tokens on
   enumeration. The single blocking question: is the 403 an egress-policy denial for
   this session's allowlist, or an upstream gateway failure? These have different
   fixes and the gateway does not say which it is.
2. Re-run Stage 0 only. If fewer than 4 of the 5 named hosts answer, stop again. Two
   consecutive estimate-only results have now been produced by this same barrier; a
   third adds nothing.
3. Only after 4 of 5 answer, begin Stage 1.
