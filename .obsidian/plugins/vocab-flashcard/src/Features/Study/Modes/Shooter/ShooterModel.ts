import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { FinishHandler } from "../../Model/StudySession";

// A word falling on the field
export interface FallingWord {
    card: VocabCard;
    // Text to type (diacritics, curly quotes… removed so it can be typed on a plain keyboard)
    text: string;
    x: number;
    y: number;
    speed: number;
    // Correctly typed part of this word (wrong letters are not recorded)
    input: string;
    // Hint when text is hidden: letters in each word are scrambled (spaces kept)
    scramble: string;
    // Word block: small image (if any) above, text below
    el: HTMLElement;
    // Text line to type (aim frame, the caret lives here)
    textEl: HTMLElement;
    charEls: HTMLElement[];
}

export type ShooterSettingKey = "lives" | "showWord";

// Shooter mode options, remembered between games
export interface ShooterSettings {
    // When off, missed words are still recorded for review but no life is lost, so you never lose
    lives: boolean;
    // When off, only the image + scrambled letter hint are shown
    showWord: boolean;
    save: (key: ShooterSettingKey, on: boolean) => void;
    // Speed multiplier of falling and spawning words
    speed: number;
    saveSpeed: (speed: number) => void;
}

export interface ShooterGameOptions {
    // Out of words or lives: word count of the game and the missed words
    onFinish: FinishHandler;
    // Shot down a word (used to read it aloud if enabled)
    onClear: (card: VocabCard) => void;
    // Card image path, shown small above the falling word
    imageUrl: (card: VocabCard) => string | null;
    settings: ShooterSettings;
}

export interface Point {
    x: number;
    y: number;
}
