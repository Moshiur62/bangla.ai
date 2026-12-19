#!/usr/bin/env bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
if [ -n "$(git status --porcelain)" ]; then
  echo 'Commit or stash your changes before syncing.' >&2
  exit 1
fi
branch=$(git symbolic-ref --quiet --short HEAD)
git pull --ff-only origin "$branch"
git push -u origin "$branch"
