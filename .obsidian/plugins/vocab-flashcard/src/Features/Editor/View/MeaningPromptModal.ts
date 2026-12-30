import { App, Modal } from "obsidian";

export class MeaningPromptModal extends Modal {
    constructor(
        app: App,
        private readonly word: string,
        private readonly onSubmit: (meaning: string) => void,
    ) {
        super(app);
    }

    onOpen(): void {
        this.modalEl.addClass("vf-ruby-prompt");
        this.titleEl.setText(`Nghĩa của "${this.word}":`);

        const input = this.contentEl.createEl("input", {
            type: "text",
            cls: "vf-ruby-input",
        });
        input.placeholder = "Nhập nghĩa rồi bấm Enter";
        input.addEventListener("keydown", (evt) => this.handleKeyDown(evt, input));
        window.setTimeout(() => input.focus());
    }

    onClose(): void {
        this.contentEl.empty();
    }

    private handleKeyDown(evt: KeyboardEvent, input: HTMLInputElement): void {
        // While the Vietnamese IME is composing, Enter confirms the text and does not submit
        if (evt.key !== "Enter" || evt.isComposing) {
            return;
        }
        evt.preventDefault();

        const meaning = input.value.trim();
        this.close();
        // Leave empty to keep the word unchanged, like the old template
        if (meaning) {
            this.onSubmit(meaning);
        }
    }
}
