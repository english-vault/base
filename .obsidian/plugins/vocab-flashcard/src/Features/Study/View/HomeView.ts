import { setIcon } from "obsidian";
import { Mode, MODES } from "../Model/StudyMode";
import { EXTEND_INPUT_DEBOUNCE_MS } from "../Constants/StudyConstants";

export interface ExtendPanelOptions {
    isOn: boolean;
    path: string;
    // Check / uncheck the "Mở rộng" box
    onToggle: (on: boolean) => void;
    // Type the folder path
    onPathChange: (path: string) => void;
    // Reload the card set for the current state (the controller calls it once after rendering)
    onApply: () => void;
}

export interface HomeViewOptions {
    modes: Mode[];
    onPick: (mode: Mode) => void;
    // If absent, the "Mở rộng" box is not shown
    extend: ExtendPanelOptions | null;
}

export interface HomeViewElements {
    countEl: HTMLElement;
    gridEl: HTMLElement;
}

export function renderHome(parent: HTMLElement, options: HomeViewOptions): HomeViewElements {
    const home = parent.createDiv("vf-home vf-enter");
    home.createDiv({
        cls: "vf-home-title",
        text: "Chọn chế độ học",
    });
    const countEl = home.createDiv("vf-home-subtitle");

    const gridEl = home.createDiv("vf-home-grid");
    options.modes.forEach((mode, i) => {
        renderModeItem(gridEl, mode, i + 1).onclick = () => options.onPick(mode);
    });

    if (options.extend) {
        renderExtendPanel(home, options.extend);
    }

    return {
        countEl,
        gridEl,
    };
}

function renderModeItem(grid: HTMLElement, mode: Mode, shortcut: number): HTMLElement {
    const { label, icon, desc } = MODES[mode];
    const item = grid.createDiv("vf-home-item");
    const head = item.createDiv("vf-home-item-head");
    setIcon(head.createSpan("vf-home-item-icon"), icon);
    head.createEl("kbd", {
        text: String(shortcut),
    });
    item.createDiv({
        cls: "vf-home-item-label",
        text: label,
    });
    item.createDiv({
        cls: "vf-home-item-desc",
        text: desc,
    });
    return item;
}

// "Mở rộng" box at the bottom of the mode picker: when checked, study the whole folder at the path
function renderExtendPanel(home: HTMLElement, options: ExtendPanelOptions): void {
    const box = home.createDiv("vf-extend");
    const toggle = box.createEl("label", {
        cls: "vf-extend-toggle",
    });
    const checkbox = toggle.createEl("input", {
        type: "checkbox",
    });
    checkbox.checked = options.isOn;
    toggle.createSpan({
        cls: "vf-extend-label",
        text: "Mở rộng",
    });
    toggle.createSpan({
        cls: "vf-extend-sub",
        text: "học cả thư mục thay vì chỉ note này",
    });

    const field = box.createDiv("vf-extend-field");
    field.toggle(options.isOn);
    const row = field.createDiv("vf-extend-row");
    setIcon(row.createSpan("vf-extend-icon"), "folder-open");
    const input = row.createEl("input", {
        type: "text",
        cls: "vf-extend-path",
        attr: {
            spellcheck: "false",
            placeholder: "(cả vault)",
        },
    });
    input.value = options.path;

    checkbox.onchange = () => {
        const on = checkbox.checked;
        options.onToggle(on);
        field.toggle(on);
        if (on) {
            input.focus();
        }
        options.onApply();
    };

    let timer: number | null = null;
    input.addEventListener("input", () => {
        options.onPathChange(input.value);
        if (timer !== null) {
            window.clearTimeout(timer);
        }
        timer = window.setTimeout(() => options.onApply(), EXTEND_INPUT_DEBOUNCE_MS);
    });
}
