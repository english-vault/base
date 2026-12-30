import { requestUrl } from "obsidian";
import { Pronunciation } from "../Model/Pronunciation";

const DICTIONARY_API_URL = "https://api.dictionaryapi.dev/api/v2/entries/en/";

// Look up IPA + part of speech of a word. Returns empty on network error or not found.
export async function fetchPronunciation(word: string): Promise<Pronunciation> {
    try {
        const response = await requestUrl({
            url: `${DICTIONARY_API_URL}${encodeURIComponent(word)}`,
            throw: false,
        });
        if (response.status !== 200) {
            return {};
        }

        const entry = response.json?.[0];
        const ipa = entry?.phonetic || entry?.phonetics?.find((phonetic: { text?: string }) => phonetic.text)?.text;
        return {
            ipa,
            pos: entry?.meanings?.[0]?.partOfSpeech,
        };
    } catch {
        return {};
    }
}
