import { setIcon } from "obsidian";
import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { speak } from "../../../Pronunciation/Service/SpeechService";
import { FinishHandler, StudySession } from "../../Model/StudySession";
import { MODE_PICKER_SELECTOR } from "../../../../Common/Constants/AppConstants";
import { createTypingInput, focusInputOnMouseDown, keepInputFocused } from "../../../../Common/Utils/DomUtils";

// Smallest font size (px) the letter cells may shrink to when a long word does not fit
const MIN_SLOT_FONT_PX = 12;

type CheckState = "typing" | "correct" | "wrong";

export interface CheckTestOptions {
    // Render image + meaning (word masked) of the card; null = Dictation mode (listen button only)
    renderClue: ((card: VocabCard, el: HTMLElement) => void) | null;
    onFinish: FinishHandler;
}

// Check mode: image + meaning (English word masked) on the left, retype the word on the right.
// Dictation mode shares this logic, only replacing the clue with a listen button (plays on click).
// - Typed enough letters: the word is read aloud and the result is shown (with a replay button);
//   Enter moves on to the next word.
// - Hint (Tab or button): fills the next letter at the cursor.
// - Long words shrink the letter cells so they fit on one line.
// - Words using a hint still count as not learned.
export class CheckTest implements StudySession {
    private queue: VocabCard[] = [];
    private index = 0;
    private typed = "";
    // Which positions in `typed` were filled by hints
    private hinted: boolean[] = [];
    private usedHint = false;
    private state: CheckState = "typing";
    private wrong: VocabCard[] = [];
    private finished = false;
    private resizeObserver: ResizeObserver | null = null;
    // Character just handled by keydown; an input event repeating it is ignored (avoids typing 1 as 2)
    private keydownChar: string | null = null;

    private wrapEl!: HTMLElement;
    private sideEl: HTMLElement | null = null;
    private slotsEl!: HTMLElement;
    private answerEl!: HTMLElement;
    private hintButton!: HTMLButtonElement;
    private nextButton!: HTMLButtonElement;
    private inputEl!: HTMLInputElement;

    constructor(
        private readonly root: HTMLElement,
        private readonly cards: VocabCard[],
        private readonly options: CheckTestOptions,
    ) {}

    // Lifecycle

    start(): void {
        this.queue = this.cards;
        this.index = 0;
        this.wrong = [];
        this.finished = false;
        this.render();
        this.showCard();
    }

    destroy(): void {
        this.resizeObserver?.disconnect();
        this.resizeObserver = null;
    }

    focus(): void {
        if (!this.finished) {
            this.inputEl?.focus();
        }
    }

    private get card(): VocabCard {
        return this.queue[this.index];
    }

    private get isDictation(): boolean {
        return !this.options.renderClue;
    }

    // UI

    private render(): void {
        this.root.empty();
        this.wrapEl = this.root.createDiv("vf-check");

        let main: HTMLElement;
        if (this.options.renderClue) {
            const layout = this.wrapEl.createDiv("vf-check-layout");
            this.sideEl = layout.createDiv("vf-type-side");
            main = layout.createDiv("vf-check-main");
        } else {
            this.sideEl = null;
            main = this.wrapEl.createDiv("vf-check-main vf-dictation");
            const listenButton = main.createEl("button", {
                cls: "vf-listen",
                attr: {
                    "aria-label": "Nghe",
                },
            });
            setIcon(listenButton, "headphones");
            listenButton.onclick = () => speak(this.card.word);
        }

        this.slotsEl = main.createDiv("vf-slots");
        this.resizeObserver?.disconnect();
        this.resizeObserver = new ResizeObserver(() => this.fitSlots());
        this.resizeObserver.observe(main);
        this.answerEl = main.createDiv("vf-check-answer");

        const actions = main.createDiv("vf-check-actions");
        this.hintButton = actions.createEl("button", {
            text: "Gợi ý",
        });
        this.nextButton = actions.createEl("button", {
            text: "Từ tiếp",
            cls: "mod-cta",
        });
        this.hintButton.onclick = () => this.hint();
        this.nextButton.onclick = () => this.next();

        this.inputEl = createTypingInput(this.wrapEl);
        this.inputEl.addEventListener("keydown", (evt) => this.onKey(evt));
        this.inputEl.addEventListener("input", (evt) => this.onInput(evt as InputEvent));
        // Always keep focus in the typing input: clicking elsewhere refocuses it (except the mode picker)
        keepInputFocused(
            this.inputEl,
            () => this.inputEl,
            () => this.finished,
            MODE_PICKER_SELECTOR,
        );
        focusInputOnMouseDown(this.wrapEl, () => this.inputEl, true);
        requestAnimationFrame(() => this.inputEl.focus());
    }

    private showCard(): void {
        this.typed = "";
        this.hinted = [];
        this.usedHint = false;
        this.state = "typing";

        if (this.sideEl && this.options.renderClue) {
            this.sideEl.empty();
            this.options.renderClue(this.card, this.sideEl.createDiv("vf-type-card"));
        }
        this.answerEl.empty();
        this.wrapEl.removeClass("is-correct", "is-wrong");
        this.renderSlots();
        this.fitSlots();
        this.updateButtons();
    }

    // Shrink the font size of the cells when the widest word group overflows the available width
    private fitSlots(): void {
        this.slotsEl.style.fontSize = "";
        const available = this.slotsEl.clientWidth;
        if (available <= 0) {
            return;
        }

        let widest = 0;
        this.slotsEl.findAll(".vf-slot-word").forEach((wordEl) => {
            widest = Math.max(widest, wordEl.scrollWidth);
        });
        if (widest <= available) {
            return;
        }

        const baseSize = parseFloat(getComputedStyle(this.slotsEl).fontSize);
        const fitted = Math.max(MIN_SLOT_FONT_PX, Math.floor((baseSize * available) / widest));
        this.slotsEl.style.fontSize = `${fitted}px`;
    }

    // One cell per letter of the answer; spaces are left blank, showing the length and word count of the phrase
    private renderSlots(): void {
        const word = this.card.word;
        const cursor = this.cursor();
        this.slotsEl.empty();

        let wordEl = this.slotsEl.createSpan("vf-slot-word");
        for (let i = 0; i < word.length; i++) {
            if (word[i] === " ") {
                // Split the phrase into word groups so lines break at spaces
                wordEl = this.slotsEl.createSpan("vf-slot-word");
                continue;
            }

            const slot = wordEl.createSpan("vf-slot");
            const ch = this.typed[i];
            if (ch !== undefined) {
                slot.setText(ch);
            }
            slot.toggleClass("is-hinted", !!this.hinted[i]);
            slot.toggleClass("is-current", this.state === "typing" && i === cursor);

            if (this.state === "wrong" && ch !== undefined) {
                if (isSameLetter(ch, word[i])) {
                    slot.addClass("is-right");
                } else {
                    slot.addClass("is-off");
                }
            }
        }
    }

    // Position of the cell waiting for input (skipping spaces)
    private cursor(): number {
        let i = this.typed.length;
        while (this.card.word[i] === " ") {
            i++;
        }
        return i;
    }

    private updateButtons(): void {
        this.hintButton.toggle(this.state === "typing");
        this.nextButton.toggle(this.state !== "typing");
    }

    // Key handling

    private onKey(evt: KeyboardEvent): void {
        this.keydownChar = null;
        if (this.finished) {
            return;
        }
        // The key is being processed by the IME (Telex/VNI…): let the input event read the text after composing
        if (evt.isComposing || evt.keyCode === 229) {
            return;
        }

        if (evt.key === "Enter") {
            evt.preventDefault();
            if (this.state !== "typing") {
                this.next();
            } else if (this.state === "typing" && this.typed) {
                this.submit();
            }
            return;
        }
        if (evt.key === "Tab") {
            evt.preventDefault();
            this.hint();
            return;
        }
        if (evt.key === "Backspace") {
            evt.preventDefault();
            this.backspace(evt.altKey || evt.ctrlKey || evt.metaKey);
            return;
        }
        if (evt.metaKey || evt.ctrlKey || evt.key.length !== 1) {
            return;
        }

        evt.preventDefault();
        this.keydownChar = evt.key;
        this.typeChar(evt.key);
    }

    // Virtual keyboards (mobile) often send keydown without `key`, so read the text from the input
    private onInput(evt: InputEvent): void {
        if (evt.isComposing) {
            return;
        }
        const text = this.inputEl.value;
        this.inputEl.value = "";
        const isDuplicate = text === this.keydownChar;
        this.keydownChar = null;
        if (isDuplicate) {
            return;
        }
        for (const ch of text) {
            this.typeChar(ch);
        }
    }

    private typeChar(ch: string, fromHint = false): void {
        if (this.state !== "typing") {
            return;
        }

        const word = this.card.word;
        if (ch === " ") {
            // A space is valid only at a space position in the phrase; ignored elsewhere
            if (word[this.typed.length] === " ") {
                this.typed += " ";
            }
            this.renderSlots();
            return;
        }

        // Typing a letter at a space position inserts the space automatically
        while (word[this.typed.length] === " ") {
            this.typed += " ";
        }
        if (this.typed.length >= word.length) {
            return;
        }

        this.hinted[this.typed.length] = fromHint;
        this.typed += ch;
        if (this.typed.length >= word.length) {
            this.submit();
            return;
        }
        this.renderSlots();
    }

    private backspace(wholeWord: boolean): void {
        if (this.state !== "typing" || !this.typed) {
            return;
        }

        if (wholeWord) {
            this.typed = "";
            this.hinted = [];
        } else {
            this.typed = this.typed.slice(0, -1);
            // Also delete the auto-inserted space so the next delete removes a letter
            this.typed = this.typed.replace(/ +$/, "");
            this.hinted.length = this.typed.length;
        }
        this.renderSlots();
    }

    // Hint: fill the correct letter at the cursor
    private hint(): void {
        if (this.state !== "typing") {
            return;
        }
        const ch = this.card.word[this.cursor()];
        if (ch === undefined) {
            return;
        }
        this.usedHint = true;
        this.typeChar(ch, true);
    }

    // Grading

    private submit(): void {
        const word = this.card.word;
        const correct = this.typed.length === word.length && [...word].every((c, i) => isSameLetter(this.typed[i], c));

        if (correct) {
            this.markCorrect();
        } else {
            this.markWrong(word);
        }
    }

    private markCorrect(): void {
        this.state = "correct";
        if (this.usedHint) {
            this.wrong.push(this.card);
        }
        this.wrapEl.addClass("is-correct");
        this.renderSlots();
        this.renderResult(false);
        this.updateButtons();
        speak(this.card.word);
    }

    private markWrong(word: string): void {
        this.state = "wrong";
        this.wrong.push(this.card);
        this.wrapEl.addClass("is-wrong");
        this.renderSlots();
        this.renderResult(true);
        this.updateButtons();
        speak(word);
    }

    // Result below the cells: the replay button, plus the answer when the word was typed wrong
    private renderResult(showAnswer: boolean): void {
        const card = this.card;
        this.answerEl.empty();
        if (showAnswer) {
            this.answerEl.createDiv({
                cls: "vf-check-answer-label",
                text: "Đáp án",
            });
        }

        const row = this.answerEl.createDiv("vf-check-answer-row");
        if (showAnswer) {
            row.createDiv({
                cls: "vf-check-answer-word",
                text: card.word,
            });
        }
        const speakButton = row.createEl("button", {
            cls: "vf-check-speak clickable-icon",
            attr: {
                "aria-label": "Nghe lại",
            },
        });
        setIcon(speakButton, "volume-2");
        speakButton.onclick = () => speak(card.word);

        // Dictation has no card on the left, so the meaning is shown here
        if (this.isDictation && card.short) {
            this.answerEl.createDiv({
                cls: "vf-check-answer-meaning",
                text: card.short,
            });
        }
    }

    private next(): void {
        if (this.state === "typing") {
            return;
        }

        this.index++;
        if (this.index < this.queue.length) {
            this.showCard();
            return;
        }
        this.finished = true;
        this.options.onFinish(this.queue.length, this.wrong);
    }
}

function isSameLetter(a: string | undefined, b: string): boolean {
    return a !== undefined && a.toLowerCase() === b.toLowerCase();
}
