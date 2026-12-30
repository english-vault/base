export interface VocabCard {
    word: string;
    // Full meaning (markdown) under the `## word` heading
    body: string;
    // Short meaning used in quizzes; empty if the card only has an image
    short: string;
    // Image link in `![[...]]` or `![](...)`, if any
    image?: string;
    // Part of speech at the start of the meaning, e.g. `(adj)` → "adj"
    pos?: string;
    // IPA in `/raɪp/` form if the note has it
    ipa?: string;
    // Vietnamese phonetic reading in the <rt> tag of the heading
    reading?: string;
    sourcePath: string;
}

// Example sentence of a card: English sentence + translation
export interface CardExample {
    en: string;
    vi: string;
}

// Result of converting Multi-Column blocks to callouts
export interface ConvertResult {
    text: string;
    converted: number;
    skipped: number;
}
