import { VocabCard } from "../../Vocab/Model/VocabCard";

export interface ResultViewOptions {
    total: number;
    wrong: VocabCard[];
    retryWrongLabel: string;
    onRetryAll: () => void;
    onRetryWrong: () => void;
    // Render a wrong word as a 2-column card like in the note
    renderNoteCard: (card: VocabCard, parent: HTMLElement) => void;
}

export interface FlashcardDoneOptions {
    total: number;
    onRestart: () => void;
    onQuiz: () => void;
}

// Score + retry buttons + list of wrong words
export function renderResults(parent: HTMLElement, options: ResultViewOptions): void {
    const { total, wrong } = options;
    const score = total - wrong.length;
    const done = parent.createDiv("vf-done vf-enter");
    done.createDiv({
        cls: "vf-done-title",
        text: `${score} / ${total}`,
    });

    // Buttons go right below the score so there is no need to scroll past the wrong word list
    const actions = done.createDiv("vf-done-actions");
    let retryAllCls = "mod-cta";
    if (wrong.length) {
        retryAllCls = "";
    }
    actions.createEl("button", {
        text: "Làm lại tất cả",
        cls: retryAllCls,
    }).onclick = () => options.onRetryAll();

    if (!wrong.length) {
        return;
    }
    actions.createEl("button", {
        text: options.retryWrongLabel,
        cls: "mod-cta",
    }).onclick = () => options.onRetryWrong();

    // Wrong words are shown as 2-column cards like in the note: image | word + meaning
    const list = done.createDiv("vf-wrong-list");
    for (const card of wrong) {
        options.renderNoteCard(card, list);
    }
}

// Went through all flashcards
export function renderFlashcardDone(parent: HTMLElement, options: FlashcardDoneOptions): void {
    const done = parent.createDiv("vf-done vf-enter");
    done.createDiv({
        cls: "vf-done-title",
        text: "Hoàn thành!",
    });
    done.createDiv({
        cls: "vf-done-text",
        text: `Bạn đã xem hết ${options.total} thẻ.`,
    });

    const actions = done.createDiv("vf-done-actions");
    actions.createEl("button", {
        text: "Học lại",
    }).onclick = () => options.onRestart();
    actions.createEl("button", {
        text: "Làm trắc nghiệm",
        cls: "mod-cta",
    }).onclick = () => options.onQuiz();
}

// Message when there are not enough cards for this mode
export function renderMessage(parent: HTMLElement, text: string): void {
    parent.empty();
    parent.createDiv({
        cls: "vf-done",
        text,
    });
}
