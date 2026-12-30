// Max length of the short meaning shown in quizzes
const SHORT_TEXT_MAX_LENGTH = 140;
const ELLIPSIS = "...";

// Regex / HTML / Markdown

export function escapeRegExp(text: string): string {
    return text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

export function stripHtml(text: string): string {
    return text.replace(/<[^>]+>/g, "");
}

// Remove the `<rt>…</rt>` reading of a `<ruby>` tag
export function stripRubyReading(text: string): string {
    return text.replace(/<rt>[\s\S]*?<\/rt>/g, "");
}

// Remove inline formatting marks: `**`, `__`, `==`, `` ` ``
export function stripInlineFormatting(text: string): string {
    return text.replace(/\*\*|__|==|`/g, "");
}

// Remove HTML + markdown marks and collapse whitespace: plain text remains
export function stripMarkdown(text: string): string {
    return stripHtml(text)
        .replace(/^\s*[-*]\s+/, "")
        .replace(/\*\*|__|==|[*_`]/g, "")
        .replace(/\s+/g, " ")
        .trim();
}

// Mask / truncate strings

// Replace every occurrence of `word` (case-insensitive) with `___`
export function maskOccurrences(text: string, word: string): string {
    return text.replace(new RegExp(escapeRegExp(word), "gi"), "___");
}

// Truncate strings longer than 140 characters, appending "..."
export function truncateShortText(text: string): string {
    if (text.length > SHORT_TEXT_MAX_LENGTH) {
        return text.slice(0, SHORT_TEXT_MAX_LENGTH - ELLIPSIS.length) + ELLIPSIS;
    }
    return text;
}

// Whitespace / special characters

// Collapse all consecutive whitespace into one space, then trim both ends
export function collapseWhitespace(text: string): string {
    return text.replace(/\s+/g, " ").trim();
}

// Convert Windows (\r\n) and old Mac (\r) line endings to \n.
// Git on Windows can check notes out with \r\n, and `.` in a regex does not match \r.
export function normalizeLineEndings(text: string): string {
    return text.replace(/\r\n?/g, "\n");
}

// Remove diacritics (café → cafe)
export function stripDiacritics(text: string): string {
    return text.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
}

// Convert curly quotes and ellipsis to characters available on the keyboard
function replaceSmartPunctuation(text: string): string {
    return text.replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/…/g, "...");
}

// Text used by Typing / Advanced typing: curly quotes, dashes, ellipsis,
// non-breaking spaces and accented letters are all converted to plain keyboard characters.
export function toTypingText(text: string): string {
    const plain = replaceSmartPunctuation(text)
        .replace(/[—–]/g, "-")
        .replace(/\u00a0/g, " ");
    return stripDiacritics(plain);
}

// Text used by Shooter: remove diacritics, convert curly quotes / ellipsis, collapse whitespace
export function toShooterText(word: string): string {
    return collapseWhitespace(replaceSmartPunctuation(stripDiacritics(word)));
}
