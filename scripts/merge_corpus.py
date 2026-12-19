#!/usr/bin/env python3
"""Merge multiple corpus sources, deduplicate, and prepare for QA generation.

Usage:
    python3 scripts/merge_corpus.py --input corpus/wikipedia_bn corpus/wikisource_bn corpus/gutenberg_bn --output corpus/merged.jsonl
"""

import argparse
import hashlib
import json
import sys
from pathlib import Path
from collections import defaultdict


def sha256_str(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def load_jsonl(path: Path):
    records = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def main():
    parser = argparse.ArgumentParser(description="Merge corpus sources and deduplicate")
    parser.add_argument("--input", nargs="+", required=True, help="Input corpus directories")
    parser.add_argument("--output", required=True, help="Output merged JSONL file")
    parser.add_argument("--dedup-threshold", type=float, default=0.0, help="Similarity threshold for near-deduplication (0=disabled, 0.95=default). Set to 0 to disable for speed.")
    args = parser.parse_args()

    all_records = []
    seen_hashes = set()
    duplicate_groups = defaultdict(list)

    for input_dir in args.input:
        input_path = Path(input_dir)
        if not input_path.exists():
            print(f"Warning: {input_path} does not exist, skipping", file=sys.stderr)
            continue

        # Find all JSONL files (skip combined files)
        jsonl_files = list(input_path.glob("*.jsonl"))
        jsonl_files = [f for f in jsonl_files if not f.name.endswith("_combined.jsonl")]

        print(f"Processing {input_path}: {len(jsonl_files)} files")

        for jsonl_file in jsonl_files:
            try:
                records = load_jsonl(jsonl_file)
                for rec in records:
                    content_hash = rec.get("content_hash")
                    if content_hash and content_hash in seen_hashes:
                        duplicate_groups[content_hash].append(rec.get("id", "unknown"))
                        continue
                    if content_hash:
                        seen_hashes.add(content_hash)
                    all_records.append(rec)
            except Exception as e:
                print(f"Error reading {jsonl_file}: {e}", file=sys.stderr)

    print(f"Total records after hash deduplication: {len(all_records)}")

    # Near-deduplication based on text similarity
    if args.dedup_threshold > 0 and len(all_records) > 1:
        from difflib import SequenceMatcher

        unique_records = []
        seen_texts = []

        for rec in all_records:
            text = rec.get("text", "")
            if not text:
                unique_records.append(rec)
                continue

            is_duplicate = False
            for seen_text in seen_texts:
                similarity = SequenceMatcher(None, text[:2000], seen_text[:2000]).ratio()
                if similarity >= args.dedup_threshold:
                    is_duplicate = True
                    break

            if not is_duplicate:
                unique_records.append(rec)
                seen_texts.append(text)

        print(f"Records after near-deduplication (threshold={args.dedup_threshold}): {len(unique_records)}")
        all_records = unique_records

    # Write merged output
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        for rec in all_records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"Merged corpus written to: {output_path}")
    print(f"Total records: {len(all_records)}")

    # Stats by source
    source_counts = defaultdict(int)
    topic_counts = defaultdict(int)
    for rec in all_records:
        source_counts[rec.get("source_id", "unknown")] += 1
        topic_counts[rec.get("topic_id", "unknown")] += 1

    print("\nBy source:")
    for src, count in sorted(source_counts.items()):
        print(f"  {src}: {count}")

    print("\nBy topic:")
    for topic, count in sorted(topic_counts.items()):
        print(f"  {topic}: {count}")


if __name__ == "__main__":
    main()