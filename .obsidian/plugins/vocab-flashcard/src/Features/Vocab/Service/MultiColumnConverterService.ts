import { ConvertResult } from "../Model/VocabCard";
import { countMultiColumns, findMultiColumns, findUntitledMultiColumns } from "./RawCardExtractor";

// Convert Multi-Column blocks to `> [!vocab]` callouts.
// Blocks whose heading cannot be inferred are left unchanged and counted in `skipped`.
export function convertMultiColumn(markdown: string): ConvertResult {
    const titled = findMultiColumns(markdown);
    const raws = [...titled, ...findUntitledMultiColumns(markdown, titled)].sort((a, b) => a.start - b.start);
    const total = countMultiColumns(markdown);

    let text = markdown;
    // Replace from last to first so earlier block positions do not shift
    for (const raw of [...raws].reverse()) {
        // Extra content in the image column (examples, notes…) is kept, placed after the meaning
        const body = [raw.rest, raw.extra].filter(Boolean).join("\n\n");
        let callout = buildVocabCallout(raw.heading, raw.imageEmbed, body);
        // A callout needs a blank line after it, otherwise the next line sticks to the callout
        if (!text.slice(raw.end).startsWith("\n\n")) {
            callout += "\n";
        }
        text = text.slice(0, raw.start) + callout + text.slice(raw.end);
    }

    return {
        text,
        converted: raws.length,
        skipped: total - raws.length,
    };
}

// Content of the `> [!vocab]` callout for one card
export function buildVocabCallout(heading: string, imageEmbed: string | undefined, body: string): string {
    const lines = [`> [!vocab] ${heading.trim()}`];

    // An empty `>` line puts the image in its own paragraph (CSS relies on it to move the image to the left column)
    if (imageEmbed) {
        lines.push(`> ${imageEmbed}`, ">");
    }

    if (body.trim()) {
        // Collapse consecutive blank lines into one
        for (const line of body
            .trim()
            .replace(/\n{3,}/g, "\n\n")
            .split("\n")) {
            if (line.trim()) {
                lines.push(`> ${line}`);
            } else {
                lines.push(">");
            }
        }
    }

    return lines.join("\n");
}
