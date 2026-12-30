import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { speak } from "../../../Pronunciation/Service/SpeechService";
import { Question } from "../../Model/StudySession";
import { buildQuestion } from "../../Service/QuestionService";
import { StudyModeContext } from "../StudyModeContext";
import { createNextButton, createOptionButtons, markAnswer } from "../Quiz/QuizOptions";
import { shuffle } from "../../../../Common/Utils/ArrayUtils";

export class QuizProMode {
    private questions: Question[] = [];
    private wrong: VocabCard[] = [];
    private index = 0;

    constructor(
        private readonly context: StudyModeContext,
        private readonly cards: VocabCard[],
    ) {}

    start(): void {
        this.questions = this.cards.map((card) => ({
            ...buildQuestion(card, this.context.getCards()),
            askWord: false,
        }));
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

        const { card } = question;
        let answered = false;

        // Left: clue
        const layout = bodyEl.createDiv("vf-check-layout vf-enter");
        const side = layout.createDiv("vf-type-side");
        renderer.renderClue(card, side.createDiv("vf-type-card"));

        // Right: options
        const main = layout.createDiv("vf-pro-main");
        const optionsEl = main.createDiv("vf-options vf-options-vertical");
        const buttons = createOptionButtons(optionsEl, question.options, (option) => option.word);
        const nextButton = createNextButton(main);

        const choose = (i: number): void => {
            if (answered) {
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

            this.renderRevealedCard(card, side);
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

        this.context.setKeyHandler((key) => {
            if (key === "Enter") {
                next();
            } else if (key === "s" && answered) {
                // Playing pronunciation before choosing reveals the answer
                speak(card.word);
            }
        });
    }

    // After choosing, the left card shows everything: word, pronunciation, unmasked meaning
    private renderRevealedCard(card: VocabCard, side: HTMLElement): void {
        const { renderer } = this.context;
        side.empty();
        const cardEl = side.createDiv("vf-type-card");
        const headEl = cardEl.createDiv("vf-type-card-head");
        headEl.createDiv({
            cls: "vf-type-card-word",
            text: card.word,
        });
        renderer.renderSpeaker(headEl, card.word);
        renderer.renderPronunciation(headEl, card);
        renderer.renderAnswer(card, cardEl.createDiv("vf-type-card-content"));
    }

    private finish(): void {
        const wrong = this.wrong;
        this.context.showResults({
            total: this.questions.length,
            wrong,
            mode: "quizPro",
            retryWrong: () => new QuizProMode(this.context, shuffle(wrong)).start(),
            retryWrongLabel: "Làm lại câu sai",
        });
    }
}
