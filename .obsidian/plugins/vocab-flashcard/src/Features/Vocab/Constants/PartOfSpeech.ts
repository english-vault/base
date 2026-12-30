// Parts of speech used in the meta line of the standard format
export const POS_LIST = ["n", "v", "adj", "adv", "prep", "conj", "pron", "det", "phr v", "phr", "idiom"];

// Full names shown on the part-of-speech label of cards in notes
export const POS_FULL_NAMES: Record<string, string> = {
    n: "noun",
    v: "verb",
    adj: "adjective",
    adv: "adverb",
    prep: "preposition",
    conj: "conjunction",
    pron: "pronoun",
    det: "determiner",
    "phr v": "phrasal verb",
    phr: "phrase",
    idiom: "idiom",
};

// Online dictionary part-of-speech name → abbreviation
export const POS_SHORT_NAMES: Record<string, string> = {
    noun: "n",
    verb: "v",
    adjective: "adj",
    adverb: "adv",
    preposition: "prep",
};
