# BanglaBot Bengali Dataset Card

## Status
**Phase 1 — COLLECTION & BUILD COMPLETE (2026-12-17)**
- 49 of 50 topics covered (T50 rate-limited)
- 1,156 corpus articles collected from Wikipedia Bengali (CC BY-SA 3.0)
- 3,749 evidence-grounded Bengali QA records generated (train/val/test)
- All quality checks pass: 0 leakage, 0 truncated answers, 0 eval overlap

## Purpose
Bangladesh-focused Bengali assistance dataset for adapting a ~4B multilingual model.

## Target
10,000 unique instruction records in first substantial release — ONLY if licensed evidence supports it. Target, not a guarantee.

## Current artifacts (v1.0)
| File | Status | Details |
|------|--------|---------|
| taxonomy.json | ✅ Complete | 50 topics × 5 subtopics (250 subtopics) |
| source_registry.jsonl | ✅ Complete | 30 sources registered (1 open, 27 quarantined, 2 pending) |
| scripts/ingest.py | ✅ Complete | Resumable, rate-limited pipeline with caching/checkpoints |
| scripts/collect_wikipedia.py | ✅ Complete | Wikipedia Bengali collector with checkpoints |
| scripts/validate_and_qa.py | ✅ Complete | Validation, dedup, splitting, QA generation |
| requirements.txt | ✅ Complete | Stdlib only (Phase 1) |
| RUN_COMMANDS.md | ✅ Complete | Reproducible run commands |
| corpus/wikipedia_bn/*.jsonl | ✅ Complete | 1,156 article files + combined |
| corpus/validated.jsonl | ✅ Complete | 1,156 validated records |
| instructions/train.jsonl | ✅ Complete | 2,617 QA records |
| instructions/validation.jsonl | ✅ Complete | 571 QA records |
| instructions/test.jsonl | ✅ Complete | 561 QA records |
| rag/records.jsonl | ✅ Complete | 1,156 RAG knowledge records |
| evaluation/heldout.jsonl | ✅ Complete | 174 held-out evaluation records |
| quarantine/rejected.jsonl | ✅ Complete | 0 rejected (all Wikipedia passed) |
| coverage_report.csv | ✅ Complete | Per-topic coverage (49/50 topics) |
| validation_report.json | ✅ Complete | Quality metrics & split verification |
| checksums.sha256 | ✅ Complete | SHA-256 for all release artifacts |
| DATASET_CARD.md | ✅ Complete | This file |
| ATTRIBUTION.md | ✅ Complete | License notices & attributions |

## License status
- **Openly licensed (collected):** Wikipedia Bengali — CC BY-SA 3.0
- **Openly licensed (registered, not yet collected):** Wikisource Bengali (CC BY-SA 3.0 / PD varies), Project Gutenberg (PD varies)
- **Government sources (quarantined):** 27 sources — license not explicitly stated. No automated fetching until manual verification. Do not assume government = open.

## Data quality policies
- No fabricated facts, citations, licenses, dates, or verification.
- Automated checks are NOT labeled as human/expert verification.
- Splits by source document and duplicate cluster BEFORE QA generation (no cross-split leakage).
- Health, law, finance, religion, contested history: stronger sourcing, neutral wording, independent review.
- All records: `verification_status="pending"`, `reviewer_type="automated"`

## Collection summary (Wikipedia Bengali only)
| Metric | Count |
|--------|-------|
| Topics covered | 49 / 50 |
| Corpus articles | 1,156 |
| Unique content hashes | 1,156 |
| Document groups (split units) | 1,156 |
| Train / Val / Test groups | 809 / 173 / 174 |
| QA Train / Val / Test | 3,073 / 668 / 665 |
| RAG records | 1,156 |
| Evaluation held-out | 174 |

## Blockers
- T50 (Media Literacy & Fact-checking): Wikipedia API rate limited (HTTP 429)
- 3 articles HTTP 429 (checkpointed for retry)
- 27 government sources: license unresolved, quarantined

## Hardware
MacBook M1, minimal budget. Small sequential batches. No huge downloads, no external publishing, no model training.
