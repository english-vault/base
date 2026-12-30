export interface ClipMeaning {
    // Vietnamese part of speech, e.g. "danh từ"
    pos: string;
    terms: string[];
}

export interface ClipDefinition {
    pos: string;
    gloss: string;
    example: string;
}

// Vocabulary sent when clicking the Obsidian button in the lookup popup
export interface ClipPayload {
    // The highlighted word or phrase
    text: string;
    // Vietnamese meaning
    translation: string;
    // Google-style transcription (e.g. `ˈsalvij`), not standard IPA
    phonetic: string;
    // Sent by the extension, note line not used yet
    source: string;
    // Meanings grouped by Vietnamese part of speech, e.g. { pos: "danh từ", terms: ["sự cứu hộ"] }
    meanings: ClipMeaning[];
    // English definition
    definitions: ClipDefinition[];
    // Sentence on the page containing the word + its translation (may be empty)
    sentence: string;
    sentenceTranslation: string;
    // Title + URL of the page being read
    title: string;
    url: string;
}

export type ClipStatus = "inserted" | "duplicate" | "no-note" | "reading-view";

// Result returned to the extension
export interface ClipResult {
    status: ClipStatus;
    // Name of the note the card was inserted into
    file?: string;
}

export type ClipHandler = (payload: ClipPayload) => Promise<ClipResult>;
