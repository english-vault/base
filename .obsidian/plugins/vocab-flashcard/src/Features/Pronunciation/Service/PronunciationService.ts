import { Pronunciation } from "../Model/Pronunciation";
import { fetchPronunciation } from "../Repository/DictionaryApiRepository";
import { POS_SHORT_NAMES } from "../../Vocab/Constants/PartOfSpeech";

const cache = new Map<string, Promise<Pronunciation>>();

// Look up IPA + part of speech; the API is called only once per word
export function lookupPronunciation(word: string): Promise<Pronunciation> {
    const key = word.toLowerCase();
    let result = cache.get(key);
    if (!result) {
        result = fetchPronunciation(key);
        cache.set(key, result);
    }
    return result;
}

// Dictionary part-of-speech name ("noun") → abbreviation ("n"); unknown ones stay unchanged
export function toShortPos(pos?: string): string | undefined {
    if (!pos) {
        return undefined;
    }
    return POS_SHORT_NAMES[pos] ?? pos;
}
