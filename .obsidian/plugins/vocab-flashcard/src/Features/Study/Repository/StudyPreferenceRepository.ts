import { App } from "obsidian";
import { SHOOTER_SPEED_DEFAULT, SHOOTER_SPEED_MAX, SHOOTER_SPEED_MIN } from "../Modes/Shooter/ShooterConstants";

const AUTO_SPEAK_KEY = "vocab-flashcard-auto-speak";

// Shooter: lives on/off, text shown/hidden (both on by default)
const SHOOTER_KEYS = {
    lives: "vocab-flashcard-shooter-lives",
    showWord: "vocab-flashcard-shooter-show-word",
};

export type ShooterSettingKey = keyof typeof SHOOTER_KEYS;

// Shooter speed multiplier (×1.8 by default)
const SHOOTER_SPEED_KEY = "vocab-flashcard-shooter-speed";

export class StudyPreferenceRepository {
    constructor(private readonly app: App) {}

    // Tự đọc (off by default)

    isAutoSpeak(): boolean {
        return this.app.loadLocalStorage(AUTO_SPEAK_KEY) === true;
    }

    saveAutoSpeak(on: boolean): void {
        this.app.saveLocalStorage(AUTO_SPEAK_KEY, on);
    }

    // Shooter (on by default)

    isShooterSettingOn(key: ShooterSettingKey): boolean {
        return this.app.loadLocalStorage(SHOOTER_KEYS[key]) !== false;
    }

    saveShooterSetting(key: ShooterSettingKey, on: boolean): void {
        this.app.saveLocalStorage(SHOOTER_KEYS[key], on);
    }

    getShooterSpeed(): number {
        const saved = this.app.loadLocalStorage(SHOOTER_SPEED_KEY);
        if (typeof saved === "number" && saved >= SHOOTER_SPEED_MIN && saved <= SHOOTER_SPEED_MAX) {
            return saved;
        }
        return SHOOTER_SPEED_DEFAULT;
    }

    saveShooterSpeed(speed: number): void {
        this.app.saveLocalStorage(SHOOTER_SPEED_KEY, speed);
    }
}
