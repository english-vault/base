import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { cardExamples } from "../../../Vocab/Service/CardContentService";
import { Passage, Token, TypingVariant } from "./TypingModel";
import { shuffle } from "../../../../Common/Utils/ArrayUtils";
import { toTypingText } from "../../../../Common/Utils/TextUtils";

export function buildPassages(cards: VocabCard[], variant: TypingVariant): Passage[] {
    if (variant === "examples") {
        return buildExamplePassages(cards);
    }
    return [
        {
            tokens: buildWordTokens(cards),
        },
    ];
}

// Shuffle the cards, then split phrases into individual words to type
function buildWordTokens(cards: VocabCard[]): Token[] {
    return shuffle(cards).flatMap((card) => tokenize(card.word, card));
}

// Advanced typing: shuffle cards, each example sentence is a passage (cards with 2 sentences type both);
// cards without examples (too easy) retype the word itself, with the meaning shown above.
function buildExamplePassages(cards: VocabCard[]): Passage[] {
    const passages: Passage[] = [];
    for (const card of shuffle(cards)) {
        const examples = cardExamples(card);
        if (!examples.length) {
            passages.push({
                tokens: tokenize(card.word, card),
                caption: card.short,
                speech: card.word,
            });
        }
        for (const { en, vi } of examples) {
            passages.push({
                tokens: tokenize(en, card),
                caption: vi,
                speech: en,
            });
        }
    }
    return passages.filter((passage) => passage.tokens.length);
}

function tokenize(text: string, card: VocabCard): Token[] {
    return toTypingText(text)
        .split(/\s+/)
        .filter(Boolean)
        .map((part) => ({
            text: part,
            card,
        }));
}
