#!/bin/bash
# Set up the English vault on a new machine.
# Layout:
#   English/            <- open this folder in Obsidian
#   ├── base/           <- this repo: .obsidian, .claude, CLAUDE.md, scripts
#   ├── TOEIC/          <- content repo
#   ├── .obsidian  -> base/.obsidian
#   ├── .claude    -> base/.claude
#   └── CLAUDE.md  -> base/CLAUDE.md
# Usage: ./setup.sh [toeic-remote-url]
set -e
BASE_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(dirname "$BASE_DIR")"

for name in .obsidian .claude CLAUDE.md; do
    target="$ROOT_DIR/$name"
    if [ -L "$target" ]; then
        echo "ok      $name (link exists)"
    elif [ -e "$target" ]; then
        echo "skip    $name (a real file/folder is already there)"
    else
        ln -s "base/$name" "$target"
        echo "linked  $name -> base/$name"
    fi
done

if [ -d "$ROOT_DIR/TOEIC/.git" ]; then
    echo "ok      TOEIC (repo exists)"
elif [ -n "$1" ]; then
    git clone "$1" "$ROOT_DIR/TOEIC"
else
    echo "missing TOEIC: run ./setup.sh <toeic-remote-url>"
fi

if [ -f "$BASE_DIR/.obsidian/plugins/vocab-flashcard/package.json" ]; then
    echo "tip     cd .obsidian/plugins/vocab-flashcard && npm install  (only needed to build the plugin)"
fi
