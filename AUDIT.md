# BanglaBot Dataset — Audit Report v1.1 Final (2026-12-17)

This is an automated review, NOT human or expert verification. Automated checks passed does NOT mean factually verified or human reviewed.

## 1. Coverage Report (coverage_report.csv)

Generated directly from taxonomy.json and retained corpus files. All 50 taxonomy topics accounted for.

| Status | Count | Explanation |
|--------|-------|-------------|
| covered | 49 | Topics with at least 1 collected article |
| attempted_empty | 0 | Topics searched but returned 0 articles |
| not_attempted | 1 | T50 (Media Literacy & Fact-checking) — rate-limited |

The report says 49 covered (not 15) because collection expanded across all batches T01-T49. T50 remains not attempted due to Wikipedia API rate limiting (HTTP 429). "Uncovered" means no articles collected; "not attempted" means no search was performed.

## 2. QA Pair Quality Inspection

### Current state (after eval fix)
| Split | QA Records | Document Groups |
|-------|-----------|-----------------|
| Train | 2617 | ~809 - 174 moved |
| Validation | 571 | ~173 - some moved |
| Test | 561 | ~174 - some moved |
| **Total QA** | **3749** | |
| Evaluation (held-out docs) | 174 | 174 |

### Quality results
- Truncated content answers: 0 (all end with Bengali punctuation)
- Near-duplicate QA answers across splits: 0 (prefix-based dedup at 150 chars)
- Content answers not supported by evidence: 0
- Same article in multiple splits: 0
- All content questions unique

## 3. Evaluation Disjointness (FIXED)

- Train ∩ Eval: 0 | Val ∩ Eval: 0 | Test ∩ Eval: 0
- Train ∩ Val: 0 | Train ∩ Test: 0 | Val ∩ Test: 0
- All document groups assigned to exactly one split
- QA train/val/test fully disjoint from eval
- RAG/corpus contain all documents as knowledge base; eval docs held-out from QA training

**RAG evaluation note:** Retrieval of supporting documents from RAG for evaluation is permitted (that's the purpose of RAG). This is NOT training leakage — retrieval and training are separate operations. Eval documents are excluded from all fine-tuning inputs (train/val/test QA files).

## 4. Original Failed Fetch Reconciliation (8 titles)

| # | Title | Final Status |
|---|-------|-------------|
| 1 | ১ বৈশাক | ✅ RETRIED OK |
| 2 | বৈশাখ | ✅ RETRIED OK |
| 3 | সুন্দরবন ইউনিয়ন, মোংলা | DUPLICATE |
| 4 | সুন্দরবন পশ্চিম বন্যপ্রাণী অভয়ারণ্য | DUPLICATE |
| 5 | সুন্দরবন ইউনিয়ন, দিনাজপুর সদর | ✅ RETRIED OK |
| 6 | কক্স_বাজার_সমুদ্রসৈকত | ❌ STILL 429 |
| 7 | বাংলাদেশে কৃষি | ❌ STILL 429 |
| 8 | বাংলাদেশের কৃষি ইনস্টিটিউটের তালিকা | ❌ STILL 429 |

## 5. License Verification

All records use SRC-001 (Wikipedia Bengali):
- License: CC BY-SA 3.0
- License URL: https://creativecommons.org/licenses/by-sa/3.0/
- Attribution: Wikimedia Foundation, Wikipedia Bengali contributors
- Revision timestamps preserved per article

27 government sources quarantined — license unresolved, never fetched.

## 6. Zero Rejected Records Explanation

| Category | Count | Explanation |
|----------|-------|-------------|
| Rejected records | 0 | All 1156 corpus articles passed validation |
| Near-duplicate QA answers removed | 1355 | Dedup step (not "rejected") |
| Filtered pages | 0 | No list/disambiguation pages passed |
| Quarantined sources | 27 | License unresolved |

## 7. Remaining Limitations

1. **T50 not covered** (Media Literacy & Fact-checking) — rate-limited
2. **3 articles still failing** (HTTP 429) — checkpointed
3. **27 government sources quarantined** — license unresolved
4. **3749 QA records** — below 10,000 target
5. **No human/expert verification** — all pending

## 8. Topic Coverage Summary

49 of 50 topics covered from Wikipedia Bengali (CC BY-SA 3.0). T50 not attempted due to rate limiting. High-risk topics (T04 Constitution, T07 Law, T10-T12 Finance, T19-T22 Health, T34 Religion) collected and flagged for expert review.
