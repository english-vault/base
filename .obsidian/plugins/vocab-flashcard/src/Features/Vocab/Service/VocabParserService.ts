import { RawCard } from "../Model/RawCard";
import { VocabCard } from "../Model/VocabCard";
import {
    EQUALS_HIGHLIGHT_RE,
    HIGHLIGHT_RE,
    IMAGE_RE,
    IPA_RE,
    META_LINE_RE,
    POS_RE,
    RUBY_READING_RE,
} from "../Constants/VocabPatterns";
import { findCallouts, findMultiColumns } from "./RawCardExtractor";
import {
    maskOccurrences,
    normalizeLineEndings,
    stripHtml,
    stripInlineFormatting,
    stripMarkdown,
    stripRubyReading,
    truncateShortText,
} from "../../../Common/Utils/TextUtils";

// API

// Read vocab cards in both formats:
//
// 1. Callout (the plugin's format, no other plugin needed):
//      > [!vocab] word
//      > ![[image]]
//      > (n) ==meaning==
//
// 2. Old Multi-Column block:
//      --- start-multi-column ...
//      ![[image]]
//      --- column-break ---
//      ## word        (any heading level; or `## word : meaning`)
//      meaning
//      --- end-multi-column
export function parseVocab(markdown: string, sourcePath: string): VocabCard[] {
    const text = normalizeLineEndings(markdown);
    const raws = [...findCallouts(text), ...findMultiColumns(text)].sort((a, b) => a.start - b.start);
    return raws.map((raw) => toCard(raw, sourcePath)).filter((card): card is VocabCard => card !== null);
}

// Prefer the first highlight (==...== or <mark>), otherwise use the first line.
export function shortMeaning(body: string, word: string): string {
    const highlight = body.match(HIGHLIGHT_RE);
    const firstLine = body.split("\n").find((line) => line.trim() && !IMAGE_RE.test(line)) ?? "";

    let source: string;
    if (highlight) {
        source = highlight[1] ?? highlight[2];
    } else {
        source = firstLine;
    }

    // Mask the original word so quiz options do not give it away
    const masked = maskOccurrences(stripMarkdown(source), word);
    return truncateShortText(masked);
}

// Convert a raw card → VocabCard

function toCard(raw: RawCard, sourcePath: string): VocabCard | null {
    // `<ruby>reposition<rt>phiên âm</rt></ruby> : đặt lại vị trí`
    const reading = raw.heading.match(RUBY_READING_RE)?.[1].trim() || undefined;
    const standard = toStandardCard(raw, reading, sourcePath);
    if (standard) {
        return standard;
    }

    const [rawWord, ...inlineMeaning] = headingText(raw.heading).split(":");
    const word = stripInlineFormatting(rawWord).trim();
    const body = [inlineMeaning.join(":").trim(), raw.rest].filter(Boolean).join("\n\n");
    const image = extractImageLink(raw);
    if (!word || (!body && !image)) {
        return null;
    }

    let short = "";
    if (body) {
        short = shortMeaning(body, word);
    }

    return {
        word,
        body,
        short,
        image,
        pos: body.match(POS_RE)?.[1].trim().toLowerCase(),
        ipa: body.match(IPA_RE)?.[0],
        reading,
        sourcePath,
    };
}

// Standard format:
//   > [!vocab] <ruby>hastily<rt>hây(s) tờ ly</rt></ruby>
//   > ![[image]]
//   >
//   > (adv) /ˈheɪstəli/          ← meta line: part of speech + IPA
//   > ==một cách vội vàng==       ← short meaning, quizzes always use this line
//   >
//   > optional details
// Invalid format (missing meta or meaning line) returns null to fall back to the old parsing.
function toStandardCard(raw: RawCard, reading: string | undefined, sourcePath: string): VocabCard | null {
    const lines = raw.rest.split("\n");
    const meta = lines[0]?.trim().match(META_LINE_RE);
    if (!meta) {
        return null;
    }

    const meaningAt = lines.findIndex((line, i) => i > 0 && line.trim());
    const highlight = lines[meaningAt]?.match(EQUALS_HIGHLIGHT_RE);
    if (!highlight) {
        return null;
    }

    const word = stripInlineFormatting(headingText(raw.heading)).trim();
    if (!word) {
        return null;
    }

    const masked = maskOccurrences(stripMarkdown(highlight[1]), word);
    return {
        word,
        // Remove the meta line: the modal shows part of speech + IPA separately
        body: lines.slice(meaningAt).join("\n").trim(),
        short: truncateShortText(masked),
        image: extractImageLink(raw),
        pos: meta[1],
        ipa: meta[2],
        reading,
        sourcePath,
    };
}

// Helpers

// Heading text of the card: remove the `<rt>` reading and all HTML tags
function headingText(heading: string): string {
    return stripHtml(stripRubyReading(heading));
}

// Image path in the card's `![[image|size]]` or `![size](path)`
function extractImageLink(raw: RawCard): string | undefined {
    const match = raw.imageEmbed?.match(IMAGE_RE);
    if (!match) {
        return undefined;
    }
    if (match[1]) {
        return match[1].trim();
    }
    return decodeLinkPath(match[2].trim());
}

// Markdown links encode spaces and special characters (`my%20image.webp`)
function decodeLinkPath(path: string): string {
    try {
        return decodeURIComponent(path);
    } catch {
        return path;
    }
}
