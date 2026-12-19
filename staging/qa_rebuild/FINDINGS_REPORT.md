# Phase 1 — QA quality review complete

All 100 original candidates reviewed: {"FAIL": 97, "UNCERTAIN": 2, "PASS": 1}.
The former 100 PASS claim is withdrawn. Full questions, answers, source URLs,
record-level decisions and reasons: original_100_review.jsonl.

Created 20 revised examples across 17 topics.
See QA_REBUILD_SAMPLE.md. Full entities retained; questions ask specific facts
stated in evidence. Explicit per-record taxonomy assignments replace the default
first-subtopic fallback. Unreviewed records cannot auto-pass.

Checks: zero evaluation-source/group/hash overlap; zero within-sample near
 duplicates at 0.85 answer similarity; answers and evidence match original corpus;
valid taxonomy branches; 1167 release files unchanged.
Existing source split memberships: {'train': 15, 'test': 2, 'validation': 3}. All examples remain staging
only and excluded from training; inherit source-document splits in any later build.

AI editorial/automated review is not human/expert factual verification. Matching
words or punctuation never determines semantic PASS. No external fact or license
verification was performed. All licenses remain needs_review; generic CC URLs are
unverified metadata. Old checkpoint retained in previous_checkpoint/.

Phase 1 is complete at the bounded sample checkpoint. No full rebuild or training.
Phase 2 remains: verify licenses, clean/expand source data, address topic coverage,
and rebuild the full dataset with source-document split protection.
