# BanglaBot coordination

Read `staging/parallel/README.md`, `board.md`, and the assigned job's `input.json`,
`PROMPT.md`, `run.json`, and `validation.json` before starting or resuming work.
Current work is bounded source/QA review for adapting an existing ~4B model.
No model has been trained. The old release's quality claims are historical;
`PHASE1_STATUS.md` records the corrected sample checkpoint.

## Ownership and restart

- Coordinator: task assignment, validation, integration, and release decisions.
- Workers: only their assigned `staging/parallel/jobs/jobXX/response.json`.
- Never edit another job, corpus, existing instructions, evaluation, or releases.
- One active task per external agent. Inspect live PID/session/log state before
  retrying. Existing validated outputs are reused; do not regenerate to fill quotas.
- All 50 topics are partitioned into ten five-topic jobs. First wave is job01–04;
  later jobs are prepared, not silently launched. The bounded pilot is 96 source
  excerpts maximum, not 100,000 generated training pairs.
- Persist progress in files. A chat ending does not start a scheduler or keep an
  agent working indefinitely. Resume from the saved queue, not chat memory.

## Review contract

Use full entities and actual evidence, with exact Bengali answer/evidence text.
Schema checks are not semantic or factual verification. Uncertain mappings stay
null; never choose a default subtopic. Consider historical Bengal even when a
place is now in India; broadly useful definitions need no Bangladesh keyword.
Never infer current policy, medical advice, or resolved licensing from snippets.
All results remain automated, factual verification pending, license needs_review,
and excluded from training. Preserve original source-level train/validation/test
assignments and heldout exclusions during future builds.

Keep raw external responses when applying coordinator corrections and record the
affected IDs/reasons in `coordinator_edits.json`. Only coordinator.py integrates
validated outputs. Editorial review and release remain separate gates.

## Execution

Use existing configured agent connections. Project trust and the first public
batch transfer approvals are documented under `staging/parallel/`; those markers
are records of user consent, not permission to expand the approved payload.
Never copy credentials into this project. No purchases, model downloads, training,
external publication, or full rebuild are part of these review jobs.

Commands and actual state: `staging/parallel/README.md` and `board.md`.
