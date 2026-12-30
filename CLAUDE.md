# English Vault

Obsidian vault for learning English. Notes are in Vietnamese, vocabulary is in `> [!vocab]` callout cards.

## Layout

The vault is split into several git repos that sit side by side:

```
English/              # open this folder in Obsidian / Claude Code
├── base/             # repo "base": .obsidian (plugins, settings), .claude (skills), CLAUDE.md, scripts
├── TOEIC/            # repo "TOEIC": TOEIC notes (Part 1–7, Daily, roadmap)
├── .obsidian  -> base/.obsidian
├── .claude    -> base/.claude
└── CLAUDE.md  -> base/CLAUDE.md
```

- Content goes into a content repo (`TOEIC/`, later others such as `Grammar/`). Never put notes in `base/`.
- Settings, plugins and skills go into `base/`.
- Images live in an `assets/` folder next to the note (`attachmentFolderPath: ./assets`).
- `base/setup.sh` creates the links and clones missing content repos on a new machine.
- `base/sync.sh` backs up every repo in snapshot mode: one commit per repo, amended and force-pushed each run (no history).

## Skills

- `custom-ipa`: add Vietnamese-style pronunciation with `<ruby>` tags.
- `vocab-illustrate`: turn a vocabulary list into `> [!vocab]` cards with pictures.
- `commit-and-push`: commit and push changes.

## Plugin

`base/.obsidian/plugins/vocab-flashcard` is the vocab-flashcard plugin (source + build). See its own CLAUDE.md.
