import { POS_LIST } from "./PartOfSpeech";

const POS_GROUP = POS_LIST.join("|");

// Card blocks

export const MULTI_COLUMN_RE = /^--- start-multi-column[^\n]*\n([\s\S]*?)^--- end-multi-column[^\n]*/gm;

export const COLUMN_BREAK_RE = /^--- column-break ---\s*$/m;

export const COLUMN_SETTINGS_RE = /```column-settings[\s\S]*?```/;

// First line `> [!vocab] word`, followed by lines starting with `>`
export const CALLOUT_RE = /^>[ \t]*\[!vocab\][+-]?[ \t]*(.*)\n?((?:^>.*(?:\n|$))*)/gim;

// Opening line of a vocab card: `> [!vocab] word` (used for counting cards)
export const VOCAB_CARD_START_RE = /^>[ \t]*\[!vocab\]/gim;

// Example sentence callout nested in the card: `> [!example] English sentence`
export const EXAMPLE_RE = /^>[ \t]*\[!example\][+-]?[ \t]*(.*)$/i;

// Heading of any level in the meaning column of Multi-Column
export const HEADING_RE = /^#{1,6}\s+(.+)$/m;

// Card content

// Image embed in either format:
// - wiki link `![[image.webp|size]]` → group 1 = path
// - markdown `![size](assets/image.webp)` or `![](<assets/my image.webp>)` → group 2 = path
export const IMAGE_RE = /!\[\[([^\]|]+)(?:\|[^\]]*)?\]\]|!\[[^\]]*\]\(<?([^)>]+)>?\)/;

export const POS_RE = /^\(([a-zA-Z. /-]{1,20})\)/;

// Only accept /.../ containing IPA characters so "and/or" is not mistaken for it
export const IPA_RE = /\/[^/\n]*[ɪʊəɛæʌɔɑɒθðʃʒŋˈˌːɜɚɝ][^/\n]*\//;

export const HIGHLIGHT_RE = /==([^=]+)==|<mark[^>]*>([\s\S]*?)<\/mark>/;

export const EQUALS_HIGHLIGHT_RE = /==([^=]+)==/;

export const RUBY_READING_RE = /<rt>([\s\S]*?)<\/rt>/;

// Meta line of the standard format (read from markdown): `(adv) /ˈheɪstəli/`
export const META_LINE_RE = new RegExp(`^\\((${POS_GROUP})\\)\\s*(\\/[^/\\n]+\\/)?\\s*$`);

// Meta line in a rendered card (trimmed)
export const RENDERED_META_RE = new RegExp(`^\\((${POS_GROUP})\\)\\s*(\\/[^/\\n]+\\/)?$`);
