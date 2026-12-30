import { Editor } from "obsidian";

// Append to the end of the note, always on a new line; cursor and scroll position stay put. If the note ends
// with a callout/blockquote (`>`), leave a blank line, otherwise the new line gets merged into that block.
export function appendLine(editor: Editor, text: string): void {
    const lastLineNumber = editor.lastLine();
    const lastLine = editor.getLine(lastLineNumber);

    let prefix: string;
    if (!lastLine.trim()) {
        prefix = "";
    } else if (lastLine.trimStart().startsWith(">")) {
        prefix = "\n\n";
    } else {
        prefix = "\n";
    }

    editor.replaceRange(prefix + text, {
        line: lastLineNumber,
        ch: lastLine.length,
    });
}
