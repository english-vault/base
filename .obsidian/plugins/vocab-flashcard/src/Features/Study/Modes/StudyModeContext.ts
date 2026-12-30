import { VocabCard } from "../../Vocab/Model/VocabCard";
import { Mode } from "../Model/StudyMode";
import { KeyHandler } from "../Model/StudySession";
import { CardRenderer } from "../View/CardRenderer";

export interface ResultRequest {
    total: number;
    wrong: VocabCard[];
    mode: Mode;
    retryWrong: () => void;
    retryWrongLabel: string;
}

export interface StudyModeContext {
    readonly bodyEl: HTMLElement;
    readonly renderer: CardRenderer;
    // Shortcuts of the current screen; null = no key handling
    setKeyHandler(handler: KeyHandler | null): void;
    isAutoSpeak(): boolean;
    // Current study set (used for distractors)
    getCards(): VocabCard[];
    switchMode(mode: Mode): void;
    showResults(request: ResultRequest): void;
    // Stop timing study
    endTracking(): void;
}
