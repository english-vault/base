import { Editor, Notice, Plugin } from "obsidian";
import { addRubyMeaning } from "../Service/RubyService";
import { insertExample, insertVocabCard } from "../Service/VocabTemplateService";
import { convertMultiColumn } from "../../Vocab/Service/MultiColumnConverterService";

export function registerEditorCommands(plugin: Plugin): void {
    plugin.addCommand({
        id: "insert-vocab-card",
        name: "Chèn thẻ từ vựng (vocab card)",
        icon: "brain",
        editorCallback: (editor) => insertVocabCard(editor),
    });

    plugin.addCommand({
        id: "add-ruby-meaning",
        name: "Thêm nghĩa lên trên từ (ruby)",
        icon: "languages",
        hotkeys: [
            {
                modifiers: ["Mod", "Shift"],
                key: "R",
            },
        ],
        editorCallback: (editor) => addRubyMeaning(plugin.app, editor),
    });

    plugin.addCommand({
        id: "insert-example",
        name: "Chèn câu ví dụ (example)",
        icon: "quote",
        editorCallback: (editor) => insertExample(editor),
    });

    plugin.addCommand({
        id: "convert-multi-column",
        name: "Chuyển thẻ Multi-Column trong note sang thẻ từ vựng",
        icon: "replace",
        editorCallback: (editor) => convertMultiColumnInEditor(editor),
    });
}

function convertMultiColumnInEditor(editor: Editor): void {
    const { text, converted, skipped } = convertMultiColumn(editor.getValue());
    if (!converted) {
        new Notice("Note này không có thẻ Multi-Column nào để chuyển.");
        return;
    }
    editor.setValue(text);
    new Notice(buildConvertSummary(converted, skipped));
}

function buildConvertSummary(converted: number, skipped: number): string {
    let rest = "";
    if (skipped) {
        rest = `, giữ nguyên ${skipped} khối không có tiêu đề ## từ`;
    }
    return `Đã chuyển ${converted} thẻ sang định dạng [!vocab]${rest}.`;
}
