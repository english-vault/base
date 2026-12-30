import { App, Editor, Notice } from "obsidian";
import { MeaningPromptModal } from "../View/MeaningPromptModal";

export interface RubyResult {
    text: string;
    // Cursor position after inserting, counted from the start of the selection
    cursorOffset: number;
}

// `word` → `<ruby>word<rt>meaning</rt></ruby> `.
// Replaces the old Templater template "Add Ruby Meaning" (same hotkey Mod+Shift+R).
export function addRubyMeaning(app: App, editor: Editor): void {
    const selection = editor.getSelection();
    const word = selection.trim();
    if (!word) {
        new Notice("Hãy bôi đen từ hoặc bạn chưa chuyển sang chế độ ghi!");
        return;
    }

    // Save the selection because opening the input dialog may make the editor lose it
    const from = editor.getCursor("from");
    const to = editor.getCursor("to");

    new MeaningPromptModal(app, word, (meaning) => {
        const { text, cursorOffset } = buildRuby(selection, meaning, editor.getLine(to.line).slice(to.ch));
        const start = editor.posToOffset(from);
        editor.replaceRange(text, from, to);
        // Put the cursor fully outside the <ruby> tag so Live Preview renders the text right away
        editor.setCursor(editor.offsetToPos(start + cursorOffset));
        editor.focus();
    }).open();
}

// `selection` is the selected text (may include whitespace at both ends), `after` is the rest of the line.
// Whitespace at both ends stays outside the tag; a space is added only when the following text is attached to the word
// (avoids two consecutive spaces). The cursor ends up at least 1 character after the tag.
export function buildRuby(selection: string, meaning: string, after: string): RubyResult {
    const lead = selection.match(/^\s*/)![0];
    let trail = selection.match(/\s*$/)![0];
    const ruby = `<ruby>${selection.trim()}<rt>${meaning}</rt></ruby>`;

    if (!trail && (after === "" || /^[\p{L}\p{N}]/u.test(after))) {
        trail = " ";
    }

    const end = lead.length + ruby.length;
    // No whitespace after (e.g. a comma): skip over the next character
    let skip = 0;
    if (trail) {
        skip = trail.length;
    } else if (after) {
        skip = 1;
    }

    return {
        text: lead + ruby + trail,
        cursorOffset: end + skip,
    };
}
