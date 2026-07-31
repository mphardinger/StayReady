# Reachability Preflight — 2026-07-31

Run: COUNCIL OF LEGENDS — Corpus Measurement and Tier Assignment
Stage: 0 (preflight)
Probe method: `curl -sS -o /dev/null -w "%{http_code}" --max-time 25 -L` through the
session egress proxy (`HTTPS_PROXY=http://127.0.0.1:44951`), one request per host,
custom User-Agent, no retries.
Probe window: 2026-07-31T02:15:12Z – 2026-07-31T02:15:17Z

## Result table

| # | Host | URL probed | HTTP status | Reachable |
|---|------|-----------|-------------|-----------|
| 1 | www.gutenberg.org | /ebooks/search/?query=test | none (000) | NO |
| 2 | gutendex.com | /books/?search=lincoln | none (000) | NO |
| 3 | en.wikisource.org | /w/api.php (Author ns 102 allpages) | none (000) | NO |
| 4 | query.wikidata.org | /sparql | none (000) | NO |
| 5 | archive.org | /advancedsearch.php | none (000) | NO |
| 6 | founders.archives.gov | / | none (000) | NO |
| 7 | catalog.hathitrust.org | /api/volumes/brief/json/oclc:424023 | none (000) | NO |
| 8 | oll.libertyfund.org | / | none (000) | NO |
| 9 | docsouth.unc.edu | / | none (000) | NO |
| 10 | ccel.org | / | none (000) | NO |
| 11 | standardebooks.org | /ebooks | none (000) | NO |
| 12 | avalon.law.yale.edu | / | none (000) | NO |
| 13 | quod.lib.umich.edu | /m/moa/ | none (000) | NO |
| 14 | www.presidency.ucsb.edu | / | none (000) | NO |
| 15 | gallica.bnf.fr | / | none (000) | NO |
| 16 | www.perseus.tufts.edu | /hopper/ | none (000) | NO |
| 17 | api.parliament.uk | /historic-hansard/index.html | none (000) | NO |
| 18 | chroniclingamerica.loc.gov | /search/pages/results/ | none (000) | NO |

**Reachable: 0 of 18. Refused: 18 of 18.**

No HTTP status was ever returned by any origin host. The connection was refused at
the CONNECT (tunnel-establishment) stage, so no request ever reached any of these
hosts. `000` above means "no HTTP response from origin," not "origin returned 0."

## Observed error — verbatim, client side

Identical for all 18 hosts:

```
curl: (56) CONNECT tunnel failed, response 403
```

## Observed error — verbatim, proxy side

The proxy README notes that curl suppresses response bodies on failed CONNECTs and
that the status endpoint records the reason. Retrieved from
`http://127.0.0.1:44951/__agentproxy/status`, field `recentRelayFailures`. One entry
per host, all 18 identical in `kind` and `detail`:

```json
{
  "ts": "2026-07-31T02:15:12.055Z",
  "kind": "connect_rejected",
  "detail": "gateway answered 403 to CONNECT (policy denial or upstream failure)",
  "host": "www.gutenberg.org:443"
}
```

The gateway's own `detail` string does not distinguish between a policy denial and an
upstream failure. It is recorded here as written.

## Proxy state at probe time

```json
{
  "enabled": true, "port": 44951, "selective": false, "standalone": false,
  "toolScoped": false, "hasSystemCa": true,
  "caBundlePath": "/root/.ccr/ca-bundle.crt"
}
```

`recentRelayFailures` contained no entries of any kind other than the 18 above. No TLS
verification failure, no 405, no timeout was observed. The failure class is uniform.

## STOP CONDITION evaluation

The named STOP hosts and their status:

| STOP host | Reachable |
|-----------|-----------|
| gutenberg.org | NO |
| en.wikisource.org | NO |
| archive.org | NO |
| founders.archives.gov | NO |
| catalog.hathitrust.org | NO |

**0 of 5 reachable. Threshold is 4 of 5. STOP CONDITION IS MET.**

The run halts after Stage 0. Stages 1–4 did not execute. See
`RUN_FAILED_2026-07-31.md`.

## Actions deliberately NOT taken

Per the run's Stage 0 rule ("Do NOT diagnose why. Do NOT route around it.") and the
independent instruction in `/root/.ccr/README.md` ("do not retry or route around
[403/407] — report them instead"):

- No retries were issued against any refused host.
- No alternate transport was attempted to reach any refused host. Specifically, the
  `WebFetch` tool was NOT used as a substitute path to these origins. It egresses by a
  different route, and using it *because* the session gateway refused these hosts would
  be routing around the refusal — prohibited by both instructions above.
- TLS verification was not disabled and `HTTPS_PROXY` was not unset.
- No root cause is asserted. See the failure artifact.
