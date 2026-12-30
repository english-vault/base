import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { speak } from "../../../Pronunciation/Service/SpeechService";
import { StudyModeContext } from "../StudyModeContext";
import { renderFlashcardDone } from "../../View/ResultView";

type FlipAxis = "x" | "y";

export class FlashcardMode {
    private index = 0;

    constructor(
        private readonly context: StudyModeContext,
        private readonly cards: VocabCard[],
    ) {}

    start(): void {
        this.index = 0;
        this.show();
    }

    // Card display

    private show(): void {
        const { bodyEl, renderer } = this.context;
        bodyEl.empty();

        const card = this.cards[this.index];
        if (!card) {
            this.showDone();
            return;
        }

        const scene = bodyEl.createDiv("vf-scene vf-enter");
        const flipper = scene.createDiv("vf-flip");

        const front = flipper.createDiv("vf-face vf-face-front");
        renderer.renderSpeaker(front, card.word);
        const center = front.createDiv("vf-front-center");
        center.createDiv({
            cls: "vf-word",
            text: card.word,
        });
        renderer.renderPronunciation(center, card);

        const back = flipper.createDiv("vf-face vf-face-back");
        renderer.renderSpeaker(back, card.word);
        back.createDiv({
            cls: "vf-back-word",
            text: card.word,
        });
        renderer.renderAnswer(card, back.createDiv("vf-back-content"));

        // Flip around the horizontal axis (Space/click) or vertical axis (↑ ↓); flipping back keeps the same axis
        let flipped = false;
        const flip = (axis: FlipAxis): void => {
            if (!flipped) {
                flipper.dataset.axis = axis;
            }
            flipped = !flipped;
            flipper.toggleClass("is-flipped", flipped);
        };

        scene.onclick = (evt) => {
            if (!(evt.target as HTMLElement).closest(".vf-speak, a")) {
                flip("y");
            }
        };

        this.context.setKeyHandler((key) => {
            if (key === " " || key === "Enter") {
                flip("y");
            } else if (key === "ArrowUp" || key === "ArrowDown") {
                flip("x");
            } else if (key === "ArrowLeft") {
                this.go(-1);
            } else if (key === "ArrowRight") {
                this.go(1);
            } else if (key === "s") {
                speak(card.word);
            }
        });
    }

    private go(step: number): void {
        if (this.index + step < 0) {
            return;
        }
        this.index += step;
        this.show();
    }

    // Finish

    private showDone(): void {
        this.context.endTracking();
        this.context.setKeyHandler((key) => {
            if (key === "Enter") {
                this.context.switchMode("flashcard");
            }
        });
        renderFlashcardDone(this.context.bodyEl, {
            total: this.cards.length,
            onRestart: () => this.context.switchMode("flashcard"),
            onQuiz: () => this.context.switchMode("quiz"),
        });
    }
}
