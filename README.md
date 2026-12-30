# English Vault: `base` repo

This repo holds the **Obsidian settings, plugins, Claude skills and scripts**. The notes are not here: they live in content repos that sit next to it (for example `TOEIC/`).

## Folder layout

```
Vaults/English/            ← open THIS folder in Obsidian / Claude Code
├── base/                  ← "base" repo (this repo)
│   ├── .obsidian/         settings + plugins (including vocab-flashcard)
│   ├── .claude/skills/    Claude Code skills
│   ├── CLAUDE.md          instructions for Claude
│   ├── README.md          this file
│   ├── setup.sh           sets the vault up on a new machine
│   └── sync.sh            backs up every repo to GitHub
├── TOEIC/                 ← "TOEIC" repo (notes)
├── .obsidian  -> base/.obsidian     (link)
├── .claude    -> base/.claude       (link)
└── CLAUDE.md  -> base/CLAUDE.md     (link)
```

## What are the 3 links in `English/`?

Obsidian only reads settings and plugins from the `.obsidian` folder **at the root of the vault** (`English/.obsidian`). Claude Code likewise only reads `.claude/` and `CLAUDE.md` from the folder it is opened in.

But these files should live in the `base` repo so they are backed up with git. So:

- The **real files** are in `base/`.
- `English/` only contains **links** (symbolic links) pointing into `base/`.

When Obsidian opens `English/.obsidian`, macOS follows the link to `base/.obsidian`. Settings changes, enabling/disabling plugins and the vocab-flashcard study data are all written straight into `base/`, so the `base` repo tracks everything.

The links were created with:

```bash
cd ~/Documents/Vaults/English
ln -s base/.obsidian .obsidian
ln -s base/.claude   .claude
ln -s base/CLAUDE.md CLAUDE.md
```

### Notes about the links

- The links **only exist on this machine**. They belong to no repo, so they are **not committed**.
- To see them: `ls -la ~/Documents/Vaults/English`. Lines with `->` are links.
- If a link is deleted, or on a new machine: run `./setup.sh` to recreate them.
- **Never delete** `base/.obsidian`. Those are the real files: deleting it loses all settings and plugins.

## Setting up on a new machine

```bash
mkdir -p ~/Documents/Vaults/English
cd ~/Documents/Vaults/English
git clone https://github.com/english-vault/base.git base
./base/setup.sh https://github.com/english-vault/TOEIC.git     # creates the 3 links + clones TOEIC
```

Then open `~/Documents/Vaults/English` in Obsidian.

To rebuild the vocab-flashcard plugin, also install its dependencies:

```bash
cd base/.obsidian/plugins/vocab-flashcard && npm install
```

## Backing up to GitHub (snapshot mode)

Git is used **for backup only**, with no history. Each repo always has **exactly 1 commit**.

```bash
cd ~/Documents/Vaults/English/base
./sync.sh
```

The script goes through every subfolder of `English/` that has a `.git` (base, TOEIC, …). For each repo:

1. `git add -A`. If nothing changed, the repo is skipped.
2. **Replaces** the only commit with the current state (`commit --amend`), with the message `Snapshot <date time>`.
3. Deletes the old commit's data from `.git` (`reflog expire` + `gc --prune=now`), so `.git` is only as big as the current files.
4. `push --force` to `origin/main`. A repo without a remote skips this step.

Consequences:

- **Old versions of a note cannot be restored** from git. If a file is deleted by mistake and `sync.sh` runs, it is gone on GitHub too. Obsidian's "File recovery" core plugin keeps local snapshots as a safety net.
- **Edit on one machine at a time.** The push uses `--force`, so GitHub always holds whatever the machine that last ran `sync.sh` had. On another machine, get the latest version before editing:
  ```bash
  git fetch && git reset --hard origin/main
  ```
- Do not use a plain `git commit`: it adds a new commit. If it happens, the next `sync.sh` run only amends the newest commit. To squash back to 1 commit, delete `.git` and `git init` again.

Git picks the repo from the folder you are in:

| You are in | Git commands apply to |
|---|---|
| `English/base/` | base |
| `English/TOEIC/` | TOEIC |

## Adding a new subject (for example Grammar)

```bash
cd ~/Documents/Vaults/English
mkdir Grammar && cd Grammar && git init -b main
git remote add origin https://github.com/english-vault/Grammar.git
```

`sync.sh` picks up the new repo automatically. Add a clone command to `setup.sh` if a new machine should download it too.

## Image links

The vault uses standard markdown links, not wiki links (`useMarkdownLinks: true`, `newLinkFormat: relative` in `.obsidian/app.json`):

```markdown
![](assets/vocabulary-shower.webp)
![225x225](../assets/vocabulary-park-ranger.webp)
```

- Images go into an `assets/` folder next to the note (`attachmentFolderPath: ./assets`).
- Paths are relative to the note. Spaces and accented characters are %-encoded (`my%20image.webp`).
- The vocab-flashcard plugin reads both this format and the old `![[...]]` format.

## Notes

- Do not open this vault at the same time as the `second-brain-with-obsidian` vault. The vocab-flashcard plugin in both would start the Chrome extension server on **the same port** and conflict.
- Only edit the vocab-flashcard plugin code in `base/.obsidian/plugins/vocab-flashcard`.
- New notes are created in `TOEIC/` by default (set in `.obsidian/app.json`).
