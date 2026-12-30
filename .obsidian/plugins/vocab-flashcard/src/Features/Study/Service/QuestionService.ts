import { VocabCard } from "../../Vocab/Model/VocabCard";
import { Question } from "../Model/StudySession";
import { OPTION_COUNT } from "../Constants/StudyConstants";
import { shuffle } from "../../../Common/Utils/ArrayUtils";

// Question for `card`, distractors taken from `pool`
export function buildQuestion(card: VocabCard, pool: VocabCard[]): Question {
    // Distractors must differ in both word and short meaning so no two options are identical
    const distractors = shuffle(pool.filter((candidate) => isValidDistractor(candidate, card)));

    const options: VocabCard[] = [card];
    for (const candidate of distractors) {
        if (options.length >= OPTION_COUNT) {
            break;
        }
        if (options.some((option) => option.short === candidate.short || option.word === candidate.word)) {
            continue;
        }
        options.push(candidate);
    }

    return {
        card,
        askWord: Math.random() < 0.5,
        options: shuffle(options),
    };
}

function isValidDistractor(candidate: VocabCard, card: VocabCard): boolean {
    return (
        candidate !== card &&
        !!candidate.short &&
        candidate.word.toLowerCase() !== card.word.toLowerCase() &&
        candidate.short !== card.short
    );
}
