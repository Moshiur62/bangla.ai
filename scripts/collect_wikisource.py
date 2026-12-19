#!/usr/bin/env python3
"""Collect Bengali Wikisource texts for BanglaBot.

Uses the Wikisource REST API (openly accessible, CC BY-SA 3.0 / Public Domain).
Collects works across: literature, poetry, historical texts, religious texts.
Rate-limited, resumable, with checkpoints and failure logs.

Output: corpus/wikisource_bn/*.jsonl — one JSONL per work with full provenance.
"""

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
import urllib.request
import urllib.parse

ROOT = Path(__file__).resolve().parent.parent
CORPUS_DIR = ROOT / "corpus" / "wikisource_bn"
CHECKPOINT_DIR = ROOT / "checkpoints"
LOG_DIR = ROOT / "logs"
SNAPSHOT_DIR = ROOT / "snapshots" / "wikisource_bn"

for d in (CORPUS_DIR, CHECKPOINT_DIR, LOG_DIR, SNAPSHOT_DIR):
    d.mkdir(parents=True, exist_ok=True)

RATE_LIMIT_SECONDS = 5.0
MAX_RETRIES = 5
USER_AGENT = "BanglaBot-Dataset/1.0 (educational research; local use only)"
API_BASE = "https://bn.wikisource.org/w/api.php"
TOPIC_SEARCHES = {
    "T30": ["বাংলা_ব্যাকরণ", "বাংলা_ভাষা", "চার্যাপদ", "মঙ্গলকাব্য"],
    "T31": ["বাংলা_সাহিত্য", "রবীন্দ্রনাথ_ঠাকুর", "কাজী_নজরুল_ইসলাম", "শরৎচন্দ্র_চট্টোপাধ্যায়", "বঙ্কিমচন্দ্র_চট্টোপাধ্যায়", "মাইকেল_মধুসূদন_দত্ত", "ঈশ্বরচন্দ্র_বিদ্যাসাগর", "গীতাঞ্জলি", "গোরা", "চোখের_বালি", "নৌকাডুবি", "পথের_পাঁচালি", "দেবদাস", "শ্রীকান্ত", "চরিত্রহীন", "কৃষ্ণকান্তের_উইল", "গৃহদাহ", "দত্তা"],
    "T33": ["বাংলা_লোকসাহিত্য", "বাউল_গান", "লালন_ফকির", "হাসন_রাজা", "রামপ্রসাদ_সেন", "কামালাকান্ত_বট্টাচার্য", "অন্নদাশঙ্কর_রায়", "জসীমউদ্দীন", "পল্লীগীতি"],
    "T34": ["চৈতন্য_চরিতামৃত", "চৈতন্য_ভাগবত", "শ্রীমদ্ভাগবত_মহাপুরাণ", "রামায়ণ", "মহাভারত", "গীতা", "উপনিষদ", "কোরআন_বাংলা", "বাইবেল_বাংলা"],
    "T49": ["খেলা_ধুলা", "ক্রিকেট", "ফুটবল", "হাডুডু"],
    "T01": ["বাংলাদেশের_ইতিহাস", "পলাশীর_যুদ্ধ", "মঘল_ইতিহাস", "সিরাজ_উদ্দৌলা", "মীর_কাসেম", "টাইটামির_বিদ্রোহ"],
    "T02": ["একুশে_ফেব্রুয়ারি", "ভাষা_আন্দোলন_দস্তাবেজ", "মুজিবনামা", "৭_মার্চ_ভাষণ", "স্বাধীনতা_ঘোষণা"],
}
CATEGORIES = ["বাংলা_সাহিত্য", "বাংলা_কবিতা", "বাংলা_উপন্যাস", "বাংলা_নাট্য", "বাংলা_গল্প", "বাংলা_প্রবন্ধ", "রবীন্দ্ররচনাবলী", "নজরুল_রচনাবলী", "বাঙ্কিম_রচনাবলী", "শরৎ_রচনাবলী", "ধর্মগ্রন্থ", "ইতিহাস_গ্রন্থ"]


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_checkpoint(name: str) -> dict:
    p = CHECKPOINT_DIR / f"{name}.json"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {"completed": [], "failed": [], "seen_titles": [], "collected": 0, "updated_at": None}


def save_checkpoint(name: str, state: dict):
    state["updated_at"] = utc_now()
    p = CHECKPOINT_DIR / f"{name}.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def append_log(name: str, message: str):
    p = LOG_DIR / f"{name}.log"
    with open(p, "a", encoding="utf-8") as f:
        f.write(f"[{utc_now()}] {message}\n")


def api_request(params: dict) -> dict:
    params.setdefault("format", "json")
    params.setdefault("utf8", 1)
    query = urllib.parse.urlencode(params)
    url = f"{API_BASE}?{query}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(MAX_RETRIES):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = RATE_LIMIT_SECONDS * (2 ** attempt)
                append_log("collect_wikisource", f"Rate limited (429), waiting {wait}s")
                time.sleep(wait)
                continue
            raise
        except Exception as e:
            if attempt == MAX_RETRIES - 1:
                raise
            time.sleep(RATE_LIMIT_SECONDS * (2 ** attempt))
    raise RuntimeError("Max retries exceeded")


def search_titles(query: str, limit: int = 50) -> list:
    params = {"action": "query", "list": "search", "srsearch": query, "srlimit": limit, "srnamespace": 0}
    data = api_request(params)
    return [item["title"] for item in data.get("query", {}).get("search", [])]


def get_category_members(category: str, limit: int = 200) -> list:
    titles = []
    params = {"action": "query", "list": "categorymembers", "cmtitle": f"Category:{category}", "cmlimit": limit, "cmnamespace": 0}
    while True:
        data = api_request(params)
        for item in data.get("query", {}).get("categorymembers", []):
            titles.append(item["title"])
        if "continue" in data:
            params.update(data["continue"])
        else:
            break
        time.sleep(RATE_LIMIT_SECONDS)
    return titles


def fetch_page_content(title: str) -> dict:
    params = {"action": "query", "prop": "extracts|info|revisions", "titles": title, "explaintext": 1, "exsectionformat": "plain", "inprop": "url", "rvprop": "timestamp|ids", "rvlimit": 1, "rvslots": "main"}
    data = api_request(params)
    pages = data.get("query", {}).get("pages", {})
    for page_id, page in pages.items():
        if page_id == "-1":
            return None
        return {"page_id": page_id, "title": page.get("title", title), "extract": page.get("extract", ""), "fullurl": page.get("fullurl", f"https://bn.wikisource.org/wiki/{urllib.parse.quote(title)}"), "revision_timestamp": page.get("revisions", [{}])[0].get("timestamp"), "revision_id": page.get("revisions", [{}])[0].get("revid")}
    return None


def clean_text(text: str) -> str:
    if not text:
        return ""
    lines = [line.strip() for line in text.split("\n")]
    lines = [line for line in lines if line]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Collect Bengali Wikisource texts")
    parser.add_argument("--max-articles", type=int, default=2000, help="Maximum articles to collect")
    parser.add_argument("--resume", action="store_true", help="Resume from checkpoint")
    parser.add_argument("--state-name", default="collect_wikisource", help="Checkpoint state name")
    args = parser.parse_args()

    state_name = args.state_name
    max_articles = args.max_articles

    state = load_checkpoint(state_name) if args.resume else {
        "completed": [], "failed": [], "seen_titles": [], "collected": 0, "updated_at": None
    }

    seen_titles = set(state.get("seen_titles", []))
    collected = state.get("collected", 0)

    search_queue = []
    for tid, queries in TOPIC_SEARCHES.items():
        for q in queries:
            search_queue.append((tid, q, "search"))
    for cat in CATEGORIES:
        search_queue.append(("T31", cat, "category"))

    append_log(state_name, f"Starting collection. Max articles: {max_articles}. Queue size: {len(search_queue)}")

    results = []

    for tid, query, mode in search_queue:
        if collected >= max_articles:
            break

        try:
            if mode == "search":
                titles = search_titles(query, limit=50)
            else:
                titles = get_category_members(query, limit=200)

            append_log(state_name, f"[{tid}] {mode}: '{query}' -> {len(titles)} titles")

            for title in titles:
                if collected >= max_articles:
                    break
                if title in seen_titles:
                    continue
                if title in state["completed"]:
                    continue

                seen_titles.add(title)
                page = fetch_page_content(title)
                if not page:
                    append_log(state_name, f"SKIP (not found): {title}")
                    continue

                text = clean_text(page.get("extract", ""))
                if len(text) < 200:
                    append_log(state_name, f"SKIP (too short): {title} ({len(text)} chars)")
                    continue

                subtopic = "wikisource_work"
                content_hash = sha256_bytes(text.encode("utf-8"))

                snapshot_path = SNAPSHOT_DIR / f"{content_hash[:16]}.json"
                snapshot_path.write_text(json.dumps(page, ensure_ascii=False, indent=2), encoding="utf-8")

                record = {
                    "id": f"WS-BN-{content_hash[:12]}",
                    "topic_id": tid,
                    "subtopic": subtopic,
                    "language": "bn",
                    "content_type": "wikisource_work",
                    "text": text,
                    "source_id": "SRC-002",
                    "source_url": page["fullurl"],
                    "revision_or_version": page.get("revision_timestamp"),
                    "source_published_at": None,
                    "source_updated_at": page.get("revision_timestamp"),
                    "retrieved_at": utc_now(),
                    "license": "CC BY-SA 3.0 / Public Domain (varies by work)",
                    "license_url": "https://creativecommons.org/licenses/by-sa/3.0/",
                    "attribution": "Wikimedia Foundation, Wikisource Bengali contributors",
                    "modification_notice": "Text extracted via Wikisource API; plain-text extract, no modifications to content",
                    "evidence_locator": f"bn.wikisource.org/wiki/{urllib.parse.quote(title)} (page_id={page['page_id']})",
                    "evidence_text_or_permitted_reference": text[:500] + ("..." if len(text) > 500 else ""),
                    "generation_method": "api_extract",
                    "verification_status": "pending",
                    "reviewer_type": "automated",
                    "privacy_status": "no_pii",
                    "quality_flags": [],
                    "split_group": title,
                    "split": "unassigned",
                    "content_hash": content_hash,
                }

                out_path = CORPUS_DIR / f"{record['id']}.jsonl"
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(json.dumps(record, ensure_ascii=False) + "\n")

                state["completed"].append(title)
                collected += 1
                results.append(record)
                append_log(state_name, f"COLLECTED ({collected}/{max_articles}): {title} [{tid}] hash={content_hash[:12]}")

                time.sleep(RATE_LIMIT_SECONDS)

        except Exception as e:
            append_log(state_name, f"FAILED query '{query}': {e}")
            state["failed"].append({"query": query, "topic": tid, "mode": mode, "error": str(e), "at": utc_now()})

    state["collected"] = collected
    state["seen_titles"] = list(seen_titles)
    save_checkpoint(state_name, state)

    combined = CORPUS_DIR.parent / "wikisource_bn_combined.jsonl"
    with open(combined, "a", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\n=== COLLECTION SUMMARY ===")
    print(f"Collected this run: {len(results)}")
    print(f"Total collected: {collected} / {max_articles}")
    print(f"Failed queries: {len(state['failed'])}")
    print(f"Output: {CORPUS_DIR} + {combined}")
    print(f"Checkpoint: {CHECKPOINT_DIR / f'{state_name}.json'}")


if __name__ == "__main__":
    main()