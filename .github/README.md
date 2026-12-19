# Bangla.ai — collaborative research workspace

Existing Bengali source collection, QA experiments, scripts and bounded review progress.
No model has been trained. Start with [PHASE1_STATUS.md](../PHASE1_STATUS.md),
[AGENTS.md](../AGENTS.md), and the [review board](../staging/parallel/board.md).
Older release quality and license claims are historical; factual verification and
license review remain pending. Reviewed staging data remains excluded from training.
This private repository shares the research workspace, not a validated model or dataset release.
Original attribution and source metadata are retained; publication does not resolve source licenses.

## Work together

```sh
git clone https://github.com/mdrafiullah1830/bangla.ai.git
cd bangla.ai
python3 -m pip install -r requirements.txt
```

The owner can invite a collaborator under Settings → Collaborators.
This repository is private: collaborators must accept an invitation before cloning.
Use branches and pull requests for changes that need review.
Before starting work, run `git pull --ff-only`. Coordinate ownership of files/jobs.
After reviewing your changes:

```sh
git add <files-you-changed>
git commit -m "Describe the change"
bash scripts/sync_repo.sh
```

The sync command pulls and pushes the current branch; it does not automatically
commit files or run in the background. Both collaborators must run it to exchange
updates. It stops on uncommitted edits or diverging history to avoid overwrites.
Resolve divergent work with a reviewed merge or pull request.
Credentials, agent session stores, caches and raw execution logs are excluded.
Persisted job states are snapshots, not proof of active workers on another machine.
