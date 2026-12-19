# Current QA quality checkpoint — Phase 1 complete

This checkpoint supersedes the QA-quality claims in the older STATUS.md,
README.md and archived release. Those historical release files are preserved.

- All 100 previous candidates reviewed by AI: 97 FAIL, 2 UNCERTAIN, 1 PASS.
- 20 questions rewritten across 17 topics, with explicit taxonomy mapping and
  retained source evidence. They pass AI editorial review, not human verification.
- All 20 remain staging-only and excluded from training. Licenses need review.
- Zero heldout evaluation source/group/hash overlaps and no within-sample
  near-duplicates at the documented threshold. 1,167 release files unchanged.
- Existing source splits: 15 train, 3 validation, 2 test. Preserve these assignments
  during a later build; do not move all 20 into training.

Artifacts: QA_REBUILD_SAMPLE.md, staging/qa_rebuild/original_100_review.jsonl,
staging/qa_rebuild/FINDINGS_REPORT.md, staging/qa_rebuild/review_findings.json.
Reproduce: python3 staging/qa_rebuild/generate_sample.py
Check: python3 staging/qa_rebuild/check_duplicates.py

Scope complete: sample quality repair and review checkpoint. Full dataset repair,
license verification, topic coverage expansion and training remain later phases.
No full rebuild, model training or publication performed.
