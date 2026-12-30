export interface RawCard {
    start: number;
    end: number;
    // Heading line: `## word` of multi-column, or the part after `[!vocab]` of a callout
    heading: string;
    // The whole `![[image|size]]` or `![size](path)` embed, if any
    imageEmbed?: string;
    // Meaning part (markdown) after the heading
    rest: string;
    // Other content in the image column of Multi-Column (examples, a 2nd image…) — only used when converting
    extra?: string;
}

// Split image column of Multi-Column: first image + the rest
export interface ImageColumn {
    imageEmbed?: string;
    extra: string;
}
