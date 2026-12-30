import { ImageColumn, RawCard } from "../Model/RawCard";
import {
    CALLOUT_RE,
    COLUMN_BREAK_RE,
    COLUMN_SETTINGS_RE,
    HEADING_RE,
    IMAGE_RE,
    MULTI_COLUMN_RE,
} from "../Constants/VocabPatterns";

// A first line longer than this (with no `:` near the start) is treated as a paragraph, not a heading
const UNTITLED_HEADING_MAX_LENGTH = 60;
const UNTITLED_COLON_MAX_INDEX = 40;

// `> [!vocab]` callout

export function findCallouts(markdown: string): RawCard[] {
    const raws: RawCard[] = [];
    for (const match of markdown.matchAll(CALLOUT_RE)) {
        const lines = match[2].split("\n").map((line) => line.replace(/^>[ \t]?/, ""));

        // The first image line is the illustration, the rest is the meaning
        const imageLine = lines.findIndex((line) => IMAGE_RE.test(line) && line.replace(IMAGE_RE, "").trim() === "");
        let imageEmbed: string | undefined;
        if (imageLine >= 0) {
            imageEmbed = lines[imageLine].match(IMAGE_RE)![0];
            lines.splice(imageLine, 1);
        }

        raws.push({
            start: match.index!,
            end: match.index! + match[0].length,
            heading: match[1],
            imageEmbed,
            rest: lines.join("\n").trim(),
        });
    }
    return raws;
}

// Multi-Column block

// Split column 1 of Multi-Column into the first image + the rest (dropping the column-settings block)
export function splitImageColumn(column: string): ImageColumn {
    const content = column.replace(COLUMN_SETTINGS_RE, "");
    const imageEmbed = content.match(IMAGE_RE)?.[0];

    let withoutImage: string;
    if (imageEmbed) {
        withoutImage = content.replace(imageEmbed, "");
    } else {
        withoutImage = content;
    }

    return {
        imageEmbed,
        extra: withoutImage.trim(),
    };
}

// Multi-Column block with a `## word` heading in the meaning column
export function findMultiColumns(markdown: string): RawCard[] {
    const raws: RawCard[] = [];
    for (const match of markdown.matchAll(MULTI_COLUMN_RE)) {
        const parts = match[1].split(COLUMN_BREAK_RE);
        if (parts.length < 2) {
            continue;
        }

        const second = parts.slice(1).join("\n");
        const heading = second.match(HEADING_RE);
        if (!heading || heading.index === undefined) {
            continue;
        }

        raws.push({
            start: match.index!,
            end: match.index! + match[0].length,
            heading: heading[1],
            ...splitImageColumn(parts[0]),
            rest: second.slice(heading.index + heading[0].length).trim(),
        });
    }
    return raws;
}

// Multi-Column block without a heading (e.g. image captions "Lighthouse", "put away: cất đi"):
// use the first line as the heading; if it is a long paragraph, use the first bold phrase.
export function findUntitledMultiColumns(markdown: string, titled: RawCard[]): RawCard[] {
    const raws: RawCard[] = [];
    for (const match of markdown.matchAll(MULTI_COLUMN_RE)) {
        if (titled.some((raw) => raw.start === match.index)) {
            continue;
        }

        const parts = match[1].split(COLUMN_BREAK_RE);
        if (parts.length < 2) {
            continue;
        }

        const text = parts.slice(1).join("\n").trim();
        const [first, ...others] = text.split("\n");
        if (!first?.trim()) {
            continue;
        }

        const colon = first.indexOf(":");
        let heading: string;
        let rest: string;
        if (first.length <= UNTITLED_HEADING_MAX_LENGTH || (colon > 0 && colon <= UNTITLED_COLON_MAX_INDEX)) {
            heading = first.trim();
            rest = others.join("\n").trim();
        } else {
            const bold = first
                .match(/\*\*([^*]+)\*\*/)?.[1]
                .replace(/["“”]/g, "")
                .trim();
            if (!bold) {
                continue;
            }
            heading = bold;
            rest = text;
        }

        raws.push({
            start: match.index!,
            end: match.index! + match[0].length,
            heading,
            ...splitImageColumn(parts[0]),
            rest,
        });
    }
    return raws;
}

// Number of Multi-Column blocks in the note (with or without a heading)
export function countMultiColumns(markdown: string): number {
    return [...markdown.matchAll(MULTI_COLUMN_RE)].length;
}
