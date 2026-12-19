# Resume this project

1. Read root AGENTS.md, this folder's README.md, board.md, checkpoint.json,
   release_summary.json and manifest.json.
2. First wave job01–04 is finished and schema/provenance validated. Forty source
   reviews are merged, with original external outputs and coordinator edit logs
   preserved. Editorial/factual/license release is still pending; nothing promoted.
3. Jobs05–10 are prepared and waiting. Explicit external-transfer approval currently
   covers the first public batch only. Do not start later external transfers using
   those scoped consent markers.
4. Check run.json and logs before resuming. No worker from the first wave is left
   running. Cline's completed task is visible in VS Code. Kilo login was restored;
   its CLI free-auto route requested paid credits, so run_agent.py uses the same
   explicit free Nemotron 3.5 Lightning model selected in VS Code. No purchase.
5. OpenCode's JSON event session ID is in its stdout.log; Cline task history and
   Kilo CLI session IDs are retained by their existing apps. Do not reuse the old
   pre-project OpenCode Greeting session for new work.
6. Run: python3 staging/parallel/coordinator.py status
   Recheck/merge: python3 staging/parallel/coordinator.py merge
   Tests: python3 -m unittest discover -s staging/parallel/tests -v
7. Review pending editorial decisions before scaling QA production. Source coverage
   and licenses remain unfinished; T47 has no non-heldout input and T50 no corpus.

Session context is optional: all task inputs, ownership, raw responses, corrections,
checks, source splits and outputs needed to resume are persisted in this workspace.
