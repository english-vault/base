import { Editor, EditorPosition } from "obsidian";

const QUOTE_PREFIX_RE = /^>\s?/;
const TRANSLATION_PLACEHOLDER = "Dịch nghĩa.";
const SENTENCE_PLACEHOLDER = "Câu ví dụ tiếng Anh.";

// Insert the card skeleton:
//   > [!vocab] word
//   > ![[]]
//   >
//   > (n) //
//   > ====
// Select a word before running the command to make it the card heading.
export function insertVocabCard(editor: Editor): void {
    const word = editor.getSelection().trim();
    const from = editor.getCursor("from");

    // Callouts must start at the beginning of a line: if the current line has text, add a newline first
    const before = editor.getLine(from.line).slice(0, from.ch);
    let prefix = "";
    if (before.trim()) {
        prefix = "\n\n";
    }

    const lines = [`> [!vocab] ${word}`, "> ![[]]", ">", "> (n) //", "> ===="];
    editor.replaceSelection(prefix + lines.join("\n") + "\n");

    let firstLine = from.line;
    if (prefix) {
        firstLine += 2;
    }

    // Without a word, put the cursor where the word goes; otherwise put it inside ==…== to type the meaning
    let cursor: EditorPosition;
    if (word) {
        cursor = {
            line: firstLine + 4,
            ch: "> ==".length,
        };
    } else {
        cursor = {
            line: firstLine,
            ch: lines[0].length,
        };
    }
    editor.setCursor(cursor);
}

// Insert an example sentence in the note style: an `[!example]` callout nested in the card,
// the title is the English sentence, the line below is the translation (Advanced typing reads this marker)
export function insertExample(editor: Editor): void {
    const sentence = editor.getSelection().trim() || SENTENCE_PLACEHOLDER;
    const from = editor.getCursor("from");
    const lineText = editor.getLine(from.line);

    // Inside a card (line starts with >), keep the > prefix on the inserted lines
    let quote = "";
    if (QUOTE_PREFIX_RE.test(lineText)) {
        quote = "> ";
    }

    const before = lineText.slice(0, from.ch).replace(QUOTE_PREFIX_RE, "");
    let prefix = "";
    if (before.trim()) {
        prefix = `\n${quote}\n${quote}`;
    }

    editor.replaceSelection(`${prefix}> [!example] ${sentence}\n${quote}> ${TRANSLATION_PLACEHOLDER}`);

    // Select the text "Dịch nghĩa." so it can be typed over directly
    let line = from.line + 1;
    if (prefix) {
        line = from.line + 3;
    }
    const ch = quote.length + "> ".length;
    editor.setSelection(
        {
            line,
            ch,
        },
        {
            line,
            ch: ch + TRANSLATION_PLACEHOLDER.length,
        },
    );
}
