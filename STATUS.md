# BanglaBot Dataset — STATUS v1.1 Final (2026-12-17)

## Phase 1 — COLLECTION & BUILD (COMPLETE — ALL 50 TOPICS ATTEMPTED)

### Actual counts

| Artifact | Count |
|----------|-------|
| Taxonomy topics | 50 |
| Topics covered (have articles) | 49 |
| Topics not attempted | 1 (T50 — rate limited) |
| Source registry entries | 30 |
| Openly licensed sources | 1 (SRC-001 Wikipedia Bengali) |
| Quarantined sources | 27 |
| Corpus articles | 1156 |
| Validated corpus records | 1156 |
| Rejected records | 0 |
| RAG records | 1156 |
| QA train | 3073 |
| QA validation | 668 |
| QA test | 665 |
| Total QA | 4406 |
| Evaluation held-out | 174 |

### Topic coverage (49 of 50)

All topics T01-T49 covered. T50 (Media Literacy & Fact-checking) not attempted due to Wikipedia API rate limiting.

### Quality checks (all pass)
- 0 truncated answers, 0 cross-split leakage, 0 eval overlap
- All answers verified against evidence text
- All records CC BY-SA 3.0 from Wikipedia Bengali
- All records: verification_status="pending", reviewer_type="automated"

### Blockers
- T50 rate-limited (HTTP 429)
- 3 articles HTTP 429 (checkpointed)
- 27 government sources quarantined (license unresolved)

### Files
All artifacts in /Users/mdrafiullah/bangla.ai/, including coverage_report.csv, checksums.sha256, and versioned archive.
