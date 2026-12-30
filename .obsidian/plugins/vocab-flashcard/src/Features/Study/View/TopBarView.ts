import { setIcon } from "obsidian";
import { Mode } from "../Model/StudyMode";
import { AUTO_SPEAK_MODES, SHORTCUTS } from "../Constants/StudyConstants";
import { ModePickerOptions, ModePickerView } from "./ModePickerView";

export interface TopBarOptions extends ModePickerOptions {
    // "Tự đọc" state when the modal opens
    autoSpeak: boolean;
    // Clicked the "Tự đọc" button
    onAutoSpeakChange: (on: boolean) => void;
}

export class TopBarView {
    private readonly topBarEl: HTMLElement;
    private readonly modePicker: ModePickerView;
    // Toggle auto-reading words (Typing, Quiz); off by default, remembers the last choice
    private readonly autoSpeakEl: HTMLElement;
    private readonly shortcutsEl: HTMLElement;
    private autoSpeakOn: boolean;

    constructor(
        parent: HTMLElement,
        private readonly options: TopBarOptions,
    ) {
        this.topBarEl = parent.createDiv("vf-topbar");
        this.modePicker = new ModePickerView(this.topBarEl, options);

        this.autoSpeakOn = options.autoSpeak;
        this.autoSpeakEl = this.topBarEl.createEl("button", {
            cls: "vf-autospeak",
        });
        // Do not take focus away from the typing input
        this.autoSpeakEl.addEventListener("mousedown", (evt) => evt.preventDefault());
        this.autoSpeakEl.onclick = () => this.toggleAutoSpeak();
        this.renderAutoSpeak();

        this.shortcutsEl = this.topBarEl.createDiv("vf-shortcuts");
    }

    // State

    get isAutoSpeak(): boolean {
        return this.autoSpeakOn;
    }

    get isMenuOpen(): boolean {
        return this.modePicker.isOpen;
    }

    closeMenu(): void {
        this.modePicker.close();
    }

    destroy(): void {
        this.modePicker.destroy();
    }

    // Display

    // Mode picker screen: hide the mode menu and shortcut hints, only reserve space for the X button
    showHome(): void {
        this.topBarEl.addClass("is-home");
    }

    showMode(mode: Mode): void {
        this.topBarEl.removeClass("is-home");
        this.modePicker.showMode(mode);
        this.autoSpeakEl.toggle(AUTO_SPEAK_MODES.includes(mode));
        this.renderShortcuts(mode);
    }

    private renderShortcuts(mode: Mode): void {
        this.shortcutsEl.empty();
        for (const [key, label] of SHORTCUTS[mode]) {
            const item = this.shortcutsEl.createSpan("vf-shortcut");
            item.createEl("kbd", {
                text: key,
            });
            item.appendText(label);
        }
    }

    // Auto-read

    private toggleAutoSpeak(): void {
        this.autoSpeakOn = !this.autoSpeakOn;
        this.options.onAutoSpeakChange(this.autoSpeakOn);
        this.renderAutoSpeak();
    }

    private renderAutoSpeak(): void {
        const button = this.autoSpeakEl;
        const on = this.autoSpeakOn;
        button.empty();
        button.toggleClass("is-on", on);
        button.setAttr("aria-pressed", String(on));

        let ariaLabel = "Bấm để tự đọc từ";
        let icon = "volume-x";
        if (on) {
            ariaLabel = "Đang tự đọc từ, bấm để tắt";
            icon = "volume-2";
        }
        button.setAttr("aria-label", ariaLabel);
        setIcon(button.createSpan("vf-autospeak-icon"), icon);
        button.createSpan({
            cls: "vf-autospeak-label",
            text: "Tự đọc",
        });
        button.createSpan("vf-autospeak-switch");
    }
}
