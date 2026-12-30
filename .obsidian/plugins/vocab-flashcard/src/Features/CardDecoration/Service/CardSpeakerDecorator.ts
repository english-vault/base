import { setIcon } from "obsidian";
import { speak } from "../../Pronunciation/Service/SpeechService";

const SPEAKER_CLASS = "vf-card-speak";

export function addCardSpeaker(callout: HTMLElement): void {
    const title = callout.querySelector<HTMLElement>(":scope > .callout-title .callout-title-inner");
    if (!title || callout.querySelector(`:scope > .${SPEAKER_CLASS}`)) {
        return;
    }

    const word = extractTitleWord(title);
    if (!word) {
        return;
    }

    const button = callout.createEl("button", {
        cls: `${SPEAKER_CLASS} clickable-icon`,
        attr: {
            "aria-label": `Nghe "${word}"`,
            type: "button",
        },
    });
    setIcon(button, "volume-2");

    // Live Preview: block mousedown so clicking the button does not switch the callout into edit mode
    button.addEventListener("mousedown", (evt) => {
        evt.preventDefault();
        evt.stopPropagation();
    });
    button.addEventListener("click", (evt) => {
        evt.preventDefault();
        evt.stopPropagation();
        speak(word);
    });
}

// English text of the heading, without the <rt> reading
function extractTitleWord(title: HTMLElement): string {
    const clone = title.cloneNode(true) as HTMLElement;
    clone.querySelectorAll(`rt, rp, .${SPEAKER_CLASS}`).forEach((node) => node.remove());
    return (clone.textContent ?? "").replace(/\s+/g, " ").trim();
}
