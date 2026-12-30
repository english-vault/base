import { VOCAB_CALLOUT_SELECTOR } from "../Constants/AppConstants";

// Animation

// Remove the class, force a reflow, then add the class back so the CSS animation restarts from the beginning
export function restartAnimation(el: HTMLElement, cls: string): void {
    el.removeClass(cls);
    void el.offsetWidth;
    el.addClass(cls);
}

// Rendered vocab cards

// The `> [!vocab]` cards inside the just-rendered element (including when the element itself is a card)
export function findVocabCallouts(el: HTMLElement): HTMLElement[] {
    if (el.matches(VOCAB_CALLOUT_SELECTOR)) {
        return [el];
    }
    return Array.from(el.querySelectorAll<HTMLElement>(VOCAB_CALLOUT_SELECTOR));
}

// Hidden input of the typing modes

// Hidden input that receives keys for the typing modes
export function createTypingInput(parent: HTMLElement): HTMLInputElement {
    return parent.createEl("input", {
        cls: "vf-type-input",
        // type=password makes the OS disable the Vietnamese input method in this field
        type: "password",
        attr: {
            autocomplete: "off",
            autocapitalize: "off",
            spellcheck: "false",
        },
    });
}

// Always keep focus in the typing input: clicking elsewhere refocuses it automatically.
// Do not refocus once stopped, once the input is removed from the DOM, or when clicking an element matching `ignoreSelector`.
export function keepInputFocused(
    input: HTMLInputElement,
    getInput: () => HTMLInputElement,
    isStopped: () => boolean,
    ignoreSelector: string,
): void {
    input.addEventListener("blur", () => {
        window.setTimeout(() => {
            const current = getInput();
            const active = document.activeElement;
            if (isStopped() || !current.isConnected || active?.closest(ignoreSelector)) {
                return;
            }
            current.focus();
        });
    });
}

// Mouse clicks inside the play area must not take focus away from the typing input.
// `allowLinks`: still allow clicking links (e.g. links in the meaning).
export function focusInputOnMouseDown(area: HTMLElement, getInput: () => HTMLInputElement, allowLinks: boolean): void {
    area.addEventListener("mousedown", (evt) => {
        const isLink = allowLinks && !!(evt.target as HTMLElement).closest("a");
        if (!isLink) {
            evt.preventDefault();
        }
        getInput().focus();
    });
}
