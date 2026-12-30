import { ClipPayload } from "../Model/ClipPayload";
import { collapseWhitespace } from "../../../Common/Utils/TextUtils";

// Validate + clean the received JSON; return null if `text` is missing
export function toClipPayload(raw: unknown): ClipPayload | null {
    if (!raw || typeof raw !== "object") {
        return null;
    }

    const record = raw as Record<string, unknown>;
    const text = cleanString(record.text);
    if (!text) {
        return null;
    }

    return {
        text,
        translation: cleanString(record.translation),
        phonetic: cleanString(record.phonetic),
        source: cleanString(record.source),
        meanings: objectItems(record.meanings).map((meaning) => ({
            pos: cleanString(meaning.pos),
            terms: arrayOrEmpty(meaning.terms).map(cleanString).filter(Boolean),
        })),
        definitions: objectItems(record.definitions).map((definition) => ({
            pos: cleanString(definition.pos),
            gloss: cleanString(definition.gloss),
            example: cleanString(definition.example),
        })),
        sentence: cleanString(record.sentence),
        sentenceTranslation: cleanString(record.sentenceTranslation),
        title: cleanString(record.title),
        url: cleanString(record.url),
    };
}

// Written briefly like hand-written notes; the full `[!vocab]` card is built later with the vocab-illustrate skill:
//   - **condo**: căn hộ chung cư
export function buildClipLine(payload: ClipPayload): string {
    const meaning = payload.translation || payload.meanings[0]?.terms[0] || "";
    if (meaning) {
        return `- **${payload.text}**: ${meaning}`;
    }
    return `- **${payload.text}**`;
}

// Clean values

function cleanString(value: unknown): string {
    if (typeof value === "string") {
        return collapseWhitespace(value);
    }
    return "";
}

function arrayOrEmpty(value: unknown): unknown[] {
    if (Array.isArray(value)) {
        return value;
    }
    return [];
}

function objectItems(value: unknown): Record<string, unknown>[] {
    return arrayOrEmpty(value).filter((item) => item && typeof item === "object") as Record<string, unknown>[];
}
