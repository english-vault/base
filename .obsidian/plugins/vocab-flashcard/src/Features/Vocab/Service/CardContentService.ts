import { CardExample, VocabCard } from "../Model/VocabCard";
import { EXAMPLE_RE } from "../Constants/VocabPatterns";
import { escapeRegExp, stripMarkdown } from "../../../Common/Utils/TextUtils";

// Words in a long phrase at least this long are also masked on their own
const MASK_PART_MIN_LENGTH = 4;
// Max masked characters per occurrence
const MASK_MAX_LENGTH = 8;
const MASK_CHAR = "＿";

// Example sentences of a card, marked with a callout nested in the meaning:
//   > [!example] He hastily signed the contract.     ← title: English sentence
//   > Anh ấy **vội vàng** ký hợp đồng.               ← body: translation
export function cardExamples(card: VocabCard): CardExample[] {
    const examples: CardExample[] = [];
    const lines = card.body.split("\n");

    for (let i = 0; i < lines.length; i++) {
        const en = stripMarkdown(lines[i].trim().match(EXAMPLE_RE)?.[1] ?? "");
        if (!en) {
            continue;
        }

        const vi: string[] = [];
        while (i + 1 < lines.length && isTranslationLine(lines[i + 1])) {
            i++;
            vi.push(lines[i].trim().replace(/^>[ \t]?/, ""));
        }
        examples.push({
            en,
            vi: stripMarkdown(vi.join(" ")),
        });
    }
    return examples;
}

// Mask the English word in the meaning (e.g. examples) so Check mode does not reveal the answer.
// Mask the whole phrase and every word ≥ 4 letters in it ("cell service" → also masks "service" alone).
export function maskWord(markdown: string, word: string): string {
    const parts = [word, ...word.split(/\s+/).filter((part) => part.length >= MASK_PART_MIN_LENGTH)];
    let masked = markdown;
    for (const part of parts) {
        masked = masked.replace(new RegExp(escapeRegExp(part), "gi"), (found) =>
            MASK_CHAR.repeat(Math.min(found.length, MASK_MAX_LENGTH)),
        );
    }
    return masked;
}

// Translation line right below the example: still inside the callout, not yet another example
function isTranslationLine(line: string): boolean {
    const trimmed = line.trim();
    return /^>/.test(trimmed) && !EXAMPLE_RE.test(trimmed);
}
