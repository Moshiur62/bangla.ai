# Exact Run Commands

Run from `/Users/mdrafiullah/bangla.ai/`. Python 3 required.

## 1. Build taxonomy
```bash
cd scripts
python3 build_taxonomy.py
```
Output: `taxonomy.json` (50 topics x 5 subtopics)

## 2. Run ingestion pipeline (batch mode)
```bash
cd scripts
python3 ingest.py --source-registry ../source_registry.jsonl --batch 5
```

## 3. Resume ingestion from checkpoint
```bash
cd scripts
python3 ingest.py --source-registry ../source_registry.jsonl --resume --batch 5
```

## 4. Re-run full registry (idempotent via checkpoint)
```bash
cd scripts
python3 ingest.py --source-registry ../source_registry.jsonl --batch 30
```

## Outputs
- `checkpoints/ingest.json` — resumable pipeline state
- `logs/ingest.log` — failure and progress log
- `logs/ingest_results.jsonl` — per-source fetch results
- `cache/*.html` — raw fetched snapshots
- `snapshots/*.html` — preserved source snapshots with SHA-256

## Notes
- Government sources (license "Not explicitly stated") are quarantined automatically — no automated fetch.
- Rate limit: 2 seconds between requests.
- Max retries: 3 with exponential backoff.
- Only standard library; no `pip install` needed for this stage.
