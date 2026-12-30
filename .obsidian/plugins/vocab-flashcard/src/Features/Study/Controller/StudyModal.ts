import { App, Component, Modal } from "obsidian";
import { VocabCard } from "../../Vocab/Model/VocabCard";
import { speak, speakLoop, stopSpeaking } from "../../Pronunciation/Service/SpeechService";
import { StudyTrackerService } from "../../Tracking/Service/StudyTrackerService";
import { allModes, Mode } from "../Model/StudyMode";
import { FolderScope, KeyHandler, StudySession } from "../Model/StudySession";
import { EXTEND_PATH_SELECTOR, MIN_QUIZ_CARDS, STUDY_KEYS, WIDE_MODES } from "../Constants/StudyConstants";
import { StudyPreferenceRepository } from "../Repository/StudyPreferenceRepository";
import { CardRenderer } from "../View/CardRenderer";
import { TopBarView } from "../View/TopBarView";
import { ExtendPanelOptions, renderHome } from "../View/HomeView";
import { renderMessage, renderResults } from "../View/ResultView";
import { replaceCloseButton } from "../View/ModalCloseButton";
import { ResultRequest, StudyModeContext } from "../Modes/StudyModeContext";
import { FlashcardMode } from "../Modes/Flashcard/FlashcardMode";
import { QuizMode } from "../Modes/Quiz/QuizMode";
import { QuizProMode } from "../Modes/QuizPro/QuizProMode";
import { CheckTest } from "../Modes/Check/CheckTest";
import { TypingTest } from "../Modes/Typing/TypingTest";
import { ShooterGame } from "../Modes/Shooter/ShooterGame";
import { MatchGame } from "../Modes/Match/MatchGame";
import { shuffle } from "../../../Common/Utils/ArrayUtils";
import { restartAnimation } from "../../../Common/Utils/DomUtils";

// Actions that count as studying (the clock pauses after 60s without any)
const ACTIVITY_EVENTS = ["keydown", "mousedown", "wheel"];

export class StudyModal extends Modal {
    private readonly component = new Component();
    private readonly renderer: CardRenderer;
    private readonly preferences: StudyPreferenceRepository;

    private bodyEl!: HTMLElement;
    private topBar!: TopBarView;
    private mode: Mode = "flashcard";
    // Shortcuts of the current screen; changes with each screen
    private keyHandler: KeyHandler | null = null;
    // The running mode handles the keyboard itself (needs cleanup when switching modes)
    private session: StudySession | null = null;
    // Only allow closing via the X button, to avoid accidental outside clicks or Esc
    private allowClose = false;

    // Card set + "Mở rộng"
    // Cards of the note/folder the modal was opened from; `cards` is the current study set (changes when Mở rộng is on)
    private readonly baseCards: VocabCard[];
    private extendOn = false;
    private extendPath: string;
    // Latest folder load, to discard results of older inputs that arrive late
    private extendSeq = 0;
    private countEl: HTMLElement | null = null;
    private gridEl: HTMLElement | null = null;

    constructor(
        app: App,
        private cards: VocabCard[],
        // Record study time for the "Hoạt động học tập" tab
        private readonly tracker: StudyTrackerService,
        private readonly folderScope?: FolderScope,
    ) {
        super(app);
        this.renderer = new CardRenderer(app, this.component);
        this.preferences = new StudyPreferenceRepository(app);
        this.baseCards = cards;
        this.extendPath = folderScope?.folder ?? "";
    }

    // Modal lifecycle

    onOpen(): void {
        this.component.load();
        this.modalEl.addClass("vf-modal");

        this.topBar = new TopBarView(this.contentEl, {
            getActiveMode: () => this.mode,
            onSelect: (mode) => this.switchMode(mode),
            onClosed: () => this.session?.focus(),
            autoSpeak: this.preferences.isAutoSpeak(),
            onAutoSpeakChange: (on) => this.onAutoSpeakChange(on),
        });
        replaceCloseButton(this.modalEl, () => this.forceClose());

        // Key presses / clicks / scrolling all count as studying; after 60s without any the clock pauses
        for (const type of ACTIVITY_EVENTS) {
            this.modalEl.addEventListener(type, () => this.tracker.activity(), {
                capture: true,
                passive: true,
            });
        }
        this.bodyEl = this.contentEl.createDiv("vf-body");

        this.registerKeys();
        this.showHome();
    }

    // Real close: used by the X button and when the plugin is disabled
    forceClose(): void {
        this.allowClose = true;
        super.close();
    }

    close(): void {
        if (this.allowClose) {
            super.close();
            return;
        }
        // Esc while the mode picker is open only closes the menu
        if (this.topBar?.isMenuOpen) {
            this.topBar.closeMenu();
            return;
        }
        // Shake slightly to show the modal does not close this way
        restartAnimation(this.modalEl, "vf-blocked");
    }

    // Obsidian calls this on Esc (before the typing input sees the key): the menu and the current screen go first
    onEscapeKey(evt: KeyboardEvent): void {
        if (evt.defaultPrevented) {
            return;
        }
        evt.preventDefault();
        if (this.topBar?.isMenuOpen) {
            this.topBar.closeMenu();
            return;
        }
        if (this.session?.handleEscape?.()) {
            return;
        }
        this.close();
    }

    onClose(): void {
        this.tracker.end();
        this.topBar?.destroy();
        this.session?.destroy();
        stopSpeaking();
        this.component.unload();
        this.contentEl.empty();
    }

    private registerKeys(): void {
        for (const key of STUDY_KEYS) {
            this.scope.register([], key, (evt) => {
                // While typing the folder path, let keys (digits, space…) go into the input
                if ((evt.target as HTMLElement | null)?.closest?.(EXTEND_PATH_SELECTOR)) {
                    return true;
                }
                if (!this.keyHandler) {
                    return;
                }
                evt.preventDefault();
                this.keyHandler(key);
                return false;
            });
        }
    }

    private onAutoSpeakChange(on: boolean): void {
        this.preferences.saveAutoSpeak(on);
        // Turning off Tự đọc also stops the Advanced typing reading loop
        if (!on) {
            stopSpeaking();
        }
    }

    // Mode picker screen

    private showHome(): void {
        const modes = allModes();
        this.tracker.end();
        this.destroySession();
        this.modalEl.removeClass("vf-modal-wide");
        this.topBar.showHome();

        this.bodyEl.empty();
        const pick = (mode: Mode | undefined): void => {
            if (mode && this.cards.length) {
                this.switchMode(mode);
            }
        };

        let extend: ExtendPanelOptions | null = null;
        if (this.folderScope) {
            extend = {
                isOn: this.extendOn,
                path: this.extendPath,
                onToggle: (on) => (this.extendOn = on),
                onPathChange: (path) => (this.extendPath = path),
                onApply: () => void this.applyExtend(),
            };
        }

        const { countEl, gridEl } = renderHome(this.bodyEl, {
            modes,
            onPick: pick,
            extend,
        });
        this.countEl = countEl;
        this.gridEl = gridEl;
        if (extend && this.extendOn) {
            void this.applyExtend();
        }
        this.updateCount();

        this.keyHandler = (key) => pick(modes[Number(key) - 1]);
    }

    // Reload the card set from the Mở rộng state and the typed path
    private async applyExtend(): Promise<void> {
        const seq = ++this.extendSeq;
        if (!this.extendOn || !this.folderScope) {
            this.cards = this.baseCards;
            this.updateCount();
            return;
        }

        const folder = this.extendPath.trim().replace(/^\/+|\/+$/g, "");
        this.countEl?.setText("Đang đọc thư mục…");
        const cards = await this.folderScope.load(folder);
        if (seq !== this.extendSeq) {
            return;
        }

        this.cards = cards ?? [];
        if (cards === null) {
            this.updateCount("Không tìm thấy thư mục này");
        } else {
            this.updateCount();
        }
    }

    private updateCount(error?: string): void {
        let text = `${this.cards.length} từ vựng`;
        if (this.extendOn) {
            text += " trong thư mục";
        }
        this.countEl?.setText(error ?? text);
        this.countEl?.toggleClass("is-error", !!error);
        this.gridEl?.toggleClass("is-disabled", this.cards.length === 0);
    }

    // Switch mode

    private switchMode(mode: Mode): void {
        this.tracker.begin(mode);
        stopSpeaking();
        this.setActiveMode(mode);
        this.destroySession();

        switch (mode) {
            case "typing":
            case "typingPro": {
                this.startTyping(mode);
                break;
            }
            case "shooter": {
                this.startShooter(this.cards);
                break;
            }
            case "match": {
                this.startMatch(this.cards);
                break;
            }
            case "check": {
                this.startCheck(shuffle(this.cards), false);
                break;
            }
            case "dictation": {
                this.startCheck(shuffle(this.cards), true);
                break;
            }
            case "quizPro": {
                if (this.cards.length < MIN_QUIZ_CARDS) {
                    this.showMessage("Cần ít nhất 2 từ để làm trắc nghiệm.");
                } else {
                    new QuizProMode(this.createModeContext(), shuffle(this.cards)).start();
                }
                break;
            }
            case "flashcard": {
                new FlashcardMode(this.createModeContext(), shuffle(this.cards)).start();
                break;
            }
            case "quiz": {
                this.startQuiz();
                break;
            }
        }
    }

    private setActiveMode(mode: Mode): void {
        this.mode = mode;
        this.topBar.showMode(mode);
        // Two-column layout modes that need a wide modal
        this.modalEl.toggleClass("vf-modal-wide", WIDE_MODES.includes(mode));
        // Quiz: bigger modal, text and images scale up
        this.modalEl.toggleClass("vf-modal-quiz", mode === "quiz");
    }

    private destroySession(): void {
        this.session?.destroy();
        this.session = null;
    }

    private showMessage(text: string): void {
        this.keyHandler = null;
        renderMessage(this.bodyEl, text);
    }

    // Study modes

    private startQuiz(): void {
        // Image-only cards (no text meaning) cannot be used in quizzes
        const quizCards = this.cards.filter((card) => card.short);
        if (quizCards.length < MIN_QUIZ_CARDS) {
            this.showMessage("Cần ít nhất 2 từ có phần nghĩa để làm trắc nghiệm.");
            return;
        }
        new QuizMode(this.createModeContext(), shuffle(quizCards)).start();
    }

    private startTyping(mode: "typing" | "typingPro"): void {
        // The typing input handles keys itself, disabling flashcard/quiz shortcuts
        this.keyHandler = null;

        let variant: "words" | "examples" = "words";
        if (mode === "typingPro") {
            // Advanced typing: type each example sentence instead of a mixed word passage
            variant = "examples";
        }

        const typing = new TypingTest(this.bodyEl, this.cards, {
            variant,
            renderCard: (card, headEl, bodyEl) => {
                this.renderer.renderSpeaker(headEl, card.word);
                this.renderer.renderPronunciation(headEl, card);
                this.renderer.renderAnswer(card, bodyEl);
            },
            // New round (Esc / Retry) restarts timing, finishing stops it
            onStart: () => this.tracker.begin(mode),
            onFinish: () => {
                this.tracker.end();
                stopSpeaking();
            },
            // With Tự đọc on: Typing reads new words; Advanced typing reads the example then its translation, looping until the next sentence
            onSpeak: (text, translation) => {
                if (!this.topBar.isAutoSpeak) {
                    return;
                }
                if (mode === "typingPro") {
                    speakLoop(text, translation ?? "");
                } else {
                    speak(text);
                }
            },
            onPronounce: (text) => speak(text),
            // Stop the reading loop once the sentence is finished
            onPassageDone: () => stopSpeaking(),
        });
        this.session = typing;
        typing.start();
    }

    // dictation = Nghe chép: same retyping logic, but only a listen button instead of image + meaning
    private startCheck(cards: VocabCard[], dictation: boolean): void {
        this.keyHandler = null;
        this.session?.destroy();

        let renderClue: ((card: VocabCard, el: HTMLElement) => void) | null = null;
        let mode: Mode = "dictation";
        if (!dictation) {
            renderClue = (card, el) => this.renderer.renderClue(card, el);
            mode = "check";
        }

        const check = new CheckTest(this.bodyEl, cards, {
            renderClue,
            onFinish: (total, wrong) => {
                this.session = null;
                this.showResults({
                    total,
                    wrong,
                    mode,
                    retryWrong: () => this.startCheck(shuffle(wrong), dictation),
                    retryWrongLabel: "Làm lại từ sai",
                });
            },
        });
        this.session = check;
        check.start();
    }

    private startShooter(cards: VocabCard[]): void {
        this.keyHandler = null;
        this.session?.destroy();

        const game = new ShooterGame(this.bodyEl, cards, {
            onFinish: (total, missed) => {
                this.session = null;
                this.showResults({
                    total,
                    wrong: missed,
                    mode: "shooter",
                    retryWrong: () => this.startShooter(missed),
                    retryWrongLabel: "Chơi lại từ bị lọt",
                });
            },
            onClear: (card) => {
                if (this.topBar.isAutoSpeak) {
                    speak(card.word);
                }
            },
            imageUrl: (card) => this.renderer.imageUrl(card),
            settings: {
                lives: this.preferences.isShooterSettingOn("lives"),
                showWord: this.preferences.isShooterSettingOn("showWord"),
                save: (key, on) => this.preferences.saveShooterSetting(key, on),
                speed: this.preferences.getShooterSpeed(),
                saveSpeed: (speed) => this.preferences.saveShooterSpeed(speed),
            },
        });
        this.session = game;
        game.start();
    }

    private startMatch(cards: VocabCard[]): void {
        this.keyHandler = null;
        this.session?.destroy();

        const game = new MatchGame(this.bodyEl, cards, {
            onFinish: (total, wrong) => {
                this.session = null;
                this.showResults({
                    total,
                    wrong,
                    mode: "match",
                    retryWrong: () => this.startMatch(wrong),
                    retryWrongLabel: "Ghép lại từ sai",
                });
            },
            // A correct match reads the English word of that pair
            onMatch: (card) => speak(card.word),
        });
        this.session = game;
        game.start();
    }

    // Results

    private showResults(request: ResultRequest): void {
        // Stop timing when finished; resume when retrying (all or wrong ones)
        this.tracker.end();
        this.keyHandler = null;
        this.bodyEl.empty();

        renderResults(this.bodyEl, {
            total: request.total,
            wrong: request.wrong,
            retryWrongLabel: request.retryWrongLabel,
            onRetryAll: () => this.switchMode(request.mode),
            onRetryWrong: () => {
                this.tracker.begin(request.mode);
                request.retryWrong();
            },
            renderNoteCard: (card, parent) => this.renderer.renderNoteCard(card, parent),
        });
    }

    // Context for Flashcard / Quiz / Advanced quiz
    private createModeContext(): StudyModeContext {
        return {
            bodyEl: this.bodyEl,
            renderer: this.renderer,
            setKeyHandler: (handler) => (this.keyHandler = handler),
            isAutoSpeak: () => this.topBar.isAutoSpeak,
            getCards: () => this.cards,
            switchMode: (mode) => this.switchMode(mode),
            showResults: (request) => this.showResults(request),
            endTracking: () => this.tracker.end(),
        };
    }
}
