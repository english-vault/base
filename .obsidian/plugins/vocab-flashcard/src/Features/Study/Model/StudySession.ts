import { VocabCard } from "../../Vocab/Model/VocabCard";

// Shortcuts of the current screen
export type KeyHandler = (key: string) => void;

// A mode that handles the keyboard itself (Typing, Check, Shooter, Match); needs cleanup when switching modes
export interface StudySession {
    destroy(): void;
    // Return focus to the typing input (used when the mode picker closes)
    focus(): void;
    // Handle Esc; return true when the screen used it so the modal does not react
    handleEscape?(): boolean;
}

// Finished a round: total words and the wrong ones
export type FinishHandler = (total: number, wrong: VocabCard[]) => void;

// "Mở rộng" option: study the whole folder instead of just the open note
export interface FolderScope {
    // Folder prefilled when Mở rộng is on (the note's folder); "" is the whole vault
    folder: string;
    // Load cards in the folder, including subfolders; null if the folder does not exist
    load: (folder: string) => Promise<VocabCard[] | null>;
}

// A quiz question
export interface Question {
    card: VocabCard;
    // true: show word → pick meaning; false: show meaning → pick word
    askWord: boolean;
    options: VocabCard[];
}
