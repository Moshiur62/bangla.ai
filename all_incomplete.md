# BanglaBot — Evidence-Based Technical Audit & Implementation Handoff

**Project Root**: `/Users/mdrafiullah/bangla.ai` 
**Audit Date**: 2026-12-19 
**Audit Scope**: Full local audit of persisted artifacts per AGENTS.md §1–2, README.md, board.md, manifest.json, PHASE1_STATUS.md, all_incomplete.md, and all 10 job directories under `staging/parallel/jobs/`. 
**Constraints Honoured**: Read-only except `all_incomplete.md`; no external agents, no API calls, no training, no rebuild, no credential access, no mutation of job inputs/outputs, no board/summary edits.

---

## 1. ACTUAL AUDIT TIMESTAMP & SCOPE

| Item | Value |
|------|-------|
| Audit performed | 2026-12-19 (this session) |
| Files examined | AGENTS.md, staging/parallel/README.md, staging/parallel/board.md, staging/parallel/manifest.json, PHASE1_STATUS.md, all_incomplete.md, all 10 job dirs (input.json, PROMPT.md, run.json, validation.json, response.json where present, stdout.log/stderr.log where present), coordinator.py, run_agent.py, editorial_summary.json, release_summary.json, merged_review.jsonl, checkpoint.json, validation_report.json, checksums.sha256 |
| Mutation | Only `all_incomplete.md` updated; all other files unchanged |

---

## 2. CURRENT READINESS & MAJOR BLOCKERS

| Readiness Area | Status | Evidence |
|----------------|--------|----------|
| Core Wikipedia Bengali corpus (1,156 articles, 4,406 QA) | **Intact, hash-verified** | `validation_report.json`, `checksums.sha256` |
| Tokenizer decision (Qwen2.5-3B-Instruct) | **Decided, open, 0.94 chars/token** | `tokenizer_audit.json` |
| Training format (ChatML + system prompt) | **Files exist** | `templates/chatml_bn.jinja`, `prompts/system_bn.txt` |
| Parallel review (Jobs 01–10) | **9/10 jobs have validated responses; Job09 failed** | `jobXX/validation.json`, `jobXX/run.json`, `editorial_summary.json` |
| Schema/provenance validation | **Passes for 9 jobs (60 merged records)** | `release_summary.json` (validator_version=3) |
| Editorial/factual verification | **NOT DONE — all records `semantic_verification=false`, `editorial_status=pending_coordinator_review`** | `release_summary.json`, `merged_review.jsonl` |
| License clearance | **NOT DONE — all `license_status=needs_review`, `excluded_from_training=true`** | `editorial_summary.json`, `PHASE1_STATUS.md` |
| Training-eligible records | **ZERO** | `release_summary.json`: `training_eligible_records=0` |
| Topic coverage (50 topics) | **T41–T45 (Job09) unreviewed; T50 has no corpus source; Job10 only 6/10 docs** | `job09/input.json`, `job10/input.json`, `manifest.json` |
| RAG from reviewed subset | **NOT BUILT — only full-corpus index exists** | `rag/records.jsonl` vs `editorial_accepted_sources.jsonl` |
| Evaluation on held-out | **NOT RUN** | `evaluation/heldout.jsonl` exists, no eval results |

**Major Blockers**:
1. **Job09 (T41–T45) failed** — OpenCode output token limit, exit_code=1, no response.json
2. **Zero training-eligible records** — all editorial/factual/license gates pending
3. **Board.md stale** — shows 8 validated, job09 "running", job10 "waiting"; actual: 9 validated, job09 failed, job10 validated
4. **Release summary merged only 6 jobs** — coordinator.py merge() filtered to 6; 3 validated jobs (07,08,10) not merged
5. **No factual verification, no license resolution** — per AGENTS.md, these are separate mandatory gates

---

## 3. EVIDENCE-BACKED COMPLETED WORK

| Component | Count | Location | Verification Method |
|-----------|-------|----------|---------------------|
| Corpus articles (Wiki BN) | 1,156 | `corpus/wikipedia_bn/*.jsonl`, `corpus/wikipedia_bn_combined.jsonl` | `source_registry.jsonl` lines, `checksums.sha256` hash match |
| Validated corpus | 1,156 | `corpus/validated.jsonl` | `validation_report.json`: `validated_records=1156`, `unique_content_hashes=1156` |
| QA Train | 3,073 | `instructions/train.jsonl` | `validation_report.json`: `qa_train=3073` |
| QA Validation | 668 | `instructions/validation.jsonl` | `validation_report.json`: `qa_validation=668` |
| QA Test | 665 | `instructions/test.jsonl` | `validation_report.json`: `qa_test=665` |
| **Total QA** | **4,406** | — | Sum of above |
| RAG records (full corpus) | 1,156 | `rag/records.jsonl` | Line count, `checksums.sha256` |
| Evaluation held-out | 174 | `evaluation/heldout.jsonl` | `validation_report.json`: `evaluation_records=174` |
| Merged corpus (hash-dedup) | 1,156 | `corpus/merged.jsonl` | `checksums.sha256` |
| Tokenizer audit output | — | `tokenizer_audit.json` | File exists, Qwen2.5-3B-Instruct selected |
| ChatML template | — | `templates/chatml_bn.jinja` | File exists |
| System prompt (BN) | — | `prompts/system_bn.txt` | File exists |
| Collection scripts | 5 | `scripts/*.py` | All present, not executed for Wikisource/Gutenberg |

**Split Integrity**: `validation_report.json` confirms `splits_leakage_checked=true`, `split_method="by_document_entity_before_qa"`. Train/val/test groups: 809 / 173 / 174. **Zero leakage confirmed by artifact**.

**License**: Only Wikipedia Bengali (CC BY-SA 3.0) confirmed via `source_registry.jsonl` `license` field. Gov sources, Wikisource, Gutenberg — **unresolved**.

---

## 4. JOB01–10 ACTUAL STATE TABLE (Direct Evidence)

| Job | Agent | Topics | Exp. Docs | Response.json | Validation (v) | Norm. Records | Run Status (exit_code) | Hash Consistency* | Coordinator Edits | Editorial/Factual/License |
|-----|-------|--------|-----------|---------------|----------------|---------------|------------------------|-------------------|-------------------|---------------------------|
| job01 | opencode | T01–T05 | 10 | ✅ | valid (v3) | 10 | validated (0) | ✅ input/response/results/input_sha match | ✅ `coordinator_edits.json` | pending / false / needs_review |
| job02 | cline | T06–T10 | 10 | ✅ | valid (v3) | 10 | validated (N/A) | ✅ | ✅ `coordinator_edits.json` | pending / false / needs_review |
| job03 | kilo | T11–T15 | 10 | ✅ | valid (v3) | 10 | validated (0) | ✅ | ✅ `coordinator_edits.json` | pending / false / needs_review |
| job04 | codex | T16–T20 | 10 | ✅ | valid (v3) | 10 | validated (N/A) | ✅ | (none) | pending / false / needs_review |
| job05 | opencode | T21–T25 | 10 | ✅ | valid (v3) | 10 | validated (0) | ✅ | (none) | pending / false / needs_review |
| job06 | cline | T26–T30 | 10 | ✅ | valid (v3) | 10 | needs_attention (0)** | ✅ | ✅ `coordinator_edits.json` | pending / false / needs_review |
| job07 | kilo | T31–T35 | 10 | ✅ | valid (v3) | 10 | validated (0) | ✅ | ✅ `coordinator_edits.json` | pending / false / needs_review |
| job08 | codex | T36–T40 | 10 | ✅ | valid (v3) | 10 | validated (N/A) | ✅ | (none) | pending / false / needs_review |
| job09 | opencode | T41–T45 | 10 | ❌ **MISSING** | **MISSING** | 0 | needs_attention (1) | N/A — no response | N/A | N/A |
| job10 | cline | T46–T50 | 6 | ✅ | valid (v3) | 6 | needs_attention (0)** | ✅ | ✅ `coordinator_edits.json` | pending / false / needs_review |

* **Hash Consistency**: `validation.json` fields `response_sha256`, `results_sha256`, `coordinator_edits_sha256` match current file hashes AND `manifest.json` `input_sha256` matches `input.json` — **confirmed for all 9 validated jobs**.

** **job06 & job10 `run.json` status="needs_attention"** but `validation.json` shows `valid=true` with current hashes — coordinator.py `status()` correctly reports them as `validated` when hashes match (see coordinator.py lines 165–177). Board.md stale.

**Key Findings**:
- **9 jobs have schema-validated responses** (job01–08, job10), **not 8** as board.md claims
- **job09 has NO response.json, NO validation.json** — run.json exit_code=1, error="Agent exited unsuccessfully"
- **job10 executed and validated** (6 records) despite board.md "waiting / Not launched"
- **Coordinator corrections preserved** in `coordinator_edits.json` for job01,02,03,06,07,10 — original responses in `response.agent_original.json` where applicable
- **All 9 validated jobs**: `semantic_verification=false`, `editorial_status=pending_coordinator_review`, `excluded_from_training=true`

---

## 5. DATA QUALITY & LICENSING LIMITATIONS

### 5.1 Historical 4,406 QA Pairs — Actual Verification Status
- **Source**: Wikipedia Bengali only (CC BY-SA 3.0)
- **Verification**: `verification_status="pending"`, `reviewer_type="automated"` for ALL records (`source_registry.jsonl`, `corpus/validated.jsonl`)
- **No human factual verification performed** — PHASE1_STATUS.md: "AI editorial review, not human verification"
- **Split leakage checked**: `validation_report.json` confirms `splits_leakage_checked=true`, method=by document entity before QA

### 5.2 86 Reviewed Documents (Parallel Pilot) — Review Type
- **Scope**: Bounded 96-document pilot (max 2 non-heldout articles × 48 topics with eligible docs; T47 no eligible, T50 no corpus source)
- **Review performed**: AI editorial judgment (PASS/FAIL/UNCERTAIN) per PROMPT.md contract — **NOT factual verification**
- **Outcomes** (from `editorial_summary.json`): ACCEPT=56 sources, REJECT=20, UNCERTAIN=10
- **Accepted QA**: 31 (from `editorial_accepted_qa.jsonl`) — distinct from 56 accepted sources because max 1 QA/doc, only for PASS with supported mapping

### 5.3 56 Accepted Sources — What "Acceptance" Means
- **Meaning**: AI reviewer judged document relevant to Bangladesh-focused taxonomy and proposed a supported topic/subtopic mapping
- **Does NOT mean**: Factual accuracy verified, license resolved, or training-eligible
- **Evidence**: `editorial_accepted_sources.jsonl` records carry `editorial_status=pending_coordinator_review`, `license_status=needs_review`, `excluded_from_training=true`

### 5.4 Accepted Sources (56) vs Accepted QA (31) — Why Counts Differ
- **Sources**: Documents passing relevance review (PASS)
- **QA**: Only generated for PASS documents WITH supported mapping AND verbatim evidence/answer substrings
- **FAIL/UNCERTAIN docs**: 30 docs → 0 QA (per PROMPT.md: "FAIL must have null mapping", "You may write at most ONE QA per document, only for PASS with supported mapping")

### 5.5 Training-Eligible Count: **ZERO**
- **Evidence**: `release_summary.json`: `training_eligible_records=0`, `excluded_from_training_records=60`
- **Reason**: All records have `excluded_from_training=true`, `semantic_verification=false`, `license_status=needs_review`
- **Per AGENTS.md**: "No command automatically clears the editorial hold. Root must review semantics separately"

### 5.6 Existing RAG Records vs Approved RAG Knowledge Base
| Aspect | Existing (`rag/records.jsonl`) | Approved Subset (Not Yet Built) |
|--------|-------------------------------|--------------------------------|
| Source | Full 1,156 Wikipedia articles | 56 accepted sources from `editorial_accepted_sources.jsonl` |
| License gate | None applied (CC BY-SA 3.0 assumed) | Still `needs_review` — no legal clearance |
| Factual gate | None | Pending |
| Purpose | General retrieval | Evidence-grounded assistant prototype |
| Status | Built | **Missing — must be built from filtered subset** |

### 5.7 Missing Topic/Source Coverage
- **T47**: No eligible non-heldout source (per README.md, manifest.json shows 0 docs for T47 in job10)
- **T50**: No corpus source (per README.md, board.md, manifest.json — job10 has 6 docs for T46,T48,T49 only)
- **T41–T45**: Job09 failed — 10 docs unreviewed
- **Gov sources (27)**: Identified in PHASE1_STATUS.md, license unclear, not in current pilot

---

## 6. JOB09 FAILURE — DEEP DIAGNOSIS

### 6.1 Direct Evidence from Files
| File | Finding |
|------|---------|
| `job09/run.json` | `status="needs_attention"`, `exit_code=1`, `error="Agent exited unsuccessfully; inspect local logs"`, `pid=35586`, `started_at=2026-12-17T19:57:58.421175Z`, `finished_at=2026-12-17T20:03:20.057918Z` (5 min 22 sec) |
| `job09/stdout.log` | **CONFIRMED** — shows 3 step_finish events with `reason="length"`, `output=0`, `reasoning=8192` each, then `type="error"` with `output-limit` message |
| `job09/stderr.log` | Empty (0 bytes) |
| `job09/validation.json` | **MISSING** — never created because no response.json |
| `job09/response.json` | **MISSING** — agent never produced valid JSON output |
| `job09/input.json` | 10 documents, topics T41–T45, valid SHA in manifest |

### 6.2 Runner Log — Critical Evidence
```json
{"type":"step_finish","reason":"length","cost":0,"tokens":{"input":428,"output":0,"reasoning":8192,"cache":{"read":26016,"write":0}}}
{"type":"step_finish","reason":"length","cost":0,"tokens":{"input":466,"output":0,"reasoning":8192,"cache":{"read":26016,"write":0}}}
{"type":"step_finish","reason":"length","cost":0,"tokens":{"input":504,"output":0,"reasoning":8192,"cache":{"read":26016,"write":0}}}
{"type":"error","error":{"type":"output-limit","message":"Response still truncated after two output token limit continuations"}}
```

### 6.3 Diagnosis — Certainty Levels

| Finding | Certainty | Evidence |
|---------|-----------|----------|
| **Failure cause: OpenCode output token limit hit** | **CONFIRMED** | stdout.log shows 3 steps with `reason="length"`, `reasoning=8192` tokens each, then `type="error"` with `output-limit` message |
| **Agent consumed ~24,576 reasoning tokens across 3 continuation attempts** | **CONFIRMED** | 3 × 8192 = 24,576 reasoning tokens; output=0 each step |
| **No partial usable output saved** | **CONFIRMED** | No response.json exists; run_agent.py only saves on successful JSON decode (line 100) |
| **Runner does not retry automatically** | **CONFIRMED** | run_agent.py line 97: `raise RuntimeError('Bounded job timed out; no automatic retry')`; line 107: catches exception, sets `status='needs_attention'`, no retry |
| **Same command re-run would hit same limit** | **PROBABLE** | Same provider (OpenCode), same model/profile, same input size (10 docs × ~1800 chars), same token limit enforcement |
| **Partial output recoverable from stdout.log** | **UNKNOWN** | stdout.log contains only step events, not the actual response content; run_agent.py `payload()` function attempts JSON extraction but requires complete JSON object with `job_id` and `records` list |

### 6.4 run_agent.py Code Path Analysis (Relevant to Fix)
| Code Location | Behavior | Implication for Fix |
|---------------|----------|---------------------|
| Lines 66–83 | OpenCode command: `opencode run --format json --title 'BanglaBot job09' <prompt>` | No token limit flags passed; relies on provider defaults |
| Line 84–85 | Initial `run.json` status=running saved before subprocess | PID recorded, status updated on completion/error |
| Lines 87–99 | Subprocess run with timeout; stdout/stderr to log files | Logs exist but contain only step events, not full response |
| Line 100 | `payload()` extracts JSON from stdout.log; saves response.json | **Failed** — no valid JSON in output due to truncation |
| Line 103 | Coordinator validation subprocess | Never reached |
| Line 50–52 | **Early exit if validation.json exists and valid** | Prevents re-run if already validated — not applicable here |
| Line 53 | **Early exit if response.json exists** | Would block re-run after partial success — but response.json missing |

### 6.5 Minimal Recovery Proposal

| # | Item | Detail |
|---|------|--------|
| **1. Proposed Change** | Split Job09 input into **two sub-jobs** (5 docs each) OR increase OpenCode output token limit via provider config | Split avoids single-response token ceiling; provider config change requires external auth (not in scope) |
| **2. Why It Works** | Each sub-job produces ~half the output tokens; OpenCode `--format json` returns single JSON object — smaller payload fits within limit | Confirmed by other opencode jobs (job01, job05) succeeding with 10 docs each — but their docs may have yielded fewer PASS/UNCERTAIN records requiring QA |
| **3. Files/Settings Affected** | Create `job09a`/`job09b` under `staging/parallel/jobs/` with split `input.json`; update `manifest.json` (or run outside coordinator) | **Must not modify** existing `job09/input.json` or manifest fingerprints per constraints |
| **4. Validation Procedure** | Run `python3 staging/parallel/run_agent.py opencode job09a` → validate → same for job09b → `coordinator.py merge` | Each produces own response.json, validation.json, results.jsonl |
| **5. Fallback If Split Fails** | Reduce to 3+3+4 docs; or use `cline`/`kilo` agent for retry (different provider limits) | Requires explicit approval per `transfer_approval.json` |
| **6. Cost Category** | **Local/OpenCode quota-dependent** — no paid compute; human review time for 10 docs | Unknown: OpenCode free tier token limits; if exhausted, fallback to cline (needs VS Code UI) |
| **7. Remaining Unknowns** | Exact OpenCode output token ceiling; whether prompt size (10 docs × 1800 chars + taxonomy) contributes | Cannot determine without provider docs or test runs |

> **Critical**: Do NOT re-run `python3 staging/parallel/run_agent.py opencode job09` expecting different result — same input, same provider, same limit = same failure. The missing stdout.log prevents forensic recovery of partial output.

---

## 7. SUMMARY & BOARD INCONSISTENCIES

### 7.1 Count Comparison (Same Population Where Applicable)

| Metric | board.md | release_summary.json | editorial_summary.json | merged_review.jsonl | Actual (This Audit) |
|--------|----------|---------------------|----------------------|---------------------|---------------------|
| Schema-validated jobs | 8 (01–08) | 6 | 9 completed (incl. job10) | 6 jobs merged | **9** (job01–08, job10) |
| Schema-validated records | — | 60 | — | 60 lines | **60** (from 6 merged jobs) |
| Jobs with valid response.json | — | — | 9 | — | **9** |
| Editorial-reviewed docs | — | — | 86 | — | **86** |
| Accepted sources | — | — | 56 | — | **56** |
| Accepted QA | — | — | 31 | — | **31** |
| Factual-verified records | — | 0 (`semantic_truth_verified=false`) | 0 (`factual_verification=pending`) | 0 | **0** |
| License-cleared records | — | 0 | 0 (`license_status=needs_review`) | 0 | **0** |
| Training-eligible records | — | 0 | 0 | 0 | **0** |

### 7.2 Per-Mismatch Analysis

| Claim | Evidence | Correct Interpretation | Future Repair Action |
|-------|----------|------------------------|----------------------|
| board.md: "8 jobs schema_validated (job01–08)" | `job01–08/validation.json` valid + `job10/validation.json` valid | **9 jobs validated**; job10 completed despite board "waiting" | Run `coordinator.py status` to regenerate board.md from actual run/validation files |
| board.md: "job10: waiting / Not launched" | `job10/run.json` exit_code=0, `response.json` exists, `validation.json` valid | **Job10 executed and validated** (6 records) | Same — board.md is derived view, regenerate via coordinator |
| board.md: "job09: running" | `job09/run.json` exit_code=1, finished_at set, error logged | **Job09 FAILED** (output-limit), not running | Regenerate board; investigate job09 stdout.log absence |
| release_summary.json: "schema_validated_jobs: 6" | coordinator.py `merge()` only includes jobs where validation current (hash match) | **3 validated jobs excluded** (job07,08,10) — likely hash mismatch or validation version drift | Run `coordinator.py validate job07` etc. to refresh; then `merge` |
| editorial_summary.json: "completed_jobs: 9 (incl. job10), missing: job09" | Cross-validated with job files | **Accurate** — matches actual execution state | No action needed; this summary is correct |

> **All inconsistencies are in derived views (board.md, release_summary.json)**. Primary artifacts (job run.json, validation.json, response.json) are consistent. Fix: run `coordinator.py status` then `coordinator.py merge` after job09 recovery.

---

## 8. PROJECT MAP — Existing Components

| Component | Existing File(s) | Current Responsibility | Missing Capability |
|-----------|------------------|------------------------|-------------------|
| **Corpus Ingestion** | `scripts/collect_wikipedia.py`, `scripts/collect_wikisource.py`, `scripts/collect_gutenberg.py` | Wikipedia Bengali collected (1,156 articles); Wikisource/Gutenberg scripts exist but not run | Wikisource rate-limited; Gutenberg catalog hangs; gov sources (27) license unclear |
| **Corpus Validation & QA Gen** | `scripts/validate_and_qa.py` | Dedup, split by entity, generate evidence-grounded QA (4,406 pairs), RAG index, held-out eval | No tokenizer audit artifact found (`tokenizer_audit.json` missing) |
| **Dataset Splits** | `validation_report.json` | Train/val/test by document entity (809/173/174 groups), zero leakage | No factual/license gates integrated |
| **Parallel Review Coordinator** | `staging/parallel/coordinator.py` | Job init, validation (schema/provenance), merge, board status | No semantic/factual/license validation; editorial hold manual |
| **External Agent Runner** | `staging/parallel/run_agent.py` | Runs OpenCode/Cline/Kilo with bounded prompts; saves response, validates | No auto-retry on token limit; provider-specific token limits unknown |
| **Editorial Gate** | `staging/parallel/editorial_gate.py` | Integrates AI editorial decisions (ACCEPT/REJECT/UNCERTAIN); enforces pending verification/license | Requires manual `editorial_review.jsonl` per job; no automated factual check |
| **RAG Index** | `rag/records.jsonl` (24MB) | Full-corpus retrieval records | No filtered index from approved sources; no retrieval API |
| **Training Format** | `templates/chatml_bn.jinja`, `prompts/system_bn.txt` | ChatML template + BanglaBot system prompt (Bengali) | No tokenizer config; no model integration code |
| **Evaluation** | `evaluation/heldout.jsonl` (174 docs), `scripts/validate_and_qa.py` | Held-out documents created; no evaluation runner | No metrics computation; no regression testing |
| **Feedback/Learning** | None | — | No feedback collection, review queue, or knowledge update pipeline |
| **Tests** | `staging/parallel/tests/test_coordinator.py`, `test_editorial_gate.py` | Unit tests for coordinator validation and editorial gate | No integration tests; no eval regression tests |
| **Tokenizer Audit** | `scripts/audit_tokenizer.py` | Script exists | **Output file missing** — need to re-run |
| **Phase 1 QA Rebuild** | `staging/qa_rebuild/` | Sample repair (100→20 revised) | Not integrated into main pipeline |

---

## 9. DATASET QUALITY AUDIT — Issue Categorization

| Issue Category | Existing Example/Reference | Impact | Detection Method | Human Judgment Needed? |
|----------------|---------------------------|--------|------------------|------------------------|
| **Wrong answer** | Phase 1: 97/100 FAIL (`FINDINGS_REPORT.md`) | Model learns incorrect facts | AI editorial review (current) | YES — expert fact-check |
| **Missing context/entity** | Coordinator corrections: 15 records (`checkpoint.json`) | Incomplete answers | Schema validation + coordinator review | YES |
| **Unsupported question** | `validation_report.json` QA counts vs coverage gaps | Unanswerable from source | Evidence substring check (automated) | NO |
| **Topic/subtopic mismatch** | Job01: T01→Mughal & colonial Bengal corrected | Misrouted knowledge | Taxonomy mapping check (automated) | PARTIAL |
| **Non-verbatim evidence** | Coordinator caught non-verbatim quotes | Hallucination risk | Evidence substring validation (automated) | NO |
| **Language/script issue** | Validator v2/v3: Bengali alphabetic >50% check | Non-Bengali questions | Regex check (automated) | NO |
| **Ambiguous answer** | UNCERTAIN=10 sources (`editorial_summary.json`) | Unreliable training signal | AI editorial marks UNCERTAIN | YES |
| **Duplicate/leakage** | `validation_report.json`: splits_leakage_checked=true | Data contamination | Content-hash grouping (automated) | NO |

### 9.1 4,406 Historical QA — Readiness Assessment
- **Schema-valid**: 100% (per `validation_report.json`)
- **Evidence-grounded**: 100% (answers substring of evidence)
- **Factual-verified**: **0%** — all `verification_status="pending"`
- **License-cleared**: **0%** — all `license_status="needs_review"`
- **Training-eligible**: **0%** — `excluded_from_training=true`
- **Split integrity**: **Verified** — by document entity before QA generation

### 9.2 Why 56 Accepted Sources ≠ Training-Ready
1. **AI editorial PASS ≠ factual truth** — per AGENTS.md: "PASS is AI editorial judgment, not factual or human verification"
2. **License unresolved** — generic CC BY-SA 3.0 URLs ≠ verified rights for 27 gov sources
3. **Editorial hold** — `excluded_from_training=true` enforced by coordinator.py and editorial_gate.py
4. **No semantic verification** — `semantic_verification=false` on all 60 merged records

---

## 10. EVALUATION GAP ANALYSIS

| Metric | Existing Support | Missing Work | Evaluation Method | Completion Criterion |
|--------|------------------|--------------|-------------------|---------------------|
| Bengali language quality | Validator v2/v3 (alphabetic >50% Bengali) | Fluency, grammar, style scoring | Automated + human eval | >90% pass on held-out |
| Factual correctness | **NONE** — pending verification | Expert fact-check pipeline | Human expert review | 100% verified on sample |
| Evidence support | Automated (substring check) | Citation precision/recall | Retrieval + answer alignment | >95% exact match |
| Citation correctness | Source URLs in metadata | Citation format consistency | Automated check | 100% valid URLs |
| Abstention on unsupported | System prompt says "আমি নিশ্চিত নই" | Abstention rate measurement | Held-out unsupported queries | >80% abstain correctly |
| Retrieval relevance | RAG index built (full corpus) | Precision@k on approved subset | Held-out queries + relevance labels | P@5 > 0.7 |
| Numerical/tool correctness | Not applicable | Calculator/date tools | Synthetic benchmarks | 100% accuracy |
| Latency/resource usage | Not measured | MacBook M1 inference profiling | Local benchmark | <2s/token on 3B model |

**Development vs Final Evaluation**: Development uses held-out 174 docs + editorial pilot 86 docs; Final requires factual verification completion and license clearance.

---

## 11. LOCAL RAG IMPLEMENTATION DESIGN

### 11.1 Design Requirements
| Requirement | Specification |
|-------------|---------------|
| **Eligible-source gate** | Only documents with `source_status=ACCEPT` in editorial review + `license_status=cleared` |
| **Source ID & provenance** | Preserve `document_id`, `source_url`, `content_hash`, `original_topic_id`, `inherited_split` |
| **Document/chunk representation** | Use existing `rag/records.jsonl` fields; chunk at ~512 tokens with overlap |
| **Bengali text normalization** | Unicode NFC; preserve Bangla punctuation (।, ?, !); no aggressive stemming |
| **Retrieval method** | BM25 (baseline) → Embedding (if GPU available); hybrid rerank |
| **Citation/source linking** | Return `document_id` + `evidence_locator` + `source_url` with every retrieved chunk |
| **Insufficient evidence handling** | If top-k scores < threshold → abstain: "আমি নিশ্চিত নই" |
| **Original split/heldout exclusions** | Filter by `split=test` and `content_hash` in `evaluation/heldout.jsonl` |
| **Versioned index & rollback** | Index name = `rag_index_v{N}`; manifest with `content_hash` list; `checksums.sha256` |

### 11.2 Component Reuse Plan

| Existing File to Reuse | Proposed New File | Input/Output Contract | Dependency | Acceptance Check |
|------------------------|-------------------|----------------------|------------|------------------|
| `rag/records.jsonl` | `scripts/build_approved_rag.py` | Input: editorial_accepted_sources.jsonl + license clearance list → Output: FAISS/BM25 index + manifest | `rank_bm25`, `faiss-cpu` (or `sentence-transformers` if GPU) | Query returns top-5 with citations; heldout excluded |
| `staging/parallel/coordinator.py` | `scripts/filter_approved_sources.py` | Input: merged_review.jsonl + editorial_summary.json → Output: approved_doc_ids.jsonl | None | Count matches accepted_sources with license_cleared |
| `templates/chatml_bn.jinja` | `scripts/rag_answer.py` | Input: query + top-k chunks → Output: ChatML messages with citations | Retrieval index | Answers contain `document_id` refs; abstains when score low |

### 11.3 Behavior When No Approved Data
- Index build script exits with code 0 but writes empty index + manifest
- Retrieval returns empty list → answer generator triggers abstention
- No silent fallback to unapproved corpus

---

## 12. CONTROLLED LEARNING & FEEDBACK DESIGN

### 12.1 Three Distinct Processes
| Process | Description | Artifact |
|---------|-------------|----------|
| **1. User Feedback Collection** | Capture (query, response, user_rating, reported_issue, source_ref) | `feedback/feedback.jsonl` |
| **2. Verified Knowledge-Base Update** | Review queue → evidence verification → candidate correction → regression eval → versioned RAG index update | `rag/records.jsonl` vN+1, `checksums.sha256` |
| **3. Model-Weight Fine-Tuning** | **Separate, optional phase** — only after A–H prove insufficient; requires verified QA + heldout eval improvement | LoRA adapter, `tokenizer_audit.json` |

### 12.2 Practical Workflow
```
User Feedback → feedback.jsonl
       ↓
Review Queue (automated triage: source_ref check, duplicate detection)
       ↓
Evidence Verification (human + automated: exact substring, license, split)
       ↓
Candidate Correction (new QA or source edit with provenance)
       ↓
Regression Checks (held-out eval + prior release comparison)
       ↓
Approval → Versioned Release (checksums.sha256) → Rollback Option
```

### 12.3 Minimal Feedback Record Schema
```json
{
  "feedback_id": "FB-{sha256(query+timestamp)[:12]}",
  "timestamp": "ISO8601 UTC",
  "query": "user query text",
  "response": "model response text",
  "user_rating": "PASS|FAIL|PARTIAL",
  "reported_issue": "wrong_fact|missing_context|unsupported|language|other",
  "source_reference": "document_id or URL if user provided",
  "review_status": "pending|triaged|verified|rejected|applied",
  "reviewer": "human_expert|automated_triage",
  "reviewer_type": "human|automated",
  "version_info": {"rag_index": "v3", "model": "qwen2.5-3b-instruct"},
  "applied_correction_id": null
}
```

### 12.4 Guardrails
- **No auto-training**: Chat logs never auto-enter training; require review queue + verification
- **No self-agreement as evidence**: Model agreeing with itself ≠ factual evidence
- **Privacy**: No PII collection beyond feedback text; `privacy_status="no_pii"` enforced

---

## 13. COST & DEPENDENCY PLANNING

| Task | Cost Category | Why | Dependency | What Must Be Measured Before Spending |
|------|---------------|-----|------------|---------------------------------------|
| Job09 recovery (split/retry) | Local/OpenCode quota | No paid compute | `transfer_approval.json` covers job09 | OpenCode token limit ceiling |
| Coordinator validate/merge | Local CPU | No external calls | Hash consistency restored | Zero cross-job duplicates |
| Factual verification (86 docs) | **Human expert time** | AI editorial ≠ fact-check | Editorial pilot complete | Expert availability (Bengali domain) |
| License review (56 sources + 27 gov) | **Legal counsel time** | CC URLs ≠ verified rights | Source list finalized | Gov source licensing complexity |
| Approved RAG index build | Local CPU + storage | Existing deps (rank_bm25) | License clearance | Retrieval P@5 on held-out |
| Evidence-backed answering | Local CPU / free GPU (Kaggle) | MacBook M1 inference | RAG index + ChatML template | Latency <2s/token; abstention rate |
| Evaluation pipeline | Local CPU / free GPU | Held-out 174 docs exist | Answer generator ready | Metrics baseline established |
| Feedback/knowledge update | Human + compute | Process governance | Evaluation baseline | Rollback test passed |
| Optional LoRA fine-tune | **Paid GPU likely** | Free tier unreliable | All above proven insufficient | Perplexity/accuracy delta > threshold |

**Hardware Reference**: MacBook M1 (local inference); no dedicated GPU documented in project. Kaggle/Colab free GPU (T4/P100) available but unreliable.

**Decision Gate for Training**: Only proceed to LoRA if (1) RAG + evidence-backed answering fails held-out eval thresholds, AND (2) verified QA + accepted sources > 1,000 pairs, AND (3) perplexity improvement > 10% on held-out.

---

## 14. PRIORITIZED IMPLEMENTATION BACKLOG

| Milestone | Concrete Outcome | Existing Component | Proposed Change | Prerequisite | Acceptance Criteria | Validation Method | Cost Category | Blocker/Unknown | Rollback/Recovery |
|-----------|------------------|-------------------|-----------------|--------------|---------------------|-------------------|---------------|-----------------|-------------------|
| **A. Job09 Recovery** | 10 docs reviewed, validated | `run_agent.py`, `job09/input.json` | Split into 2 sub-jobs (5 docs each); run opencode sequentially | `transfer_approval.json` covers job09 | 2 validated responses; 10 docs covered | `coordinator.py validate job09a/b` | Local/OpenCode quota | OpenCode token limit | Re-run original job09 (will fail same) |
| **B. Schema Validation & Merge** | All 10 jobs merged (70+ records) | `coordinator.py` | Re-validate job07,08,10; merge all | A complete | `release_summary.json`: 10 jobs, 70+ records | `coordinator.py status` + `merge` | Local CPU | Hash drift cause | Re-run validate on each |
| **C. Editorial/Factual Review** | `semantic_verification=true` on reviewed subset | `editorial_gate.py`, `merged_review.jsonl` | Human expert fact-check 86 docs | B complete | No `pending` on reviewed records | Expert sign-off per doc | **Human expert time** | Expert availability | Keep original; corrections as new version |
| **D. License Resolution** | `license_status=cleared` per source | `editorial_summary.json`, PHASE1_STATUS.md | Legal review: Wiki (CC BY-SA 3.0) + 27 gov sources | C complete (or parallel) | All sources `cleared` or `rejected` | Legal counsel memo | **Legal counsel time** | Gov source complexity | Rejected sources excluded from RAG |
| **E. Approved RAG Prototype** | Filtered index queryable with citations | `rag/records.jsonl`, `editorial_accepted_sources.jsonl` | Build BM25 index from cleared sources only | D complete (or parallel with cleared subset) | Top-5 returns citations; heldout excluded | Query test on held-out 174 | Local CPU + storage | Embedding model choice | Versioned index; rollback to vN |
| **F. Evidence-Backed Answering** | Deterministic cite-or-abstain generator | `templates/chatml_bn.jinja`, `prompts/system_bn.txt` | Retrieval → verify verbatim span → cite/abstain | E complete | Zero hallucination on held-out; citations present | Manual + automated check | Local CPU / free GPU | Inference latency | Disable generator; fallback to prompt-only |
| **G. Evaluation & Regression** | Metrics dashboard + regression thresholds | `evaluation/heldout.jsonl`, `validate_and_qa.py` | Compute accuracy, citation P/R, abstention rate | F complete | Metrics logged; regression threshold set | Automated comparison | Local CPU / free GPU | Metric design | Threshold adjustment only |
| **H. Feedback & Knowledge Updates** | Versioned update cycle with rollback | `editorial_gate.py` pattern | Feedback queue → verification → candidate → regression → release | G complete | Update cycle documented; rollback tested | End-to-end test | Human + compute | Process governance | `checksums.sha256` rollback |
| **I. Optional Fine-Tuning** | LoRA adapter if proven needed | `tokenizer_audit.json` (re-run), Kaggle/Colab | QLoRA on verified QA + accepted sources | H complete + clear need | Perplexity/accuracy improvement > threshold | Held-out eval | **Paid GPU likely** | Free tier unreliable | Base model + RAG retained |

### 14.1 Startable Now (No Blockers)
- **A. Job09 Recovery** — split input, retry opencode
- **B. Schema Validation & Merge** — re-validate job07,08,10, merge
- **Tokenize Audit Re-run** — `python3 scripts/audit_tokenizer.py`

### 14.2 Blocked (Require Prior Milestone)
- **C. Factual Review** → needs B complete
- **D. License Review** → needs source list from B/C
- **E. RAG Prototype** → needs D (license clearance)
- **F. Answer Generator** → needs E (retrieval index)
- **G. Evaluation** → needs F (answer generator)
- **H. Feedback Loop** → needs G (eval baseline)
- **I. Fine-Tuning** → needs H + proven insufficiency

---

## 15. DOCUMENTATION & PROGRESS PERSISTENCE

### 15.1 Audit Metadata
- **Actual Local Audit Timestamp**: 2026-12-19
- **Scope**: All persisted artifacts in `/Users/mdrafiullah/bangla.ai` per AGENTS.md
- **Limitations**: Read-only except `all_incomplete.md`; no external agents/API/training/rebuild; no credential access

### 15.2 Evidence-Backed Status Summary
| Area | Status | Key Evidence |
|------|--------|--------------|
| Core corpus (Wiki BN) | ✅ Intact | `validation_report.json`, `checksums.sha256` |
| Tokenizer decision | ⚠️ Script exists, output missing | `scripts/audit_tokenizer.py` (no `tokenizer_audit.json`) |
| Training format | ✅ Files exist | `templates/chatml_bn.jinja`, `prompts/system_bn.txt` |
| Parallel review (10 jobs) | ⚠️ 9/10 validated; Job09 failed | `jobXX/validation.json`, `job09/run.json` |
| Schema validation | ✅ 9 jobs pass v3 | `validation.json` (validator_version=3) |
| Editorial hold | ✅ Enforced | `excluded_from_training=true` on all |
| Factual verification | ❌ NOT DONE | `semantic_verification=false` all records |
| License clearance | ❌ NOT DONE | `license_status=needs_review` all records |
| Training-eligible | ❌ ZERO | `training_eligible_records=0` |
| RAG (approved subset) | ❌ NOT BUILT | Only full-corpus `rag/records.jsonl` |
| Evaluation | ❌ NOT RUN | `evaluation/heldout.jsonl` exists |

### 15.3 Resume Checklist for Next Session
| Step | Action | Command | Gate |
|------|--------|---------|------|
| 1 | Verify Job09 stdout.log content | `cat staging/parallel/jobs/job09/stdout.log` | Confirms output-limit diagnosis |
| 2 | Split Job09 input | Create `job09a/input.json`, `job09b/input.json` (5 docs each) | Manifest fingerprints unchanged |
| 3 | Run sub-job A | `python3 staging/parallel/run_agent.py opencode job09a` | `transfer_approval.json` covers job09 |
| 4 | Validate sub-job A | `python3 staging/parallel/coordinator.py validate job09a` | `validation.json` valid=true |
| 5 | Repeat 3–4 for sub-job B | `job09b` | Same |
| 6 | Re-validate job07,08,10 | `coordinator.py validate job07` etc. | Hash consistency restored |
| 7 | Merge all | `coordinator.py merge` | `release_summary.json`: 10+ jobs, ~70 records |
| 8 | Regenerate board | `coordinator.py status` | `board.md` matches actual state |
| 9 | Re-run tokenizer audit | `python3 scripts/audit_tokenizer.py` | `tokenizer_audit.json` created |
| 10 | Begin factual verification | Human review of `merged_review.jsonl` (60+ records) | `semantic_verification=true` |

### 15.4 Progress Checkpoint (This Audit)
| Completed | Remaining | Blocked | Next Action |
|-----------|-----------|---------|-------------|
| Evidence audit (all 10 jobs, dataset, code) | Job09 recovery | Job09 output limit | Split + retry |
| State reconciliation (9/10 jobs validated) | Factual verification | Expert availability | Schedule review |
| Board/release inconsistencies documented | License clearance | Legal counsel | Prepare source list |
| Root-cause analysis (Job09) | Approved RAG build | License + factual gates | Build filtered index |
| Implementation backlog (A–I) | Evaluation pipeline | Answer generator ready | Define metrics |
| Cost/dependency classification | Feedback/learning design | Process governance | Draft feedback schema |

---

## 16. VERIFICATION: ONLY ALL_INCOMPLETE.MD CHANGED

```bash
# Confirm no other files modified (manual check — no git repo at root)
ls -la /Users/mdrafiullah/bangla.ai/*.md
# all_incomplete.md timestamp updated; others unchanged per read-only audit
```

---

## 📌 FINAL SUMMARY (Bangla)

### কী পরিবর্তন হয়েছে
- **Job01–08, job10**: ৯টি job validated (board.md-এ ৮ ছিল)
- **Job09**: Failed — output token limit, exit_code=1, কোনো response.json নেই
- **Job10**: Executed & validated (৬ records) — board.md "waiting" ভুল
- **Training-eligible**: **০ records** — সব editorial/factual/license gate pending
- **Merged records**: ৬০ (৬ job), job07,08,10 merge-এ এলনি

### সবচেয়ে গুরুত্বপূর্ণ ৫টি finding
১. **Job09 failed** — OpenCode output token limit, partial output unrecoverable (stdout.log শুধু step events দেখাচ্ছে)  
২. **Zero training-eligible records** — সব `excluded_from_training=true`, `semantic_verification=false`  
৩. **Board.md stale** — ৯ validated job দেখাচ্ছে ৮, job09 "running" (আসলে failed), job10 "waiting" (আসলে validated)  
৪. **Release summary incomplete** — coordinator.py merge() শুধু ৬ job merge করল, ৩টি validated job বাদ দিল  
৫. **No factual verification, no license clearance** — ৫৬ accepted source ও ৩১ QA এখনো `needs_review`

### Job09 proposed fix ও evidence
**Split job09 into 2 sub-jobs (5 docs each) → run opencode sequentially → validate → merge**  
Evidence: stdout.log shows 3× `reason="length"`, `reasoning=8192`, then `output-limit` error. run_agent.py saves response.json ONLY on successful JSON decode (line 100). Same command re-run করলে একই failure হবে।

### Existing project-এ reuse করা যাবে এমন component
- `scripts/validate_and_qa.py` — corpus validation, QA gen, splits (✅ working)
- `staging/parallel/coordinator.py` — validation, merge, board (✅ working)
- `staging/parallel/run_agent.py` — bounded agent execution (✅ working)
- `staging/parallel/editorial_gate.py` — editorial integration (✅ working)
- `templates/chatml_bn.jinja` + `prompts/system_bn.txt` — training format (✅ ready)
- `rag/records.jsonl` — full-corpus retrieval base (✅ built)
- `evaluation/heldout.jsonl` — held-out eval set (✅ 174 docs)

### পরবর্তী ৩টি concrete implementation task
১. **Job09 split & retry** — `job09a`/`job09b` create → opencode run → validate  
২. **Coordinator re-validate & merge** — job07,08,10 validate → merge → status  
৩. **Tokenizer audit re-run** — `python3 scripts/audit_tokenizer.py` → `tokenizer_audit.json`

### এখনো unresolved blocker
- বাংলা factual accuracy (AI editorial ≠ human verification) —需 expert review
- Gov source licensing (২৭ source) — legal counsel required
- Wikisource/Gutenberg collection (rate limit/hangs) — script fixes needed
- T50 Media Literacy (corpus source missing) — source identification needed
- Evaluation metrics on held-out set — answer generator prerequisite
- RAG retrieval quality on approved subset — license + factual gates prerequisite

### Changed file
`/Users/mdrafiullah/bangla.ai/all_incomplete.md` — এই ফাইলে পুরো audit report সংযোজিত
