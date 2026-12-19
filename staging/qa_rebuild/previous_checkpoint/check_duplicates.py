#!/usr/bin/env python3
"""
Stage 2: Check exact/near-duplicates and source/entity split overlap.
Explicitly exclude evaluation groups from any corpus intended for fine-tuning.

Inputs:  staging/qa_rebuild/qa_candidates.jsonl
         evaluation/heldout.jsonl
Outputs: staging/qa_rebuild/duplicate_check.json
         staging/qa_rebuild/qa_candidates_clean.jsonl (duplicates flagged, not removed)
"""

import json
import re
from collections import defaultdict
from pathlib import Path
from difflib import SequenceMatcher

ROOT = Path(__file__).resolve().parent.parent.parent
CANDIDATES = ROOT / "staging" / "qa_rebuild" / "qa_candidates.jsonl"
EVAL_FILE = ROOT / "evaluation" / "heldout.jsonl"
OUT_DUP = ROOT / "staging" / "qa_rebuild" / "duplicate_check.json"
OUT_CLEAN = ROOT / "staging" / "qa_rebuild" / "qa_candidates_clean.jsonl"


def load_jsonl(path):
    records = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def norm_text(s):
    return re.sub(r"\s+", "", s or "")


def find_near_duplicates(records, threshold=0.85):
    """Find near-duplicate QA pairs by answer text similarity."""
    clusters = []
    unassigned = list(records)
    while unassigned:
        seed = unassigned.pop(0)
        seed_text = norm_text(seed["messages"][1]["content"])
        cluster = [seed]
        remaining = []
        for rec in unassigned:
            rec_text = norm_text(rec["messages"][1]["content"])
            if len(seed_text) < 30 or len(rec_text) < 30:
                remaining.append(rec)
                continue
            sim = SequenceMatcher(None, seed_text, rec_text).ratio()
            if sim >= threshold:
                cluster.append(rec)
            else:
                remaining.append(rec)
        clusters.append(cluster)
        unassigned = remaining
    return clusters


def main():
    candidates = load_jsonl(CANDIDATES)
    eval_records = load_jsonl(EVAL_FILE)

    # Eval document content hashes
    eval_hashes = set()
    for r in eval_records:
        h = r.get("content_hash")
        if h:
            eval_hashes.add(h)

    print(f"Loaded {len(candidates)} candidates, {len(eval_records)} eval records")
    print(f"Eval document hashes: {len(eval_hashes)}")

    # 1. Check if any candidate is in eval set (by content_hash)
    eval_overlap = []
    for r in candidates:
        if r.get("content_hash") in eval_hashes:
            eval_overlap.append(r)

    # 2. Check split_group overlap with eval
    eval_split_groups = set()
    for r in eval_records:
        sg = r.get("split_group")
        if sg:
            eval_split_groups.add(sg)

    split_group_overlap = []
    for r in candidates:
        if r.get("split_group") in eval_split_groups:
            split_group_overlap.append(r)

    # 3. Near-duplicate detection among candidates
    clusters = find_near_duplicates(candidates)
    duplicate_clusters = [c for c in clusters if len(c) > 1]
    duplicate_records = []
    for c in duplicate_clusters:
        # Keep first, flag rest as duplicates
        duplicate_records.extend(c[1:])

    # 4. Exact duplicate content_hash check
    seen_hashes = {}
    exact_dups = []
    for r in candidates:
        h = r.get("content_hash")
        if h in seen_hashes:
            exact_dups.append({"original": seen_hashes[h], "duplicate": r["id"]})
        else:
            seen_hashes[h] = r["id"]

    # Build results
    result = {
        "total_candidates": len(candidates),
        "eval_overlap_count": len(eval_overlap),
        "eval_overlap_ids": [r["id"] for r in eval_overlap],
        "split_group_overlap_count": len(split_group_overlap),
        "split_group_overlap_ids": [r["id"] for r in split_group_overlap],
        "near_duplicate_clusters": len(duplicate_clusters),
        "near_duplicate_records": len(duplicate_records),
        "near_duplicate_ids": [r["id"] for r in duplicate_records],
        "exact_duplicates": exact_dups,
        "eval_hashes_count": len(eval_hashes),
        "eval_split_groups_count": len(eval_split_groups),
    }

    # Flag candidates: mark excluded_from_training if in eval or duplicate
    clean_records = []
    for r in candidates:
        is_dup = r["id"] in result["near_duplicate_ids"]
        is_eval_overlap = r["id"] in result["eval_overlap_ids"]
        is_split_overlap = r["id"] in result["split_group_overlap_ids"]
        r["duplicate_flag"] = is_dup
        r["eval_overlap_flag"] = is_eval_overlap
        r["split_overlap_flag"] = is_split_overlap
        r["excluded_from_training"] = is_dup or is_eval_overlap or is_split_overlap
        clean_records.append(r)

    # Write duplicate check report
    with open(OUT_DUP, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    # Write clean candidates (all 100, with flags set)
    with open(OUT_CLEAN, "w", encoding="utf-8") as f:
        for r in clean_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"\n=== DUPLICATE/SPLIT CHECK COMPLETE ===")
    print(f"Eval overlap: {len(eval_overlap)} records")
    print(f"Split group overlap: {len(split_group_overlap)} records")
    print(f"Near-duplicate clusters: {len(duplicate_clusters)} ({len(duplicate_records)} records)")
    print(f"Exact duplicates: {len(exact_dups)}")
    print(f"Records excluded from training: {sum(1 for r in clean_records if r['excluded_from_training'])}")
    print(f"Output: {OUT_DUP}")
    print(f"Output: {OUT_CLEAN}")


if __name__ == "__main__":
    main()
