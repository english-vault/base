# Vocab Flashcard: Obsidian plugin

An Obsidian plugin for studying vocabulary from `> [!vocab]` cards in notes. It has these study modes: Flashcard, Quiz, Advanced quiz, Typing, Advanced typing, Check, Dictation, Shooter and Match. It also has a study-time stats tab and a local HTTP server that receives words from a Chrome extension.

## Build

- `npm run build`: runs type-check (`tsc -noEmit -skipLibCheck`) and then the esbuild production bundle, which writes `main.js`.
- `npm run dev`: esbuild in watch mode.
- The entry point is `src/Main.ts`, set in `esbuild.config.mjs`.
- `main.js` is committed, so rebuild it after every change to `src/`.
- Format with `npx prettier --write "src/**/*.ts"`. The settings are in `.prettierrc`.

## Architecture

The code is organized by feature. Each feature is split into layers, like Java Spring Boot.

```
src/
├── Main.ts                 # entry point, only exports the plugin
├── App/                    # plugin class: wires up and registers every feature
├── Common/
│   ├── Constants/          # app-wide constants
│   ├── Ui/                 # UI pieces shared by several features
│   └── Utils/              # pure helpers (Array, Text, Date, Duration, Dom, Editor)
└── Features/<Feature>/
    ├── Controller/         # Obsidian entry points: commands, ribbon, modal, ItemView, HTTP
    ├── Service/            # business logic, no direct I/O
    ├── Repository/         # data access: vault, adapter files, localStorage, external API
    ├── Model/              # types and interfaces
    ├── View/               # DOM rendering
    └── Constants/          # feature constants
```

The features are Vocab, Study (with `Modes/<Mode>/` for each study mode), Tracking, Stats, Pronunciation, Clip, Editor and CardDecoration.

- Code that is repeated goes into `Common/Utils` or `Common/Ui`. Do not copy and paste it.
- Do not import `obsidian` anywhere under `Features/Clip/Server` or `Features/Clip/Service`. That code also runs under plain Node.
- Data is stored in `data/YYYY.json`, one file per year. Writes go to a temp file first and are then renamed over the real file.

## Code style rules

### Naming
- File names and folder names use PascalCase: `Features/Study/Modes/QuizPro/QuizProMode.ts`.
- Variables, functions and methods use camelCase. Classes, interfaces and types use PascalCase. Constants use UPPER_SNAKE_CASE.
- Names must say clearly what the thing is. Do not use cryptic abbreviations.

### Formatting
- Indent with 4 spaces.
- Every `if` / `else` / `for` / `while` block has `{}`, even when the body is a single line.
- Do not use the ternary operator `? :`. Use `if` / `else` instead.
- Write object literals one property per line, JSON-style:
  ```ts
  typing: {
      label: "Gõ chữ",
      icon: "keyboard",
      desc: "Gõ lại đoạn văn trộn từ vựng",
  },
  ```
  This applies everywhere, including small objects such as `createDiv({ cls, text })`.
- Use trailing commas, and keep lines to 120 characters at most.

### Comments
- Write comments in English.
- Use only `//` line comments. Do not use `/** */` or `/* */`.
- Do not use decorative banners: no `// ====` file header and no `// ----` divider box.
- Mark a section inside a file or class with one plain line, for example `// Lifecycle`.
- Strings that appear on screen and sample note content stay in Vietnamese, even inside comments.

## Refactoring

- A refactor must not change behavior. Check that the output stays the same before and after.
- After every change, `npm run build` must pass and the source must contain no ternary.
