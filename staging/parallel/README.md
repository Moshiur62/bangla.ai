# Parallel source review

Ten bounded jobs cover 50 topics, five topics per job, with at most two non-heldout
articles per topic. Each job owns one directory; agents must not write outside it.
The first wave is job01 OpenCode, job02 Cline, job03 Kilo and job04 Codex.
Assignments do not mean a process was launched or a provider is authenticated.
Check each job's run.json/logs for actual execution and board.md for validation.

The queue is deliberately small. It audits relevance and taxonomy and permits at
most one evidence-grounded QA per document. It does not produce a full dataset or
train a model. T47 has no eligible non-heldout source; T50 has no corpus source.
Missing topics must be reported, not filled with invented questions.

## Commands

From the project root:

```sh
python3 staging/parallel/coordinator.py init
python3 staging/parallel/coordinator.py status
python3 staging/parallel/coordinator.py validate job01
python3 staging/parallel/coordinator.py merge
python3 -m unittest discover -s staging/parallel/tests -v
```

init is idempotent and preserves existing jobs. Never delete the manifest to rerun
it over active jobs. Each input includes the full taxonomy, trusted provenance,
a bounded excerpt and an inherited split. The PROMPT.md supplies the exact JSON
response contract. Agents write response.json; validation produces results.jsonl
and validation.json. Repeating validation uses the cache only when the response
and normalized output hashes still match and all protected release hashes match.

merge includes completed responses only and refuses invalid completed responses.
It writes staging/parallel/merged_review.jsonl; it never writes instructions/.
The coordinator alone owns merge/validation artifacts; external workers own only
their assigned job responses and execution logs. No network or model calls occur
inside coordinator.py. CLI execution/authentication is managed separately by the
root agent and run_agent.py.

## Meaning of validation

Validation checks schema, exactly-once document coverage, taxonomy branches,
full evidence and answer substrings, original source/hash/group evaluation
exclusion, trusted inherited splits and release integrity. It does not decide
semantic quality or factual truth. A PASS is the reviewing AI's editorial judgment.
The coordinator injects provenance from fingerprinted inputs, overriding no facts
based on an agent's claims. All records remain automated, factual verification
pending, license needs_review, and excluded_from_training=true. Generic license
URLs never establish resolved rights. Later review must preserve original splits.

manifest.json fingerprints protected release inputs and each job input.
board.md is a derived, atomically updated view. Persisted inputs, prompts,
responses and per-job logs allow another session to resume without conversation
history. Jobs may be retried independently; do not run two workers on one job.

## External execution and approvals

The installed CLI may use a different provider/model/profile from the corresponding
VS Code extension. Being signed into a UI does not prove CLI readiness or that a
model is free. Inspect actual authentication, selected model and job logs; report
payment/authentication failures without changing paid settings or retrying silently.
The prepared first-wave commands are:

```sh
python3 staging/parallel/run_agent.py opencode job01
python3 staging/parallel/run_agent.py cline job02
python3 staging/parallel/run_agent.py kilo job03
```

These commands require the existing explicit approval markers. transfer_approval.json records the first batch and the user's subsequent explicit
approval for job05/job09 (OpenCode/Nvidia), job06/job10 (Cline/Nvidia), and
job07 (Kilo Gateway). These approvals cover the prepared public excerpts only. cline_trust_approved.json records explicit Cline project trust. Same-user
approvals persist across sessions within their exact scope; do not bypass a trust
or transfer rejection with another CLI or profile. The runner allows one process
per agent and does not auto-promote staging output into training. It refuses an
existing response: inspect/correct/validate it instead of paying for another run.
Never store credentials, tokens, secret configuration or private login output in
logs, prompts, manifests or summaries.

## Resume after a context/session change

1. Read this README, manifest.json, board.md and each active job's run.json.
2. Run coordinator.py status. Review validation.json, coordinator.log, stdout.log
   and stderr.log only for relevant job results; avoid exposing secret material.
3. A persisted running state means inspect the live CLI/UI first. Do not retry a
   live job. Use at most one active job per external agent, including UI workers.
4. A response takes precedence over stale running state. Validate or correct the
   response; do not launch a second worker. Validated requires matching input,
   response and normalized-result hashes. Any changed result must be revalidated.
5. needs_attention includes blocked auth/model/trust/transfer and pending response
   validation. invalid_or_changed requires inspecting the recorded validator error.
6. After reviewing completed jobs, merge only valid outputs. The next session may
   reuse prior approvals within their recorded scope, including the explicit remaining-batch
   approval. Queue assignment alone is not permission for new payloads/providers. Keep all data excluded from training until later release work.

The board shows observed persisted states and error summaries, not an assertion
that a process is alive. Root owns external processes, approvals and job run state.

Validator version 2 also rejects optional questions whose Bengali alphabetic
characters are not more than half of all alphabetic characters. This is a language
format check only, not semantic verification. Older cached validations must be
rerun after this rule change; versioned caches prevent silently retaining an older
English-question acceptance.

## Coordinator editorial hold

Validator version 3 rejects alphabetic characters outside Bengali and ASCII Latin
in optional questions. ASCII Latin acronyms such as BS/EMS are permitted when the
question still has a majority of Bengali alphabetic characters. This catches script
intrusions, not meaning or truth. Version 2 validations must be rerun.

Every normalized record carries editorial_status=pending_coordinator_review and
excluded_from_training=true even after schema/provenance validation passes. The
board labels accepted results schema_validated explicitly. merge additionally
writes release_summary.json with separate schema-validated and editorial-pending
counts and zero training-eligible records. No command automatically clears the
editorial hold. Root must review semantics separately; corrected raw responses
should preserve the original and record coordinator edits instead of pretending
they were the external agent's original output. This pipeline verifies no semantic
truth and never promotes results into training or a release.

## Coordinator corrections

Raw external responses are retained as response.agent_original.json whenever
Codex edits the result. coordinator_edits.json identifies each affected document
and the reason. The current response.json is then a combined external-agent and
Codex artifact, not a claim that the external agent originally supplied every word.
This first wave caught wrong geographic exclusion, mixed-script questions and a
non-verbatim evidence quote. They were corrected with source comparison and an
explicit edit log. Schema validation still leaves editorial/factual release on hold.

No future process resumes magically when a chat ends: read persisted state, check
for live PIDs, then resume only the appropriate existing job. The runner is bounded
and cannot start unapproved later-wave external transfers. Current authorizations
are recorded locally without credentials; no provider keys were copied or changed.

## Current continuation

The user explicitly approved all remaining prepared public batches on continuation.
Do not ask again for those same payloads/providers. The first-wave-only notes in
older checkpoints describe historical state and are superseded by transfer_approval.json.
Cline jobs are executed through its configured VS Code Nvidia UI; the CLI is
provider-pinned to the same existing model but has not been used for these batches.
