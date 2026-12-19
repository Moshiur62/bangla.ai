#!/usr/bin/env python3
"""Collect Bengali Wikipedia articles for BanglaBot.

Uses the Wikipedia REST API (openly accessible, CC BY-SA 3.0).
Collects articles across: history, geography, culture, tourism, agriculture.
Rate-limited, resumable, with checkpoints and failure logs.

Output: corpus/wikipedia_bn/*.jsonl — one JSONL per article with full provenance.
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
CORPUS_DIR = ROOT / "corpus" / "wikipedia_bn"
CHECKPOINT_DIR = ROOT / "checkpoints"
LOG_DIR = ROOT / "logs"
SNAPSHOT_DIR = ROOT / "snapshots" / "wikipedia_bn"

for d in (CORPUS_DIR, CHECKPOINT_DIR, LOG_DIR, SNAPSHOT_DIR):
    d.mkdir(parents=True, exist_ok=True)

RATE_LIMIT_SECONDS = 1.0  # Wikipedia API polite delay
MAX_RETRIES = 3
USER_AGENT = "BanglaBot-Dataset/1.0 (educational research; local use only)"

# Wikipedia API endpoint for Bengali
API_BASE = "https://bn.wikipedia.org/w/api.php"

# Search terms per topic (Bengali) for Wikipedia collection
TOPIC_SEARCHES = {
    "T01": [  # History
        "বাংলাদেশের_ইতিহাস", "পলাশীর_যুদ্ধ", "১৯৫২_ভাষা_আন্দোলন",
        "মুক্তিযুদ্ধ", "মঘল_যুগ", "সুবর্ন_দ্বীপ"
    ],
    "T02": [  # Language Movement & Liberation War
        "ভাষা_আন্দোলন", "মুক্তিযুদ্ধ", "২১_ফেব্রয়ারি", "১৬_ডিসেম্বর",
        "স্বাধীনতা_দিবস", "বিজয়_দিবস", "একুশে_ফেব্রয়ারি"
    ],
    "T03": [  # Geography
        "বাংলাদেশের_ভূগোল", "পদ্মা_নদী", "যমুনা_নদী", "মেঘনা_নদী",
        "সুন্দরবন", "চট্টগ্রাম_পর্বতমালা", "বাংলাদেশের_জলবায়ু"
    ],
    "T04": [  # Constitution
        "বাংলাদেশ_সংবিধান", "মৌলিক_অধিকার", "সংশোধনী",
        "ন্যায়পালনা", "সরকার_রচনা"
    ],
    "T05": [  # Government & Local Administration
        "বাংলাদেশ_সরকার", "ইউনিয়ন_পরিষদ", "জেলা_প্রশাসন",
        "রাষ্ট্রপতি", "প্রধান_মন্ত্রী"
    ],
    "T06": [  # Citizen Services
        "জাতীয়_পরিচয়_পত্র", "পাসপোর্ট", "জন্ম_নিবন্ধন",
        "মৃত্যু_নিবন্ধন", "ই-টিন", "নাগরিক_সেবা"
    ],
    "T07": [  # Law & Legal Aid
        "বাংলাদেশের_আইন", "অদালত", "আইনি_সহায়তা",
        "দণ্ড_সহিত_আইন", "পরিবার_আইন", "সুপীম_কোর্ট"
    ],
    "T08": [  # Elections
        "নির্বাচন_কমিশন", "ভোটার_নিবন্ধন", "সंसদ_নির্বাচন",
        "পৌর_নির্বাচন", "ইউনিয়ন_পরিষদ_নির্বাচন"
    ],
    "T09": [  # Economy
        "বাংলাদেশের_অর্থনীতি", "জিডিপি", "মুদ্রাস্ফীতি",
        "বিদেশি_মুদ্রা", "বাজেট"
    ],
    "T10": [  # Banking & Personal Finance
        "বাংলাদেশ_ব্যাংক", "ব্যাংক_খাত", "ঋণ",
        "ইসলামী_ব্যাংকিং", "সঞ্চয়"
    ],
    "T11": [  # Digital Payments
        "বকাশ", "নাগদ", "রকেট",
        "ডিজিটল_পেমেন্ট", "মোবাইল_ভিত্তিক_অর্থ_স্থানান্তর"
    ],
    "T12": [  # Tax & Customs
        "আয়কর", "ভ্যাট", "কাস্টমস",
        "জাতীয়_রাজস্ব_বোর্ড", "কর_রিটার্ন"
    ],
    "T13": [  # Entrepreneurship
        "উদ্যোক্তা", "স্টার্টআপ", "ব্যবসা_নিবন্ধন",
        "মহিলা_উদ্যোক্তা", "ভেন্টুর_ক্যাপিটাল"
    ],
    "T14": [  # E-commerce
        "ই-কমার্স", "অনলাইন_বাজার", "ডিজিটল_মার্কেটিং",
        "গ্রাহক_অধিকার", "ডেলিভারি_সেবা"
    ],
    "T15": [  # Agriculture
        "বাংলাদেশের_কৃষি", "ধান_চাষ", "জুট", "চা_বাগান",
        "সার_বীজ", "সেচ_পদ্ধতি"
    ],
    "T16": [  # Fisheries
        "মৎস্য_চাষ", "নদী_মাছ", "সুন্দরবন_মাছ",
        "মৎস্য_প্রক্রিয়াকরণ", "মৎস্য_রপ্তানি"
    ],
    "T17": [  # Livestock
        "গাভী_পালন", "মুরগি_পালন", "পশুপ тонн",
        "পশুচিকিৎসা", "দugd_উਤ্পাদন"
    ],
    "T18": [  # Food & Nutrition
        "খাদ্য", "পুষ্টি", "রান্না", "ভাত", "মাছ", "শাকসব্জি"
    ],
    "T19": [  # General Health
        "স্বাস্থ্য", "সাধারণ_রোগ", "অষ্টausender",
        "হাসপাতাল", "ওষুধ"
    ],
    "T20": [  # Healthcare & Emergency Assistance
        "জরুরি_সেবা", "৯৯৯", "রক্ত_দান",
        "প্রথম_সহায়তা", "স্বাস্থ্য_হেল্পলাইন"
    ],
    "T21": [  # Maternal/Child/Adolescent Health
        "মাতৃ", "শিশু", "প্রসব", "টিকাদান", "গর্ভবতী"
    ],
    "T22": [  # Mental Health
        "মন", "অবসাদ", "চিন্তা", "মনোবিজ্ঞান", "মনস্বাস্থ্য"
    ],
    "T23": [  # School Education
        "প্রাথমিক", "মাধ্যমিক", "পাঠ্যপুস্তক", "স্কুল", "শিক্ষক"
    ],
    "T24": [  # Higher Education
        "বিশ্ববিদ্যালয়", "দাখিল_পরীক্ষা", "স্নাতক_উপাধি",
        "গবেষণা_অনudan", "উচ্চশিক্ষা"
    ],
    "T25": [  # Vocational Skills
        "প্রযুক্তিগত_শিক্ষা", "দক্ষতা_বিকাশ", "কম্পিউটার_কোর্স",
        "ভাষা_কোর্স", "শিক্ষানবিস_প্রশিক্ষণ"
    ],
    "T26": [  # Scholarships
        "বৃত্তি", "সরকারি_বৃত্তি", "মেধাবী_বৃত্তি",
        "विदेशী_বৃত্তি", "বৃত্তি_আবেদন"
    ],
    "T27": [  # Careers
        "চাকরি_বাজার", "সরকারি_চাকরি", "বিপি_সি_এস",
        "জীবনবৃত্ত", "কারrière_পরামর্শ"
    ],
    "T28": [  # Labour Rights
        "শ্রম_আইন", "সর্বনিম্ন_মজুরি", "কাজের_পরಿಸর",
        "শ্রম_সংগঠন", "কাজের_নিরাপত্তা"
    ],
    "T29": [  # Migration
        "বিদেশে_কাজ", "পাসপোর্ট_ভিসা", "প্রবাসী_বাংলাদেশী",
        "প্রবেশ_প্রক্রিয়া", "প্রত্যাবর্তন"
    ],
    "T30": [  # Bengali Language & Grammar
        "বাংলা_বর্ণমালা", "বাংলা_ব্যাকরণ", "বাংলা_বানান",
        "বিরাম_চিহ্ন", "চালত_bhasha"
    ],
    "T31": [  # Bengali Literature
        "বাংলা_সাহিত্য", "কবিতা", "উপন্যাস",
        "গল্প", "রবীন্দ্রনাথ_ঠাকুর"
    ],
    "T32": [  # Dialects/Banglish/Translation
        "সিলেটি_উপভাষা", "চাঁচগাঁইয়া_উপভাষা", "বাংলিশ",
        "বাংলা_অনুবাদ", "ভাষাবর্তন"
    ],
    "T33": [  # Culture & Heritage
        "পহেলা_বৈশাখ", "বাংলার_সংস্কৃতি", "রবীন্দ্রনাথ_ঠাকুর",
        "কাজী_নজরুল_ইসলাম", "নকশি_কাঁথা"
    ],
    "T34": [  # Religion & Harmony
        "ইসলাম", "হিন্দুধর্ম", "ধর্মীয়_উৎসব",
        "সাম্প্রদায়িক_স্বólogos", "মসজিদ_মন্দির"
    ],
    "T35": [  # Society & Communities
        "পরিবার_gyanch", "সামাজিক_র altéré", "সমাজ_সcutta",
        "এনজিও", "নাগরিক_ਸমాజ"
    ],
    "T36": [  # Rights & Inclusion
        "মহিলা_অধিকার", "শিশু_অধিকার", "প্রতিবন্ধী_অধিকার",
        "ছোটনৃগোষ্ঠী_অধিকার", "সomosiedade_অন্তর্ভুক্তি"
    ],
    "T37": [  # Tourism
        "সুন্দরবন", "কক্স_বাজার_সমুদ্রসৈকত", "সাজেক",
        "মহাস্থানগড়", "লালবাগ_কেল্লা"
    ],
    "T38": [  # Transport
        "সড়ক_পরিবহন", "রেলওয়ে", "নৌ_পরিবহন",
        "বিমানবন্দর", "ট্রাফিক_নিয়ম"
    ],
    "T39": [  # Land & Housing
        "ভূমি_মালিকানা", "দাখিল", "ভূমি_নিবন্ধন",
        "অবাস_পিকৌশল", "সম্পত্তি_বিবাদ"
    ],
    "T40": [  # Energy
        "বিদ্যুৎ_উৎপাদন", "গ্যাস_পেট্রোলিয়াম", "পুনরায়_উপযোগী_শক্তি",
        "লোড_শেডিং", "বিদ্যুৎ_বিল"
    ],
    "T41": [  # Water & Sanitation
        "পানীয়_পানি", "স্বাস্থyskópor", "বর্জ্য_পরিচালনা",
        "আর্সেনিক_দূষণ", "পানি_پور obtained"
    ],
    "T42": [  # Environment & Biodiversity
        "বন_ Bonnô", "বন্যপ্রाणी", "বন্য প্রাণী",
        "দূষণ", "ভুইষ্ঠ"
    ],
    "T43": [  # Climate & Disasters
        "বাঁটা", "বন্যা", "জলবায়ু_পরিবর্তন",
        "দুর্যোগ_ব্যবস্থাপনা", "আশ্রয়_কেন্দ্র"
    ],
    "T44": [  # Digital Literacy
        "কম্পিউটার_দক্ষতা", "ইন্টারনেট_ব্যবহার", "মোবাইল_ফোন_ব্যবহার",
        "অনলাইন_নিরাপত্তা", "ডিজিটল_সಂমিলন"
    ],
    "T45": [  # Cybersecurity & Privacy
        "অনলাইন_மோசடி", "তথ্য_গোপনীয়তা", "সোশ্যাল_মিডিয়া_নিরাপত্তা",
        "ইউসিবিসি_আইন", "পাসওয়ার্ড_নিরাপত্তা"
    ],
    "T46": [  # Software/AI/IoT
        "সফটওয়্যার_শিল্প", "কৃত্রিম_বুদ্ধিমত্তা", "অবজেক্টস_af_ইন্টারনেট_af_থিংস",
        "ফ্রিল্যান্সিং", "প্রযুক্তি_স্টার্টআপ"
    ],
    "T47": [  # Industry
        "পোষাক_শিল্প", "ওষুধ_শিল্প", "জাহাজ_নির্মাণ",
        "চামড়া_শিল্প", "শিল্প_নীতিমালা"
    ],
    "T48": [  # Science & Mathematics
        "বিজ্ঞান", "গণিত", "ভৌতত্ত্ব", "রসায়ন", "জীববিজ্ঞান"
        "বিজ্ঞান_যাদুঘর", "স্টեմ_ক্যারিয়ার"
    ],
    "T49": [  # Sports
        "ক্রিকেট", "ফুটবল", "পারম্পরিক_খেলা",
        "জাতೀಯ_খেলা_সংস্থা", "খেলার_ইভেন্ট"
    ],
    "T50": [  # Media Literacy & Fact-checking
        "খবর_উৎস", "নকল_খবর", "তথ্য_যাচাই",
        "মিডিয়া_নীতিশাসন", "ডিজিটল_মিডিয়া_সাক্ষরতা"
    ],
}

def utc_now():
    return datetime.now(timezone.utc).isoformat()

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def load_checkpoint(name):
    p = CHECKPOINT_DIR / f"{name}.json"
    if p.exists():
        return json.load(open(p, encoding='utf-8'))
    return {"completed": [], "failed": [], "collected": 0, "updated_at": None}

def save_checkpoint(name, state):
    state["updated_at"] = utc_now()
    with open(CHECKPOINT_DIR / f"{name}.json", "w", encoding='utf-8') as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def append_log(msg):
    with open(LOG_DIR / "collect_wikipedia.log", "a", encoding='utf-8') as f:
        f.write(f"[{utc_now()}] {msg}\n")

def api_request(params):
    """Make a rate-limited Wikipedia API request with retries."""
    url = API_BASE + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    last_err = None
    for attempt in range(MAX_RETRIES):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode('utf-8'))
        except Exception as e:
            last_err = e
            wait = (2 ** attempt) * 1.5
            append_log(f"API retry {attempt+1}/{MAX_RETRIES} for {url}: {e}")
            time.sleep(wait)
    raise last_err

def search_titles(search_term, limit=20):
    """Search Wikipedia for article titles matching a Bengali term."""
    data = api_request({
        "action": "query",
        "list": "search",
        "srsearch": search_term,
        "srlimit": limit,
        "format": "json",
    })
    return [item["title"] for item in data.get("query", {}).get("search", [])]

def get_extract(title):
    """Get article extract (plain text) and metadata via Wikipedia API."""
    data = api_request({
        "action": "query",
        "prop": "extracts|info|revisions",
        "explaintext": 1,
        "exsectionformat": "plain",
        "titles": title,
        "intoken": "edit",
        "rvprop": "timestamp|user|comment",
        "rvslots": "main",
        "format": "json",
    })
    pages = data.get("query", {}).get("pages", {})
    for page_id, page in pages.items():
        if page.get("missing"):
            return None
        extract = page.get("extract", "")
        revisions = page.get("revisions", [])
        rev = revisions[0] if revisions else {}
        return {
            "page_id": page_id,
            "title": title,
            "extract": extract,
            "revision_timestamp": rev.get("timestamp"),
            "revision_user": rev.get("user"),
            "content_model": page.get("contentmodel"),
            "page_len": page.get("pageid", 0),
        }
    return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--topics", default="T01,T03,T33,T37,T15",
                        help="Comma-separated topic IDs")
    parser.add_argument("--max-articles", type=int, default=100,
                        help="Max unique articles to collect")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()

    topic_ids = [t.strip() for t in args.topics.split(",")]
    max_articles = args.max_articles

    state_name = "collect_wikipedia"
    state = load_checkpoint(state_name) if args.resume else {
        "completed": [], "failed": [], "collected": 0, "updated_at": None
    }

    collected = state["collected"]
    seen_titles = set(state.get("seen_titles", []))
    results = []

    for tid in topic_ids:
        if collected >= max_articles:
            break
        searches = TOPIC_SEARCHES.get(tid, [])
        for term in searches:
            if collected >= max_articles:
                break
            append_log(f"Searching '{term}' for topic {tid}")
            try:
                titles = search_titles(term, limit=15)
            except Exception as e:
                append_log(f"SEARCH FAILED '{term}': {e}")
                state["failed"].append({"term": term, "topic": tid, "error": str(e), "at": utc_now()})
                save_checkpoint(state_name, state)
                time.sleep(RATE_LIMIT_SECONDS)
                continue

            for title in titles:
                if collected >= max_articles:
                    break
                if title in seen_titles or title in state["completed"]:
                    continue
                try:
                    art = get_extract(title)
                    time.sleep(RATE_LIMIT_SECONDS)
                    if not art or not art["extract"]:
                        append_log(f"SKIP (no extract): {title}")
                        continue
                    # Build record
                    text = art["extract"]
                    content_hash = sha256_bytes(text.encode('utf-8'))
                    snapshot_path = SNAPSHOT_DIR / f"{content_hash[:16]}.html"
                    # Store raw API JSON as snapshot
                    snapshot_path.write_text(json.dumps(art, ensure_ascii=False, indent=2), encoding='utf-8')

                    record = {
                        "id": f"WP-BN-{content_hash[:12]}",
                        "topic_id": tid,
                        "subtopic": "wikipedia_article",
                        "language": "bn",
                        "content_type": "encyclopedia_article",
                        "text": text,
                        "source_id": "SRC-001",
                        "source_url": f"https://bn.wikipedia.org/wiki/{urllib.parse.quote(title)}",
                        "revision_or_version": art.get("revision_timestamp"),
                        "source_published_at": None,
                        "source_updated_at": art.get("revision_timestamp"),
                        "retrieved_at": utc_now(),
                        "license": "CC BY-SA 3.0",
                        "license_url": "https://creativecommons.org/licenses/by-sa/3.0/",
                        "attribution": "Wikimedia Foundation, Wikipedia Bengali contributors",
                        "modification_notice": "Text extracted via Wikipedia API; plain-text extract, no modifications to content",
                        "evidence_locator": f"bn.wikipedia.org/wiki/{urllib.parse.quote(title)} (page_id={art['page_id']})",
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
                    # Write to corpus
                    out_path = CORPUS_DIR / f"{record['id']}.jsonl"
                    with open(out_path, "w", encoding='utf-8') as f:
                        f.write(json.dumps(record, ensure_ascii=False) + "\n")
                    seen_titles.add(title)
                    state["completed"].append(title)
                    collected += 1
                    results.append(record)
                    append_log(f"COLLECTED ({collected}/{max_articles}): {title} [{tid}] hash={content_hash[:12]}")
                except Exception as e:
                    append_log(f"FAILED {title}: {e}")
                    state["failed"].append({"title": title, "topic": tid, "error": str(e), "at": utc_now()})
                time.sleep(RATE_LIMIT_SECONDS)

    state["collected"] = collected
    state["seen_titles"] = list(seen_titles)
    save_checkpoint(state_name, state)

    # Append all results to a combined JSONL
    combined = CORPUS_DIR.parent / "wikipedia_bn_combined.jsonl"
    with open(combined, "a", encoding='utf-8') as f:
        for r in results:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\n=== COLLECTION SUMMARY ===")
    print(f"Topics: {topic_ids}")
    print(f"Collected this run: {len(results)}")
    print(f"Total collected: {collected} / {max_articles}")
    print(f"Failed: {len(state['failed'])}")
    print(f"Output: {CORPUS_DIR} + {combined}")
    print(f"Checkpoint: {CHECKPOINT_DIR / f'{state_name}.json'}")

if __name__ == "__main__":
    main()
