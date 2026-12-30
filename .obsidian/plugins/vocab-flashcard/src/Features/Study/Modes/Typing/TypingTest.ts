import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { StudySession } from "../../Model/StudySession";
import { Passage, Token, TypingTestOptions } from "./TypingModel";
import { buildPassages } from "./TypingPassageService";
import { SmoothCaret } from "./SmoothCaret";
import { MODE_PICKER_SELECTOR } from "../../../../Common/Constants/AppConstants";
import { createTypingInput, focusInputOnMouseDown, keepInputFocused } from "../../../../Common/Utils/DomUtils";

// After pausing longer than this, the caret blinks again
const IDLE_MS = 600;

type CharState = "" | "correct" | "wrong";

// Typing: all vocab mixed into one passage, correct letters light up, wrong ones turn red, Space moves to the next word.
// Advanced typing: type each example sentence of each word in turn, moving on after each sentence.
export class TypingTest implements StudySession {
    private passages: Passage[] = [];
    private passageIndex = 0;
    private tokens: Token[] = [];
    private typed: string[] = [];
    // Word skipped by typing on without Space — counted as wrong even if the letters were right
    private skipped: boolean[] = [];
    private index = 0;
    private finished = false;
    private idleTimer: number | null = null;
    private readonly caret = new SmoothCaret();
    private sideCard: VocabCard | null = null;
    private resizeObserver: ResizeObserver | null = null;
    // Character just handled by keydown; an input event repeating it is ignored (avoids typing 1 as 2)
    private keydownChar: string | null = null;
    // Sentence finished, waiting for the button / Space / Enter to move to the next one
    private awaitingNext = false;

    private wrapEl!: HTMLElement;
    private wordsEl!: HTMLElement;
    private inputEl!: HTMLInputElement;
    private sideEl!: HTMLElement;
    // Meaning of the current word (or translation of the example), shown right above the passage
    private meaningEl!: HTMLElement;
    // Current sentence index (Advanced typing only)
    private progressEl: HTMLElement | null = null;
    // "Câu tiếp" button shown after finishing a sentence (Advanced typing only)
    private nextEl: HTMLElement | null = null;
    private wordEls: HTMLElement[] = [];

    constructor(
        private readonly root: HTMLElement,
        private readonly cards: VocabCard[],
        private readonly options: TypingTestOptions,
    ) {}

    // Lifecycle

    start(): void {
        this.options.onStart();
        this.passages = buildPassages(this.cards, this.options.variant);
        this.passageIndex = 0;
        this.awaitingNext = false;
        this.finished = false;
        this.sideCard = null;
        this.render();
    }

    destroy(): void {
        if (this.idleTimer !== null) {
            window.clearTimeout(this.idleTimer);
        }
        this.caret.stop();
        this.resizeObserver?.disconnect();
    }

    focus(): void {
        if (!this.finished) {
            this.inputEl?.focus();
        }
    }

    // Esc starts a new round (also from the finished screen)
    handleEscape(): boolean {
        this.start();
        return true;
    }

    private get isExamples(): boolean {
        return this.options.variant === "examples";
    }

    private get isLastToken(): boolean {
        return this.index === this.tokens.length - 1;
    }

    // UI

    private render(): void {
        this.root.empty();
        this.wrapEl = this.root.createDiv("vf-type vf-enter");

        // 40/60 layout: card of the current word on the left, passage on the right
        const layout = this.wrapEl.createDiv("vf-type-layout");
        this.sideEl = layout.createDiv("vf-type-side");
        // Advanced typing: example sentences are short so they are centered, no line scrolling
        this.wrapEl.toggleClass("is-sentence", this.isExamples);

        const main = layout.createDiv("vf-type-main");
        this.progressEl = null;
        if (this.isExamples) {
            this.progressEl = main.createDiv("vf-type-progress");
        }
        this.meaningEl = main.createDiv("vf-type-meaning");
        // Translations are longer than short meanings, so smaller text
        this.meaningEl.toggleClass("is-sentence", this.isExamples);

        const viewport = main.createDiv("vf-type-viewport");
        this.wordsEl = viewport.createDiv("vf-type-words");
        // Always reserve space for the button so the sentence is not pushed up when it appears
        this.nextEl = null;
        if (this.isExamples) {
            this.nextEl = main.createDiv("vf-type-next");
        }

        this.renderInput();

        // The modal widens with an animation and text rewraps, so the caret position must be recomputed
        this.resizeObserver?.disconnect();
        this.resizeObserver = new ResizeObserver(() => this.updateCaret(true));
        this.resizeObserver.observe(viewport);

        this.renderPassage();
    }

    private renderInput(): void {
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
        // Do not let clicks steal focus (links in the meaning still work)
        focusInputOnMouseDown(this.wrapEl, () => this.inputEl, true);
    }

    // Render the current passage; the left panel only changes on a different card (2 examples of the same word keep the card)
    private renderPassage(): void {
        const passage = this.passages[this.passageIndex];
        this.tokens = passage.tokens;
        this.typed = this.tokens.map(() => "");
        this.skipped = this.tokens.map(() => false);
        this.index = 0;
        this.awaitingNext = false;
        this.wrapEl.removeClass("is-done");
        this.nextEl?.empty();

        this.wordsEl.empty();
        this.wordEls = this.tokens.map((token) => {
            const el = this.wordsEl.createSpan("vf-tword");
            for (const ch of token.text) {
                el.createSpan({
                    cls: "vf-tchar",
                    text: ch,
                });
            }
            return el;
        });
        this.caret.setElement(this.wordsEl.createDiv("vf-caret"));

        if (this.isExamples) {
            this.renderCaption(passage);
        }

        this.updateSide();
        // Wait for layout before measuring the caret position
        requestAnimationFrame(() => {
            this.inputEl.focus();
            this.updateCaret(true);
        });
    }

    // Advanced typing: sentence number + translation, read the new sentence if Tự đọc is on
    private renderCaption(passage: Passage): void {
        this.progressEl?.setText(`${this.passageIndex + 1} / ${this.passages.length}`);
        // Create a new element per sentence so the appear animation replays
        this.meaningEl.empty();
        if (passage.caption) {
            this.meaningEl.createSpan({
                cls: "vf-type-meaning-text",
                text: passage.caption,
            });
        }
        if (passage.speech) {
            this.options.onSpeak(passage.speech, passage.caption?.replace(/_+/g, "").trim());
        }
    }

    private renderWord(i: number): void {
        const el = this.wordEls[i];
        const text = this.tokens[i].text;
        const typed = this.typed[i];
        const length = text.length;

        // Keep the old spans instead of redrawing, so the color transition stays smooth
        while (el.children.length > length) {
            el.lastElementChild!.remove();
        }
        while (el.children.length < length) {
            el.createSpan("vf-tchar");
        }
        for (let c = 0; c < length; c++) {
            const span = el.children[c] as HTMLElement;
            span.setText(text[c]);
            const state = charState(text, typed, c);
            for (const cls of ["correct", "wrong"]) {
                span.toggleClass(cls, cls === state);
            }
        }
        el.toggleClass("error", i < this.index && !this.isCorrect(i));
    }

    // snap = jump straight there (on first render / resize), otherwise slide smoothly
    private updateCaret(snap = false): void {
        const wordEl = this.wordEls[this.index];
        if (!wordEl) {
            return;
        }

        const left = caretLeft(wordEl, this.typed[this.index].length);
        const top = wordEl.offsetTop + (wordEl.offsetHeight - this.caret.element.offsetHeight) / 2;
        this.caret.moveTo(left, top, snap);

        // Always keep the current line as the 2nd line of the 3-line frame (examples are shown in full, no scrolling)
        if (this.isExamples) {
            return;
        }
        const line = Math.round(wordEl.offsetTop / wordEl.offsetHeight);
        this.wordsEl.style.transform = `translateY(-${Math.max(0, line - 1) * wordEl.offsetHeight}px)`;
    }

    private updateSide(): void {
        const card = this.tokens[this.index]?.card ?? null;
        // Multi-word phrases share one card, which only changes on a different card
        if (card === this.sideCard) {
            return;
        }
        this.sideCard = card;

        this.sideEl.empty();
        // Advanced typing shows translations per sentence (renderPassage), not meanings per word
        if (!this.isExamples) {
            this.meaningEl.empty();
        }
        if (!card) {
            return;
        }
        if (!this.isExamples) {
            this.options.onSpeak(card.word);
            // Create a new element each time so the appear animation replays on a different word
            if (card.short) {
                this.meaningEl.createSpan({
                    cls: "vf-type-meaning-text",
                    text: card.short,
                });
            }
        }

        // Create a new element each time so the slide-in animation replays automatically
        const cardEl = this.sideEl.createDiv("vf-type-card");
        // Word and part of speech on the same row
        const headEl = cardEl.createDiv("vf-type-card-head");
        headEl.createDiv({
            cls: "vf-type-card-word",
            text: card.word,
        });
        this.options.renderCard(card, headEl, cardEl.createDiv("vf-type-card-content"));
    }

    // While typing the caret stays still, blinking again after a pause
    private markTyping(): void {
        this.wrapEl.addClass("is-typing");
        if (this.idleTimer !== null) {
            window.clearTimeout(this.idleTimer);
        }
        this.idleTimer = window.setTimeout(() => this.wrapEl.removeClass("is-typing"), IDLE_MS);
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

        if (evt.key === "Tab") {
            evt.preventDefault();
            this.pronounce();
            return;
        }
        if (this.awaitingNext && evt.key === "Enter") {
            evt.preventDefault();
            this.goNext();
            return;
        }
        if (evt.key === "Backspace") {
            evt.preventDefault();
            this.markTyping();
            this.backspace(evt.altKey || evt.ctrlKey || evt.metaKey);
            return;
        }
        if (evt.metaKey || evt.ctrlKey || evt.key.length !== 1) {
            return;
        }

        evt.preventDefault();
        this.keydownChar = evt.key;
        this.handleChar(evt.key);
    }

    // Virtual keyboards (mobile) often send keydown without `key`, so read the text from the input
    private onInput(evt: InputEvent): void {
        // While the Vietnamese IME is composing, wait until it finishes before reading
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
            if (this.finished) {
                break;
            }
            this.handleChar(ch);
        }
    }

    private handleChar(ch: string): void {
        // Sentence finished: only Space moves to the next one, other keys are ignored
        if (this.awaitingNext) {
            if (ch === " ") {
                this.goNext();
            }
            return;
        }

        this.markTyping();
        if (ch === " ") {
            this.nextWord();
        } else {
            this.typeChar(ch);
        }
    }

    private isCorrect(i: number): boolean {
        return this.typed[i] === this.tokens[i].text && !this.skipped[i];
    }

    private typeChar(ch: string): void {
        const text = this.tokens[this.index].text;
        const typed = this.typed[this.index];

        // Typed the whole word without pressing Space: mark it wrong and carry the typed letter to the next word
        if (typed.length >= text.length) {
            this.skipped[this.index] = true;
            if (this.isLastToken) {
                this.endPassage();
                return;
            }
            this.advance();
            this.typeChar(ch);
            return;
        }

        this.typed[this.index] = typed + ch;
        this.renderWord(this.index);

        // A correct last word finishes right away, no Space needed
        if (this.isLastToken && this.typed[this.index] === text) {
            this.endPassage();
            return;
        }
        this.updateCaret();
    }

    private nextWord(): void {
        if (!this.typed[this.index]) {
            return;
        }
        if (this.isLastToken) {
            this.endPassage();
            return;
        }
        this.advance();
    }

    private advance(): void {
        this.index++;
        this.renderWord(this.index - 1);
        this.updateCaret();
        this.updateSide();
    }

    // Tab reads the current word aloud, even with Tự đọc off
    private pronounce(): void {
        if (this.sideCard) {
            this.options.onPronounce(this.sideCard.word);
        }
    }

    // You can go back to the previous word even when it was typed correctly
    private backspace(wholeWord: boolean): void {
        if (this.awaitingNext) {
            this.reopenPassage();
        }
        if (!this.typed[this.index]) {
            const prev = this.index - 1;
            if (prev < 0) {
                return;
            }
            this.index = prev;
            // Going back to a skipped word allows typing Space again as usual
            this.skipped[prev] = false;
            if (wholeWord) {
                this.typed[prev] = "";
            }
        } else if (wholeWord) {
            this.typed[this.index] = "";
        } else {
            this.typed[this.index] = this.typed[this.index].slice(0, -1);
        }

        this.renderWord(this.index);
        this.updateCaret();
        this.updateSide();
    }

    // End of passage / round

    // End of a passage: next sentence if any, otherwise finish the round
    private endPassage(): void {
        if (!this.isExamples) {
            this.finish();
            return;
        }

        // Advanced typing: stop at the finished sentence and show the button so the learner moves on
        this.awaitingNext = true;
        this.index = this.tokens.length;
        this.renderWord(this.tokens.length - 1);
        this.wrapEl.addClass("is-done");
        this.options.onPassageDone();
        if (!this.nextEl) {
            return;
        }

        this.nextEl.empty();
        let label = "Câu tiếp";
        if (this.passageIndex === this.passages.length - 1) {
            label = "Hoàn thành";
        }
        const button = this.nextEl.createEl("button", {
            cls: "mod-cta vf-type-next-button",
            text: label,
        });
        button.onclick = () => this.goNext();
    }

    // Backspace on a finished sentence: undo the finished state and return to its last word
    private reopenPassage(): void {
        this.awaitingNext = false;
        this.index = this.tokens.length - 1;
        this.skipped[this.index] = false;
        this.wrapEl.removeClass("is-done");
        this.nextEl?.empty();
    }

    private goNext(): void {
        if (!this.awaitingNext) {
            return;
        }
        if (this.passageIndex === this.passages.length - 1) {
            this.finish();
            return;
        }
        this.passageIndex++;
        this.renderPassage();
    }

    // When finished, only show the retry button, no extra stats
    private finish(): void {
        this.finished = true;
        this.options.onFinish();
        this.caret.stop();
        this.resizeObserver?.disconnect();

        this.root.empty();
        const done = this.root.createDiv("vf-type-finished vf-enter");
        const againButton = done.createEl("button", {
            text: "Gõ lại",
            cls: "mod-cta",
        });
        againButton.onclick = () => this.start();
        againButton.focus();
    }
}

// Helpers

// Color state of character `c`: untyped / correct / wrong
function charState(text: string, typed: string, c: number): CharState {
    if (c >= typed.length) {
        return "";
    }
    if (typed[c] === text[c]) {
        return "correct";
    }
    return "wrong";
}

// Horizontal caret position: before character `pos`, after the last one once complete
function caretLeft(wordEl: HTMLElement, pos: number): number {
    const chars = wordEl.children as HTMLCollectionOf<HTMLElement>;
    if (pos < chars.length) {
        return chars[pos].offsetLeft;
    }
    if (chars.length) {
        const last = chars[chars.length - 1];
        return last.offsetLeft + last.offsetWidth;
    }
    return wordEl.offsetLeft;
}
