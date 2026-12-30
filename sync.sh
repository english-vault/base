#!/bin/bash
# Back up every repo of the English vault (base + content repos) to GitHub.
# Snapshot mode: each repo keeps exactly ONE commit. Every run replaces that commit with
# the current files, force-pushes it, and deletes the old data so .git does not grow.
# There is no history: an old version of a note cannot be restored from git.
# Usage: ./sync.sh
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(dirname "$BASE_DIR")"
MESSAGE="Snapshot $(date '+%F %H:%M')"

for repo in "$ROOT_DIR"/*/; do
    repo="${repo%/}"
    if [ ! -d "$repo/.git" ]; then
        continue
    fi
    echo "== $(basename "$repo") =="
    git -C "$repo" add -A

    if git -C "$repo" rev-parse -q --verify HEAD >/dev/null; then
        if git -C "$repo" diff --cached --quiet; then
            echo "nothing changed"
            continue
        fi
        # Replace the only commit instead of adding a new one
        git -C "$repo" commit -q --amend -m "$MESSAGE"
    else
        git -C "$repo" commit -q -m "$MESSAGE"
    fi
    echo "snapshot: $MESSAGE"

    # Drop the replaced commit and its files from .git
    git -C "$repo" reflog expire --expire=now --all
    git -C "$repo" gc -q --prune=now

    if git -C "$repo" remote | grep -q .; then
        git -C "$repo" push -q --force -u origin HEAD:main && echo "pushed (force)"
    else
        echo "no remote, skip push"
    fi
    du -sh "$repo/.git" | awk '{print ".git size: " $1}'
done
