import { Mode, MODES, ModeInfo } from "../Model/StudyMode";
import { createMenuItem, removeMenuAnimated, renderPickerButton } from "../../../Common/Ui/DropdownMenu";

export interface ModePickerOptions {
    // Current mode
    getActiveMode: () => Mode;
    // Pick a mode different from the current one
    onSelect: (mode: Mode) => void;
    // Menu just closed (to return focus to the typing input)
    onClosed: () => void;
}

export class ModePickerView {
    private readonly pickerEl: HTMLElement;
    private readonly buttonEl: HTMLElement;
    private menuEl: HTMLElement | null = null;

    private readonly onOutsideClick = (evt: MouseEvent): void => {
        if (!this.pickerEl.contains(evt.target as Node)) {
            this.close();
        }
    };

    constructor(
        parent: HTMLElement,
        private readonly options: ModePickerOptions,
    ) {
        this.pickerEl = parent.createDiv("vf-mode-picker");
        this.buttonEl = this.pickerEl.createEl("button", {
            cls: "vf-mode-button",
        });
        this.buttonEl.onclick = () => this.toggle();
    }

    get isOpen(): boolean {
        return this.menuEl !== null;
    }

    // Redraw the button for the current mode
    showMode(mode: Mode): void {
        renderPickerButton(this.buttonEl, MODES[mode].icon, MODES[mode].label);
    }

    close(): void {
        const menu = this.menuEl;
        if (!menu) {
            return;
        }
        this.menuEl = null;
        this.buttonEl.removeClass("is-open");
        document.removeEventListener("mousedown", this.onOutsideClick, true);
        removeMenuAnimated(menu);
        this.options.onClosed();
    }

    // Remove global listeners when the modal closes
    destroy(): void {
        document.removeEventListener("mousedown", this.onOutsideClick, true);
    }

    // Internals

    private toggle(): void {
        if (this.menuEl) {
            this.close();
        } else {
            this.open();
        }
    }

    private open(): void {
        const menu = this.pickerEl.createDiv("vf-mode-menu");
        this.menuEl = menu;
        this.buttonEl.addClass("is-open");
        // Do not let the menu take focus, so the typing input keeps its caret
        menu.addEventListener("mousedown", (evt) => evt.preventDefault());

        const activeMode = this.options.getActiveMode();
        for (const [mode, info] of Object.entries(MODES) as [Mode, ModeInfo][]) {
            const item = createMenuItem(menu, info.icon, info.label, mode === activeMode);
            item.onclick = () => {
                this.close();
                if (mode !== this.options.getActiveMode()) {
                    this.options.onSelect(mode);
                }
            };
        }
        document.addEventListener("mousedown", this.onOutsideClick, true);
    }
}
