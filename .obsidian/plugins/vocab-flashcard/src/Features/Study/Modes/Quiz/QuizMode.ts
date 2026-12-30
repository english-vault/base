import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { speak } from "../../../Pronunciation/Service/SpeechService";
import { Question } from "../../Model/StudySession";
import { buildQuestion } from "../../Service/QuestionService";
import { StudyModeContext } from "../StudyModeContext";
import { createNextButton, createOptionButtons, markAnswer } from "./QuizOptions";
import { shuffle } from "../../../../Common/Utils/ArrayUtils";

export class QuizMode {
    private questions: Question[] = [];
    private wrong: VocabCard[] = [];
    private index = 0;

    constructor(
        private readonly context: StudyModeContext,
        private readonly cards: VocabCard[],
    ) {}

    start(): void {
        this.questions = this.cards.map((card) => buildQuestion(card, this.context.getCards()));
        this.wrong = [];
        this.index = 0;
        this.show();
    }

    private show(): void {
        const { bodyEl, renderer } = this.context;
        bodyEl.empty();

        const question = this.questions[this.index];
        if (!question) {
            this.finish();
            return;
        }

        const { card, askWord } = question;
        // No progress/score shown while answering, only stats on the finish screen
        let answered = false;

        // Question
        const promptEl = bodyEl.createDiv("vf-question vf-enter");
        if (askWord) {
            renderer.renderSpeaker(promptEl, card.word);
            promptEl.createDiv({
                cls: "vf-word",
                text: card.word,
            });
            renderer.renderPronunciation(promptEl, card);
        } else {
            promptEl.createDiv({
                cls: "vf-meaning",
                text: card.short,
            });
        }
        const revealEl = promptEl.createDiv("vf-reveal");

        // Options
        const optionsEl = bodyEl.createDiv("vf-options");
        const buttons = createOptionButtons(optionsEl, question.options, (option) => {
            if (askWord) {
                return option.short;
            }
            return option.word;
        });
        const nextButton = createNextButton(bodyEl);

        // Right or wrong, the full answer is shown in the question card
        const choose = (i: number): void => {
            if (answered || !question.options[i]) {
                return;
            }
            answered = true;

            const correct = markAnswer(buttons, question, i);
            if (correct && this.context.isAutoSpeak()) {
                speak(card.word);
            }
            if (!correct) {
                this.wrong.push(card);
            }

            this.renderReveal(question, promptEl, revealEl);
            nextButton.show();
        };

        const next = (): void => {
            if (!answered) {
                return;
            }
            this.index++;
            this.show();
        };

        buttons.forEach((button, i) => (button.onclick = () => choose(i)));
        nextButton.onclick = next;

        // Options are picked with the mouse; the keyboard only uses Enter for next and S to listen
        this.context.setKeyHandler((key) => {
            if (key === "Enter") {
                next();
            } else if (key === "s") {
                // For meaning → word questions, pronunciation would reveal the answer
                if (askWord || answered) {
                    speak(card.word);
                }
            }
        });
    }

    // Options: left column has only the image, right column has word + IPA + explanation
    private renderReveal(question: Question, promptEl: HTMLElement, revealEl: HTMLElement): void {
        const { renderer } = this.context;
        const { card } = question;

        const contentEl = revealEl.createDiv("vf-reveal-content");
        renderer.renderImage(card, contentEl.createDiv("vf-reveal-media"));
        const textEl = contentEl.createDiv("vf-reveal-text");

        if (!question.askWord) {
            renderer.renderSpeaker(promptEl, card.word);
            // Word + IPA on one row to keep it short, so 4 options still fit in the modal
            const headEl = textEl.createDiv("vf-reveal-head");
            headEl.createDiv({
                cls: "vf-word",
                text: card.word,
            });
            renderer.renderPronunciation(headEl, card);
        }
        renderer.renderBody(card, textEl);
    }

    private finish(): void {
        const wrong = this.wrong;
        this.context.showResults({
            total: this.questions.length,
            wrong,
            mode: "quiz",
            retryWrong: () => new QuizMode(this.context, shuffle(wrong)).start(),
            retryWrongLabel: "Làm lại câu sai",
        });
    }
}
