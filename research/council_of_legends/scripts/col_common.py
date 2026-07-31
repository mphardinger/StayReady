"""Shared helpers for the COL corpus measurement tools.

Config-driven. Nothing here hardcodes a figure name or a filesystem path.

Checkpoint discipline: every writer is append-only JSONL, flushed and fsynced
after each record, so a killed run resumes from the last durable record rather
than replaying work or losing it.
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from typing import Any, Iterator

# ---------------------------------------------------------------- config


DEFAULT_CONFIG_NAME = "config.json"


def load_config(config_path: str | None = None) -> dict:
    """Load config.json. Falls back to config.example.json beside this file."""
    here = Path(__file__).resolve().parent
    if config_path:
        path = Path(config_path).expanduser().resolve()
    else:
        path = here / DEFAULT_CONFIG_NAME
        if not path.exists():
            path = here / "config.example.json"
    if not path.exists():
        raise SystemExit(f"config not found: {path}")
    with path.open("r", encoding="utf-8") as fh:
        cfg = json.load(fh)
    cfg["_config_path"] = str(path)
    return cfg


def resolve_path(cfg: dict, key: str) -> Path:
    """Resolve a configured path, expanding {run_date} and the work_dir root."""
    paths = cfg["paths"]
    raw = paths[key].format(run_date=cfg.get("run_date", "undated"))
    work_dir = Path(paths.get("work_dir", ".")).expanduser()
    if not work_dir.is_absolute():
        work_dir = (Path(cfg["_config_path"]).parent.parent / work_dir).resolve()
    out = work_dir / raw
    out.parent.mkdir(parents=True, exist_ok=True)
    return out


# ------------------------------------------------------- durable JSONL


class JsonlCheckpoint:
    """Append-only JSONL with fsync after every record, and resume support."""

    def __init__(self, path: Path, key_field: str):
        self.path = Path(path)
        self.key_field = key_field
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._fh = None

    def existing_keys(self) -> set[str]:
        """Keys already durably written. Use this to skip completed work."""
        keys: set[str] = set()
        if not self.path.exists():
            return keys
        with self.path.open("r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    # A torn final line from a hard kill. Ignore it; the record
                    # will be rewritten. Never silently drop a good record.
                    continue
                key = rec.get(self.key_field)
                if key is not None:
                    keys.add(str(key))
        return keys

    def read_all(self) -> Iterator[dict]:
        if not self.path.exists():
            return
        with self.path.open("r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                try:
                    yield json.loads(line)
                except json.JSONDecodeError:
                    continue

    def append(self, record: dict) -> None:
        if self._fh is None:
            self._fh = self.path.open("a", encoding="utf-8")
        self._fh.write(json.dumps(record, ensure_ascii=False) + "\n")
        self._fh.flush()
        os.fsync(self._fh.fileno())

    def close(self) -> None:
        if self._fh is not None:
            self._fh.flush()
            os.fsync(self._fh.fileno())
            self._fh.close()
            self._fh = None

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False


# ---------------------------------------------------------- heartbeat


class Heartbeat:
    """Status line writer. A silent long run reads as hung."""

    def __init__(self, path: Path, stage: str):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.stage = stage
        self.started = time.time()
        self.errors = 0
        self.quota_errors = 0

    def beat(self, done: int, total: int | None = None, spend_usd: float = 0.0,
             note: str = "") -> None:
        elapsed = int(time.time() - self.started)
        line = (
            f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} "
            f"stage={self.stage} done={done}"
            f"{'/' + str(total) if total is not None else ''} "
            f"elapsed={elapsed}s spend=${spend_usd:.2f} "
            f"errors={self.errors} quota_errors={self.quota_errors}"
        )
        if note:
            line += f" note={note}"
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(line + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        print(line, file=sys.stderr)


# ------------------------------------------------------------- errors


class QuotaError(RuntimeError):
    """Credit/quota/rate errors. Kept in a separate class from quality errors."""


class PolicyDenied(RuntimeError):
    """403/407 from the egress proxy. Never retried, never routed around."""


def http_get(url: str, cfg: dict, accept: str | None = None) -> tuple[int, bytes]:
    """GET with the configured UA, timeout and retry policy.

    Retries timeouts, resets, 429 and 5xx only. A 403/407 raises PolicyDenied
    immediately and is never retried and never rerouted -- both the run rules and
    /root/.ccr/README.md require reporting those rather than working around them.
    """
    import urllib.error
    import urllib.request

    http_cfg = cfg["http"]
    backoff = http_cfg.get("retry_backoff_seconds", [2, 4, 8])
    attempts = int(http_cfg.get("max_retries", 3))
    headers = {"User-Agent": http_cfg["user_agent"]}
    if accept:
        headers["Accept"] = accept

    last_exc: Exception | None = None
    for attempt in range(attempts):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(
                req, timeout=http_cfg.get("timeout_seconds", 30)
            ) as resp:
                time.sleep(http_cfg.get("rate_limit_delay_seconds", 0.0))
                return resp.status, resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 407):
                raise PolicyDenied(f"{exc.code} for {url}") from exc
            if exc.code == 429:
                raise QuotaError(f"429 for {url}") from exc
            if 500 <= exc.code < 600:
                last_exc = exc
            else:
                return exc.code, b""
        except urllib.error.URLError as exc:
            # CONNECT-level refusal surfaces here; do not retry a policy denial.
            if "403" in str(exc.reason):
                raise PolicyDenied(f"CONNECT refused for {url}: {exc.reason}") from exc
            last_exc = exc
        if attempt < attempts - 1:
            time.sleep(backoff[min(attempt, len(backoff) - 1)])
    raise RuntimeError(f"GET failed after {attempts} attempts: {url}: {last_exc}")
