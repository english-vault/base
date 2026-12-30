import { setIcon } from "obsidian";

// Duration of the menu collapse animation before removing it from the DOM
const MENU_CLOSE_ANIMATION_MS = 120;

// Render the menu button content: icon + label + chevron
export function renderPickerButton(button: HTMLElement, icon: string, label: string): void {
    button.empty();
    setIcon(button.createSpan("vf-mode-button-icon"), icon);
    button.createSpan({
        cls: "vf-mode-button-label",
        text: label,
    });
    setIcon(button.createSpan("vf-mode-button-chevron"), "chevron-down");
}

// One row in the menu; the active row has a check mark
export function createMenuItem(menu: HTMLElement, icon: string, label: string, isActive: boolean): HTMLElement {
    const item = menu.createDiv({
        cls: "vf-mode-item",
    });
    item.toggleClass("is-active", isActive);
    setIcon(item.createSpan("vf-mode-item-icon"), icon);
    item.createSpan({
        cls: "vf-mode-item-label",
        text: label,
    });
    if (isActive) {
        setIcon(item.createSpan("vf-mode-item-check"), "check");
    }
    return item;
}

// Play the collapse animation, then remove the menu from the DOM
export function removeMenuAnimated(menu: HTMLElement): void {
    menu.addClass("is-closing");
    window.setTimeout(() => menu.remove(), MENU_CLOSE_ANIMATION_MS);
}
