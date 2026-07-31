"""Stage 0 -- probe every allowlisted host and evaluate the STOP condition.

This is the script that actually ran on 2026-07-31 and produced
reachability_2026-07-31.md. Its output is verified against that run.

It logs what it observes and does not interpret. On a 403/407 it records the
refusal and moves on: it never retries a policy denial and never reroutes to a
different transport to reach a refused host.

Usage:
    python preflight_reachability.py --config config.json
    python preflight_reachability.py --config config.json --out ../reachability.md
Exit codes:
    0 = STOP condition not met, the run may proceed to Stage 1
    2 = STOP condition met, halt and write the failure artifact
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from col_common import load_config, resolve_path  # noqa: E402


def probe(url: str, ua: str, timeout: int) -> tuple[str, str]:
    """Return (http_status, verbatim_error). Never raises."""
    try:
        proc = subprocess.run(
            ["curl", "-sS", "-o", "/dev/null", "-w", "%{http_code}",
             "--max-time", str(timeout), "-L", "-A", ua, url],
            capture_output=True, text=True, timeout=timeout + 10,
        )
        return proc.stdout.strip() or "000", proc.stderr.strip()
    except subprocess.TimeoutExpired:
        return "000", "local timeout waiting for curl"
    except Exception as exc:  # noqa: BLE001
        return "000", f"{type(exc).__name__}: {exc}"


def proxy_failures() -> list[dict]:
    """Proxy-side reasons. curl hides bodies on failed CONNECTs; this does not."""
    import os
    proxy = os.environ.get("HTTPS_PROXY", "")
    if not proxy:
        return []
    try:
        proc = subprocess.run(
            ["curl", "-sS", f"{proxy}/__agentproxy/status"],
            capture_output=True, text=True, timeout=15,
        )
        return json.loads(proc.stdout).get("recentRelayFailures", []) or []
    except Exception:  # noqa: BLE001
        return []


def run(cfg: dict, out_path: Path | None = None) -> int:
    pf = cfg["preflight"]
    ua = cfg["http"]["user_agent"]
    timeout = int(cfg["http"].get("timeout_seconds", 30))
    rows = []
    for host, url in pf["probe_urls"].items():
        status, err = probe(url, ua, timeout)
        reachable = status.startswith("2") or status.startswith("3")
        rows.append({"host": host, "url": url, "status": status,
                     "reachable": reachable, "error": err})
        print(f"{host:30s} {status:>4s} {'OK' if reachable else 'REFUSED'}  {err}",
              file=sys.stderr)

    ok_stop = [r for r in rows if r["host"] in pf["stop_hosts"] and r["reachable"]]
    stop_met = len(ok_stop) < int(pf["stop_min_reachable"])

    if out_path is None:
        out_path = resolve_path(cfg, "reachability_file")
    lines = [
        f"# Reachability Preflight -- {cfg.get('run_date')}\n\n",
        f"Probe window: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n\n",
        "| Host | URL | HTTP status | Reachable |\n|---|---|---|---|\n",
    ]
    for r in rows:
        lines.append(f"| {r['host']} | {r['url']} | {r['status']} | "
                     f"{'YES' if r['reachable'] else 'NO'} |\n")
    n_ok = sum(1 for r in rows if r["reachable"])
    lines.append(f"\n**Reachable: {n_ok} of {len(rows)}.**\n\n")
    lines.append("## Observed errors, verbatim\n\n```\n")
    for r in rows:
        if r["error"]:
            lines.append(f"{r['host']}: {r['error']}\n")
    lines.append("```\n\n## Proxy-side failures, verbatim\n\n```json\n")
    lines.append(json.dumps(proxy_failures(), indent=2))
    lines.append("\n```\n\n## STOP condition\n\n")
    lines.append(f"{len(ok_stop)} of {len(pf['stop_hosts'])} named hosts reachable; "
                 f"threshold {pf['stop_min_reachable']}. "
                 f"**{'MET -- HALT' if stop_met else 'not met -- proceed'}**\n")
    out_path.write_text("".join(lines), encoding="utf-8")
    print(f"\nwrote {out_path}", file=sys.stderr)
    return 2 if stop_met else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="COL Stage 0 preflight")
    ap.add_argument("--config")
    ap.add_argument("--out")
    args = ap.parse_args()
    return run(load_config(args.config), Path(args.out) if args.out else None)


if __name__ == "__main__":
    raise SystemExit(main())
