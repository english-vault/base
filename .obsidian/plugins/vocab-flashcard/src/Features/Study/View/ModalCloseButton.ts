import { setIcon } from "obsidian";

// Replace the original button with a clone (cloneNode does not copy Obsidian's listeners) and attach
// our own listener, keeping the same position and look.
export function replaceCloseButton(modalEl: HTMLElement, onClick: () => void): void {
    // Obsidian 1.14+ names the button .modal-header-button, older versions .modal-close-button
    const native = modalEl.querySelector<HTMLElement>(":scope > .modal-header-button, :scope > .modal-close-button");
    if (native) {
        const button = native.cloneNode(true) as HTMLElement;
        native.replaceWith(button);
        button.addEventListener("click", onClick);
        return;
    }

    // Fallback when Obsidian has no native X button
    const button = modalEl.createDiv({
        cls: "vf-close clickable-icon",
        attr: {
            "aria-label": "Đóng",
        },
    });
    setIcon(button, "x");
    button.addEventListener("click", onClick);
}
