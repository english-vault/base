import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { Question } from "../../Model/StudySession";
import { OPTION_LETTERS } from "../../Constants/StudyConstants";

// One button per option: letter A–D + content
export function createOptionButtons(
    container: HTMLElement,
    options: VocabCard[],
    getText: (option: VocabCard) => string,
): HTMLButtonElement[] {
    return options.map((option, i) => {
        const button = container.createEl("button", {
            cls: "vf-option",
        });
        button.createSpan({
            cls: "vf-option-key",
            text: OPTION_LETTERS[i],
        });
        button.createSpan({
            cls: "vf-option-text",
            text: getText(option),
        });
        return button;
    });
}

// Highlight the correct option (and the chosen one if wrong), lock all buttons; returns true if correct
export function markAnswer(buttons: HTMLButtonElement[], question: Question, chosenIndex: number): boolean {
    const correct = question.options[chosenIndex] === question.card;
    buttons[question.options.indexOf(question.card)].addClass("is-correct");
    if (!correct) {
        buttons[chosenIndex].addClass("is-wrong");
    }
    buttons.forEach((button) => (button.disabled = true));
    return correct;
}

// "Câu tiếp" button (hidden until an option is chosen)
export function createNextButton(parent: HTMLElement): HTMLButtonElement {
    const footer = parent.createDiv("vf-quiz-footer");
    const nextButton = footer.createEl("button", {
        cls: "mod-cta",
        text: "Câu tiếp",
    });
    nextButton.hide();
    return nextButton;
}
