import { App, MarkdownView, Notice } from "obsidian";
import { ClipPayload, ClipResult } from "../Model/ClipPayload";
import { buildClipLine } from "./ClipPayloadService";
import { appendLine } from "../../../Common/Utils/EditorUtils";

export class ClipService {
    constructor(private readonly app: App) {}

    // Append the line `- **word**: meaning` to the end of the open note
    async clip(payload: ClipPayload): Promise<ClipResult> {
        const view = this.app.workspace.getActiveViewOfType(MarkdownView);
        if (!view?.file) {
            return {
                status: "no-note",
            };
        }

        const { editor, file } = view;
        // If the note is in reading mode, do not edit behind the reader's back; the extension reports back so they switch to editing mode
        if (view.getMode() === "preview") {
            return {
                status: "reading-view",
                file: file.basename,
            };
        }

        appendLine(editor, buildClipLine(payload));
        new Notice(`Đã thêm “${payload.text}” vào ${file.basename}`);
        return {
            status: "inserted",
            file: file.basename,
        };
    }
}
