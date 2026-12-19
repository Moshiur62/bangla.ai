#!/usr/bin/env python3
"""Collect Bengali texts from Project Gutenberg for BanglaBot."""
import argparse
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
import urllib.request
import urllib.parse

ROOT = Path(__file__).resolve().parent.parent
CORPUS_DIR = ROOT / "corpus" / "gutenberg_bn"
CHECKPOINT_DIR = ROOT / "checkpoints"
LOG_DIR = ROOT / "logs"
SNAPSHOT_DIR = ROOT / "snapshots" / "gutenberg_bn"
for d in (CORPUS_DIR, CHECKPOINT_DIR, LOG_DIR, SNAPSHOT_DIR):
    d.mkdir(parents=True, exist_ok=True)

RATE_LIMIT_SECONDS = 2.0
MAX_RETRIES = 3
USER_AGENT = "BanglaBot-Dataset/1.0 (educational research; local use only)"
CATALOG_URL = "https://gutendex.com/books/"
BOOK_TEXT_BASE = "https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt"

SEARCH_TERMS = [
    "bengali", "bangla", "rabindranath", "tagore", "nazrul",
    "bankim", "chatterjee", "chattopadhyay", "sarat", "sharatchandra",
    "michael madhusudan", "ishwar chandra", "vidyasagar",
    "lalon", "baul", "chandidas", "vidyapati",
]


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_checkpoint(name: str) -> dict:
    p = CHECKPOINT_DIR / f"{name}.json"
    if p.exists():
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {"completed": [], "failed": [], "seen_ids": [], "collected": 0, "updated_at": None}


def save_checkpoint(name: str, state: dict):
    state["updated_at"] = utc_now()
    p = CHECKPOINT_DIR / f"{name}.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)


def append_log(name: str, message: str):
    p = LOG_DIR / f"{name}.log"
    with open(p, "a", encoding="utf-8") as f:
        f.write(f"[{utc_now()}] {message}\n")


def api_request(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(MAX_RETRIES):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = RATE_LIMIT_SECONDS * (2 ** attempt)
                append_log("collect_gutenberg", f"Rate limited (429), waiting {wait}s")
                time.sleep(wait)
                continue
            raise
        except Exception as e:
            if attempt == MAX_RETRIES - 1:
                raise
            time.sleep(RATE_LIMIT_SECONDS * (2 ** attempt))
    raise RuntimeError("Max retries exceeded")


def fetch_catalog_page(url: str) -> dict:
    return api_request(url)


def get_all_bengali_books() -> list:
    books = []
    url = f"{CATALOG_URL}?languages=bn&limit=1000"
    while url:
        data = fetch_catalog_page(url)
        for book in data.get("results", []):
            books.append(book)
        url = data.get("next")
        if url:
            time.sleep(RATE_LIMIT_SECONDS)
    return books


def search_books_by_term(term: str) -> list:
    books = []
    url = f"{CATALOG_URL}?search={urllib.parse.quote(term)}&limit=100"
    while url:
        data = fetch_catalog_page(url)
        for book in data.get("results", []):
            books.append(book)
        url = data.get("next")
        if url:
            time.sleep(RATE_LIMIT_SECONDS)
    return books


def fetch_book_text(book_id: int) -> str:
    url = BOOK_TEXT_BASE.format(book_id=book_id)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    for attempt in range(MAX_RETRIES):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                content = resp.read()
                for enc in ["utf-8", "latin-1", "cp1252"]:
                    try:
                        return content.decode(enc)
                    except UnicodeDecodeError:
                        continue
                return content.decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                alt_url = f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt"
                req = urllib.request.Request(alt_url, headers={"User-Agent": USER_AGENT})
                try:
                    with urllib.request.urlopen(req, timeout=60) as resp:
                        content = resp.read()
                        for enc in ["utf-8", "latin-1", "cp1252"]:
                            try:
                                return content.decode(enc)
                            except UnicodeDecodeError:
                                continue
                        return content.decode("utf-8", errors="replace")
                except Exception:
                    pass
            if e.code == 429:
                wait = RATE_LIMIT_SECONDS * (2 ** attempt)
                append_log("collect_gutenberg", f"Rate limited (429) for book {book_id}, waiting {wait}s")
                time.sleep(wait)
                continue
            raise
        except Exception as e:
            if attempt == MAX_RETRIES - 1:
                raise
            time.sleep(RATE_LIMIT_SECONDS * (2 ** attempt))
    raise RuntimeError("Max retries exceeded")


def clean_gutenberg_text(text: str) -> str:
    if not text:
        return ""
    start_markers = [
        "*** START OF THE PROJECT GUTENBERG EBOOK",
        "*** START OF THIS PROJECT GUTENBERG EBOOK",
        "***START OF THE PROJECT GUTENBERG EBOOK",
    ]
    end_markers = [
        "*** END OF THE PROJECT GUTENBERG EBOOK",
        "*** END OF THIS PROJECT GUTENBERG EBOOK",
        "***END OF THE PROJECT GUTENBERG EBOOK",
    ]
    start_idx = 0
    for marker in start_markers:
        idx = text.find(marker)
        if idx != -1:
            start_idx = text.find("\n", idx) + 1
            break
    end_idx = len(text)
    for marker in end_markers:
        idx = text.find(marker)
        if idx != -1:
            end_idx = idx
            break
    cleaned = text[start_idx:end_idx]
    lines = [line.strip() for line in cleaned.split("\n")]
    lines = [line for line in lines if line]
    return "\n".join(lines)


def detect_bengali_content(text: str, min_ratio: float = 0.1) -> bool:
    if not text:
        return False
    bn_chars = sum(1 for ch in text if 0x0980 <= ord(ch) <= 0x09FF)
    total_chars = sum(1 for ch in text if ch.isalpha())
    if total_chars == 0:
        return False
    return (bn_chars / total_chars) >= min_ratio


def main():
    parser = argparse.ArgumentParser(description="Collect Bengali texts from Project Gutenberg")
    parser.add_argument("--max-articles", type=int, default=1000, help="Maximum works to collect")
    parser.add_argument("--resume", action="store_true", help="Resume from checkpoint")
    parser.add_argument("--state-name", default="collect_gutenberg", help="Checkpoint state name")
    args = parser.parse_args()

    state_name = args.state_name
    max_articles = args.max_articles

    state = load_checkpoint(state_name) if args.resume else {
        "completed": [], "failed": [], "seen_ids": [], "collected": 0, "updated_at": None
    }

    seen_ids = set(state.get("seen_ids", []))
    collected = state.get("collected", 0)

    append_log(state_name, "Fetching Bengali books from Gutendex catalog...")
    bengali_books = get_all_bengali_books()
    append_log(state_name, f"Found {len(bengali_books)} books with language=bn")

    for term in SEARCH_TERMS:
        if collected >= max_articles:
            break
        append_log(state_name, f"Searching for '{term}'...")
        found = search_books_by_term(term)
        append_log(state_name, f"  Found {len(found)} results")
        for book in found:
            if book["id"] not in seen_ids:
                bengali_books.append(book)
                seen_ids.add(book["id"])

    unique_books = {}
    for book in bengali_books:
        unique_books[book["id"]] = book
    books = list(unique_books.values())

    append_log(state_name, f"Total unique books to process: {len(books)}")

    results = []

    for book in books:
        if collected >= max_articles:
            break

        book_id = book["id"]
        if book_id in seen_ids:
            continue
        if str(book_id) in state["completed"]:
            continue

        seen_ids.add(book_id)

        title = book.get("title", f"Unknown_{book_id}")
        authors = ", ".join([a["name"] for a in book.get("authors", [])])
        languages = book.get("languages", [])
        subjects = book.get("subjects", [])
        download_count = book.get("download_count", 0)

        append_log(state_name, f"Fetching book {book_id}: {title} by {authors}")

        try:
            text = fetch_book_text(book_id)
            if not text:
                append_log(state_name, f"SKIP (empty text): {title}")
                continue

            cleaned = clean_gutenberg_text(text)
            if len(cleaned) < 500:
                append_log(state_name, f"SKIP (too short after cleaning): {title} ({len(cleaned)} chars)")
                continue

            if not detect_bengali_content(cleaned):
                append_log(state_name, f"SKIP (insufficient Bengali content): {title}")
                continue

            content_hash = sha256_bytes(cleaned.encode("utf-8"))

            snapshot_path = SNAPSHOT_DIR / f"{content_hash[:16]}.txt"
            snapshot_path.write_text(cleaned, encoding="utf-8")

            topic_id = "T31"
            for subj in subjects:
                subj_lower = subj.lower()
                if any(kw in subj_lower for kw in ["history", "historical", "bangladesh", "bengal"]):
                    topic_id = "T01"
                    break
                elif any(kw in subj_lower for kw in ["religion", "religious", "hindu", "muslim", "islam", "buddhist"]):
                    topic_id = "T34"
                    break
                elif any(kw in subj_lower for kw in ["folklore", "folk", "fairy tale", "legend"]):
                    topic_id = "T33"
                    break
                elif any(kw in subj_lower for kw in ["poetry", "poems", "verse"]):
                    topic_id = "T31"
                    break
                elif any(kw in subj_lower for kw in ["drama", "play", "theater"]):
                    topic_id = "T31"
                    break

            record = {
                "id": f"PG-BN-{content_hash[:12]}",
                "topic_id": topic_id,
                "subtopic": "gutenberg_work",
                "language": "bn",
                "content_type": "gutenberg_work",
                "text": cleaned,
                "source_id": "SRC-003",
                "source_url": f"https://www.gutenberg.org/ebooks/{book_id}",
                "revision_or_version": None,
                "source_published_at": None,
                "source_updated_at": None,
                "retrieved_at": utc_now(),
                "license": "Public Domain (US)",
                "license_url": "https://www.gutenberg.org/policy/permission.html",
                "attribution": f"Project Gutenberg, {authors}" if authors else "Project Gutenberg",
                "modification_notice": "Project Gutenberg boilerplate removed; plain-text extract",
                "evidence_locator": f"gutenberg.org/ebooks/{book_id}",
                "evidence_text_or_permitted_reference": cleaned[:500] + ("..." if len(cleaned) > 500 else ""),
                "generation_method": "api_extract",
                "verification_status": "pending",
                "reviewer_type": "automated",
                "privacy_status": "no_pii",
                "quality_flags": [],
                "split_group": f"gutenberg_{book_id}",
                "split": "unassigned",
                "content_hash": content_hash,
            }

            out_path = CORPUS_DIR / f"{record['id']}.jsonl"
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")

            state["completed"].append(str(book_id))
            collected += 1
            results.append(record)
            append_log(state_name, f"COLLECTED ({collected}/{max_articles}): {title} [{topic_id}] hash={content_hash[:12]}")

            time.sleep(RATE_LIMIT_SECONDS)

        except Exception as e:
            append_log(state_name, f"FAILED book {book_id} ({title}): {e}")
            state["failed"].append({"book_id": book_id, "title": title, "error": str(e), "at": utc_now()})

    state["collected"] = collected
    state["seen_ids"] = list(seen_ids)
    save_checkpoint(state_name, state)

    combined = CORPUS_DIR.parent / "gutenberg_bn_combined.jsonl"
    with open(combined, "a", encoding="utf-8") as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\n=== COLLECTION SUMMARY ===")
    print(f"Collected this run: {len(results)}")
    print(f"Total collected: {collected} / {max_articles}")
    print(f"Failed: {len(state['failed'])}")
    print(f"Output: {CORPUS_DIR} + {combined}")
    print(f"Checkpoint: {CHECKPOINT_DIR / f'{state_name}.json'}")


if __name__ == "__main__":
    main()