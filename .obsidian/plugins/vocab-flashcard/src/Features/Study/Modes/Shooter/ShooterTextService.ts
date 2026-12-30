import { shuffle } from "../../../../Common/Utils/ArrayUtils";

// Number of scramble attempts to get something different from the original
const SCRAMBLE_TRIES = 6;

// Scramble letters within each word, keeping spaces; words longer than 2 letters try to differ from the original
export function scrambleWords(text: string): string {
    return text
        .split(" ")
        .map((word) => scrambleWord(word))
        .join(" ");
}

function scrambleWord(word: string): string {
    if (word.length < 2) {
        return word;
    }
    let result = word;
    for (let tries = 0; tries < SCRAMBLE_TRIES && result.toLowerCase() === word.toLowerCase(); tries++) {
        result = shuffle([...word]).join("");
    }
    return result;
}

// Hint when text is hidden: the first `typed` letters are real; the rest of the current word is the unused letters
// in scrambled order; following words keep their scrambled form.
export function hintText(text: string, scramble: string, typed: number): string {
    let result = text.slice(0, typed);
    let start = 0;

    for (const word of text.split(" ")) {
        const end = start + word.length;
        if (end > typed) {
            const pool = [...scramble.slice(start, end)];
            // Remove the correctly typed letters of this word from the scrambled version
            for (const ch of text.slice(start, Math.max(start, typed))) {
                const k = pool.findIndex((letter) => letter.toLowerCase() === ch.toLowerCase());
                if (k >= 0) {
                    pool.splice(k, 1);
                }
            }
            result += pool.join("");
        }
        if (end < text.length && end >= typed) {
            result += " ";
        }
        start = end + 1;
    }
    return result;
}
