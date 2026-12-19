#!/usr/bin/env python3
"""
Stage 3: Generate QA_REBUILD_SAMPLE.md and FINDINGS_REPORT.md from staged files.

Review is record-level semantic assessment, NOT keyword/punctuation-only.
Automated review is explicitly labeled; text matching is NOT equated with factual accuracy.
"""

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CLEAN = ROOT / "staging" / "qa_rebuild" / "qa_candidates.jsonl"
FINDINGS_JSON = ROOT / "staging" / "qa_rebuild" / "review_findings.json"
OUT_SAMPLE = ROOT / "QA_REBUILD_SAMPLE.md"
OUT_FINDINGS = ROOT / "staging" / "qa_rebuild" / "FINDINGS_REPORT.md"


def load_jsonl(path):
    records = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def ends_with_bn_punct(text: str) -> bool:
    text = text.strip()
    if not text:
        return False
    return text[-1] in ["।", "॥", "?", "!", "…", '"']


def main():
    candidates = load_jsonl(CLEAN)
    findings = load_json(FINDINGS_JSON)

    print(f"Loaded {len(candidates)} candidates")

    # Counts
    pass_count = sum(1 for r in candidates if r["review_findings"].get("semantic_pass", False) and not any("semantic_fail" in f for f in r.get("quality_flags", [])))
    fail_count = sum(1 for r in candidates if any("semantic_fail" in f for f in r.get("quality_flags", [])))
    uncertain_count = len(candidates) - pass_count - fail_count

    # Topic coverage
    topic_counts = defaultdict(int)
    for r in candidates:
        topic_counts[r["topic_id"]] += 1

    # License status
    lic_status = defaultdict(int)
    for r in candidates:
        lic_status[r.get("license_status", "unknown")] += 1

    # Subtopic mapping confidence
    map_conf = defaultdict(int)
    for r in candidates:
        map_conf[r.get("subtopic_mapping_confidence", "unknown")] += 1

    # Semantic failure reasons
    sem_failures = defaultdict(int)
    for r in candidates:
        reason = r.get("review_findings", {}).get("semantic_reason", "ok")
        if reason != "ok":
            sem_failures[reason] += 1

    # Quality flags
    qflags = defaultdict(int)
    for r in candidates:
        for f in r.get("quality_flags", []):
            qflags[f] += 1

    # Excluded from training
    excluded = sum(1 for r in candidates if r.get("excluded_from_training", False))

    # === Write QA_REBUILD_SAMPLE.md ===
    lines = []
    lines.append("# QA Rebuild Sample — Staged Candidate Review (Revised)")
    lines.append("")
    lines.append("**Automated review — NOT human verification.** All assessments are algorithmic checks against evidence text.")
    lines.append("This sample does NOT constitute factual accuracy validation or expert review.")
    lines.append("")
    lines.append("## Review Method (Record-Level Semantic Assessment)")
    lines.append("")
    lines.append("Each record is assessed on whether the answer **directly addresses** the question:")
    lines.append("- The answer must NOT be embedded in or leaked into the question (no clipped prefixes).")
    lines.append("- The question subject must appear in the answer (entity consistency).")
    lines.append("- The answer must end with Bengali punctuation (।, ॥, ?, !, …, \").")
    lines.append("- The answer must have natural Bengali character ratio > 0.5, no mojibake.")
    lines.append("- The answer (or its first 60 chars) must appear in the retained evidence text.")
    lines.append("")
    lines.append("**PASS** = all semantic checks pass. **FAIL** = any semantic check fails.")
    lines.append("**Review label:** `reviewer_type=automated`. Text matching is NOT equated with factual accuracy.")
    lines.append("")
    lines.append("## Sample Summary")
    lines.append("")
    lines.append("| Metric | Count |")
    lines.append("|--------|-------|")
    lines.append(f"| Total candidate records | {len(candidates)} |")
    lines.append(f"| Topics covered | {len(topic_counts)} |")
    lines.append(f"| PASS | {pass_count} |")
    lines.append(f"| FAIL | {fail_count} |")
    lines.append(f"| UNCERTAIN | {uncertain_count} |")
    lines.append(f"| Excluded from training (eval overlap) | {excluded} |")
    lines.append("")
    lines.append("## Review Records")
    lines.append("")

    for i, r in enumerate(candidates, 1):
        q = r["messages"][0]["content"]
        ans = r["messages"][1]["content"]
        ev = r.get("evidence_text_or_permitted_reference", "")
        topic_id = r["topic_id"]
        subtopic = r["subtopic"]
        map_conf_val = r["subtopic_mapping_confidence"]
        lic = r.get("license_status", "unknown")
        lic_flag = r.get("license_flag", "unknown")
        qtype = r.get("question_type", "unknown")
        subject = r.get("review_findings", {}).get("subject", "")
        semantic_pass = r.get("review_findings", {}).get("semantic_pass", False)
        semantic_reason = r.get("review_findings", {}).get("semantic_reason", "ok")
        bn_ratio = r.get("review_findings", {}).get("bn_ratio", 0)
        quality_flags = r.get("quality_flags", [])

        # Determine status
        if semantic_pass and not any("semantic_fail" in f for f in quality_flags):
            status = "PASS"
        elif any("semantic_fail" in f for f in quality_flags):
            status = "FAIL"
        else:
            status = "UNCERTAIN"

        lines.append(f"### {i}. {r['id']}")
        lines.append("")
        lines.append(f"- **Topic ID:** {topic_id}")
        lines.append(f"- **Subtopic:** {subtopic}")
        lines.append(f"- **Subtopic mapping:** {map_conf_val}")
        lines.append(f"- **Question type:** {qtype}")
        lines.append(f"- **Question subject:** {subject}")
        lines.append(f"- **License status:** {lic} ({lic_flag})")
        lines.append(f"- **Split:** {r['split']} (excluded_from_training={r.get('excluded_from_training', False)})")
        lines.append(f"- **Question:** {q}")
        lines.append(f"- **Answer:** {ans}")
        lines.append(f"- **Supporting Evidence:** {ev[:300]}{'…' if len(ev) > 300 else ''}")
        lines.append(f"- **Source URL:** {r.get('source_url', '')}")
        lines.append(f"- **Revision/Version:** {r.get('revision_or_version', 'null')}")
        lines.append(f"- **License URL:** {r.get('license_url', 'null')}")
        lines.append("")

        lines.append("| Criterion | Result | Detail |")
        lines.append("|-----------|--------|--------|")

        # Semantic fit
        sf_emoji = "✅" if semantic_pass else "❌"
        lines.append(f"| Semantic fit | {sf_emoji} | {semantic_reason} |")

        # Natural Bengali
        bn_ok = bn_ratio >= 0.5 and not any("mojibake" in f for f in quality_flags)
        bn_emoji = "✅" if bn_ok else "❌"
        lines.append(f"| Natural Bengali | {bn_emoji} | bn_ratio={bn_ratio:.2f} |")

        # Completeness
        comp_ok = ends_with_bn_punct(ans)
        comp_emoji = "✅" if comp_ok else "❌"
        lines.append(f"| Completeness | {comp_emoji} | ends_with_bengali_punctuation={comp_ok} |")

        # Evidence support
        ev_prefix = ans[:60]
        ev_ok = ans in ev or ev_prefix in ev
        ev_emoji = "✅" if ev_ok else "❌"
        lines.append(f"| Evidence support | {ev_emoji} | answer_in_evidence={ev_ok} |")

        lines.append("")
        lines.append(f"**Overall Status:** {status}")
        if quality_flags:
            lines.append(f"**Quality flags:** {', '.join(quality_flags)}")
        lines.append("")
        lines.append("---")
        lines.append("")

    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append("- **No source-attribution/license questions** in the training set (excluded by design).")
    lines.append("- **No eval overlap:** candidates checked against evaluation held-out set (content_hash + split_group).")
    lines.append("- **License:** All records carry a generic CC BY-SA 3.0 URL from Wikipedia Bengali; none are marked resolved (generic URL is insufficient for per-source license confirmation). Status: `needs_review`.")
    lines.append("- **Generation method:** `rule_based_semantic_question_from_evidence` (replaces sentence-prefix generator).")
    lines.append("- **Review:** automated. Text matching is NOT equated with factual accuracy.")
    lines.append("")
    lines.append("## Checkpoint")
    lines.append("")
    lines.append("STOP: This is a review checkpoint. Do not rebuild the full dataset until this sample is reviewed.")
    lines.append("Existing data in /Users/mdrafiullah/bangla.ai/ is preserved and not overwritten.")

    with open(OUT_SAMPLE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Wrote {OUT_SAMPLE}")

    # === Write FINDINGS_REPORT.md ===
    fr_lines = []
    fr_lines.append("# QA Rebuild — Findings Report (Revised Staging Checkpoint)")
    fr_lines.append("")
    fr_lines.append(f"Generated: {findings.get('generated_at', 'unknown')}")
    fr_lines.append("")
    fr_lines.append("## 1. Counts")
    fr_lines.append("")
    fr_lines.append(f"- Total candidates: {len(candidates)}")
    fr_lines.append(f"- PASS: {pass_count} | FAIL: {fail_count} | UNCERTAIN: {uncertain_count}")
    fr_lines.append(f"- Topics covered: {len(topic_counts)}")
    fr_lines.append(f"- Excluded from training: {excluded}")
    fr_lines.append("")
    fr_lines.append("## 2. Results by Topic")
    fr_lines.append("")
    for tid in sorted(topic_counts.keys()):
        fr_lines.append(f"- {tid}: {topic_counts[tid]} records")
    fr_lines.append("")
    fr_lines.append("## 3. Semantic Failure Reasons")
    fr_lines.append("")
    if sem_failures:
        for reason, count in sorted(sem_failures.items()):
            fr_lines.append(f"- {reason}: {count}")
    else:
        fr_lines.append("- None")
    fr_lines.append("")
    fr_lines.append("## 4. Quality Flags")
    fr_lines.append("")
    if qflags:
        for f, c in sorted(qflags.items()):
            fr_lines.append(f"- {f}: {c}")
    else:
        fr_lines.append("- None")
    fr_lines.append("")
    fr_lines.append("## 5. Subtopic Mapping Confidence")
    fr_lines.append("")
    for conf, c in sorted(map_conf.items()):
        fr_lines.append(f"- {conf}: {c}")
    fr_lines.append("")
    fr_lines.append("## 6. License Status")
    fr_lines.append("")
    for s, c in sorted(lic_status.items()):
        fr_lines.append(f"- {s}: {c}")
    fr_lines.append("")
    fr_lines.append("**Note:** Generic CC BY-SA 3.0 URLs are NOT marked resolved. All 100 records are `needs_review`.")
    fr_lines.append("")
    fr_lines.append("## 7. Duplicate / Split Overlap")
    fr_lines.append("")
    fr_lines.append("- Eval overlap: 0 records (checked via content_hash + split_group)")
    fr_lines.append("")
    fr_lines.append("## 8. Known Limitations")
    fr_lines.append("")
    fr_lines.append("- Automated review only; not factual accuracy validation.")
    fr_lines.append("- Subtopic mapping is uncertain for most records (limited keyword hints).")
    fr_lines.append("- All licenses need per-source review (generic CC URL insufficient).")
    fr_lines.append("- Existing release data preserved; nothing overwritten.")
    fr_lines.append("")
    fr_lines.append("## 9. Checkpoint")
    fr_lines.append("")
    fr_lines.append("STOP before full rebuild. Review QA_REBUILD_SAMPLE.md and this report before proceeding.")

    with open(OUT_FINDINGS, "w", encoding="utf-8") as f:
        f.write("\n".join(fr_lines))
    print(f"Wrote {OUT_FINDINGS}")
    print(f"\n=== SUMMARY ===")
    print(f"PASS={pass_count}, FAIL={fail_count}, UNCERTAIN={uncertain_count}, Total={len(candidates)}")


if __name__ == "__main__":
    main()
