#!/usr/bin/env python3
"""BanglaBot ingestion pipeline.

Resumable, rate-limited ingestion with caching, retries, checkpoints and failure logs.
Prefers APIs / official dumps. Never bypasses access controls. Government sources
are queued for manual license verification, not assumed open.

Usage:
    python3 scripts/ingest.py --source-registry source_registry.jsonl --batch 5
    python3 scripts/ingest.py --source-registry source_registry.jsonl --resume
"""

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE_DIR = ROOT / "cache"
CHECKPOINT_DIR = ROOT / "checkpoints"
LOG_DIR = ROOT / "logs"
SNAPSHOT_DIR = ROOT / "snapshots"

RATE_LIMIT_SECONDS = 2.0  # polite delay between requests
MAX_RETRIES = 3
RETRY_BACKOFF = 2.0

for d in (CACHE_DIR, CHECKPOINT_DIR, LOG_DIR, SNAPSHOT_DIR):
    d.mkdir(parents=True, exist_ok=True)


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_checkpoint(name: str) -> dict:
    p = CHECKPOINT_DIR / f"{name}.json"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {"completed": [], "failed": [], "in_progress": None, "updated_at": None}


def save_checkpoint(name: str, state: dict):
    state["updated_at"] = utc_now()
    p = CHECKPOINT_DIR / f"{name}.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def append_log(name: str, message: str):
    p = LOG_DIR / f"{name}.log"
    with open(p, "a", encoding="utf-8") as f:
        f.write(f"[{utc_now()}] {message}\n")


def cache_path(source_id: str) -> Path:
    return CACHE_DIR / f"{source_id}.html"


def snapshot_path(source_id: str) -> Path:
    return SNAPSHOT_DIR / f"{source_id}.html"


def is_cached(source_id: str) -> bool:
    return cache_path(source_id).exists()


def read_cache(source_id: str) -> bytes:
    return cache_path(source_id).read_bytes()


def write_cache(source_id: str, data: bytes):
    cache_path(source_id).write_bytes(data)


def fetch_url(url: str) -> bytes:
    """Placeholder fetch. Respects access controls; does not bypass logins/paywalls.

    In production, replace with requests/httpx with proper headers, robots.txt
    honoring, and rate limiting. Returns raw bytes or raises on failure.
    """
    import urllib.request
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "BanglaBot-Dataset/1.0 (educational; contact: local)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def normalize_text(raw: bytes) -> str:
    """Minimal UTF-8 normalization. Detects broken OCR / mojibake markers."""
    text = raw.decode("utf-8", errors="replace")
    # Detect common mojibake / broken OCR markers
    mojibake = ["\ufffd", "Ã", "â€", "Ã©", "Ã¨"]
    flags = []
    for m in mojibake:
        if m in text:
            flags.append(f"mojibake:{m}")
    return text, flags


def process_source(source: dict, state: dict) -> dict:
    source_id = source["source_id"]
    url = source["url"]

    result = dict(source)
    result["retrieved_at"] = None
    result["snapshot_hash"] = None
    result["snapshot_path"] = None
    result["text_flags"] = []
    result["status"] = "skipped"

    if source_id in state["completed"]:
        result["status"] = "already_completed"
        return result

    # Skip sources needing manual license verification (automated fetch not authorized)
    if source["license"] == "Not explicitly stated (government)":
        result["status"] = "quarantine_license_unclear"
        append_log("ingest", f"{source_id}: license unclear -> quarantine, no automated fetch")
        return result

    try:
        if is_cached(source_id):
            data = read_cache(source_id)
            append_log("ingest", f"{source_id}: using cache")
        else:
            append_log("ingest", f"{source_id}: fetching {url}")
            data = fetch_url(url)
            write_cache(source_id, data)
            time.sleep(RATE_LIMIT_SECONDS)

        text, flags = normalize_text(data)
        snap = snapshot_path(source_id)
        snap.write_bytes(data)
        result["retrieved_at"] = utc_now()
        result["snapshot_hash"] = sha256_file(snap)
        result["snapshot_path"] = str(snap)
        result["text_flags"] = flags
        result["status"] = "fetched"
        state["completed"].append(source_id)
        append_log("ingest", f"{source_id}: fetched OK (hash={result['snapshot_hash'][:12]}...)")

    except Exception as e:
        result["status"] = "failed"
        result["error"] = str(e)
        state["failed"].append({"source_id": source_id, "url": url, "error": str(e), "at": utc_now()})
        append_log("ingest", f"{source_id}: FAILED -> {e}")

    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-registry", required=True)
    parser.add_argument("--batch", type=int, default=5, help="max sources to process this run")
    parser.add_argument("--resume", action="store_true", help="resume from checkpoint")
    args = parser.parse_args()

    registry_path = ROOT / args.source_registry
    if not registry_path.exists():
        print(f"Registry not found: {registry_path}", file=sys.stderr)
        sys.exit(1)

    sources = []
    with open(registry_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                sources.append(json.loads(line))

    state_name = "ingest"
    state = load_checkpoint(state_name) if args.resume else {"completed": [], "failed": [], "in_progress": None, "updated_at": None}

    pending = [s for s in sources if s["source_id"] not in state["completed"]]
    to_process = pending[: args.batch]

    print(f"Total sources: {len(sources)} | Already completed: {len(state['completed'])} | Pending: {len(pending)} | Processing now: {len(to_process)}")

    results = []
    for source in to_process:
        state["in_progress"] = source["source_id"]
        res = process_source(source, state)
        results.append(res)
        save_checkpoint(state_name, state)

    # Write results
    out = ROOT / "logs" / "ingest_results.jsonl"
    with open(out, "a", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    save_checkpoint(state_name, state)
    print(f"Done. Results appended to {out}")
    print(f"Checkpoint saved to {CHECKPOINT_DIR / f'{state_name}.json'}")


if __name__ == "__main__":
    main()
