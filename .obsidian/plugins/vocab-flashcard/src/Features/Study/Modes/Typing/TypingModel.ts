import { VocabCard } from "../../../Vocab/Model/VocabCard";

// A word to type, with the card it belongs to
export interface Token {
    text: string;
    card: VocabCard;
}

// A continuous typing passage: the whole mixed word passage (Typing) or one example sentence (Advanced typing)
export interface Passage {
    tokens: Token[];
    // Translation shown above the example sentence (Advanced typing only)
    caption?: string;
    // Text read aloud at the start of the passage when Tự đọc is on (Advanced typing only: the whole example)
    speech?: string;
}

// words: Typing, mixes all words into one passage; examples: Advanced typing, one example sentence at a time
export type TypingVariant = "words" | "examples";

export interface TypingTestOptions {
    variant: TypingVariant;
    // Render the card's IPA, image and meaning (shared with flashcard)
    renderCard: (card: VocabCard, headEl: HTMLElement, bodyEl: HTMLElement) => void;
    // Start a round (first time, Esc new round, Retry)
    onStart: () => void;
    // Finished the round
    onFinish: () => void;
    // Read aloud: Typing reads the word when the caret reaches a new card, Advanced typing reads the whole sentence (with translation) on a new sentence
    onSpeak: (text: string, translation?: string) => void;
    // Tab: read the word aloud regardless of Tự đọc
    onPronounce: (text: string) => void;
    // Finished a sentence (Advanced typing), before moving to the next one
    onPassageDone: () => void;
}
