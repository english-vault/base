import { setIcon } from "obsidian";

const SPARK_COUNT = 10;
const BOOM_DURATION_MS = 650;
const MEANING_TIP_DURATION_MS = 2200;
// Min margin between the meaning bubble and the field edge
const MEANING_TIP_MARGIN = 12;

// A small effect at (x, y), removed automatically when done
export function popEffect(
    field: HTMLElement,
    cls: string,
    x: number,
    y: number,
    duration: number,
    frames: Keyframe[],
): void {
    if (!field.isConnected) {
        return;
    }
    const el = field.createDiv(cls);
    el.style.left = `${x}px`;
    el.style.top = `${y}px`;
    el.animate(frames, {
        duration,
        easing: "ease-out",
        fill: "forwards",
    }).onfinish = () => el.remove();
}

// Explosion: sparks flying in every direction
export function renderExplosion(field: HTMLElement, x: number, y: number): void {
    const boom = field.createDiv("vf-shoot-boom");
    boom.style.left = `${x}px`;
    boom.style.top = `${y}px`;
    for (let i = 0; i < SPARK_COUNT; i++) {
        const angle = (i / SPARK_COUNT) * Math.PI * 2 + Math.random() * 0.4;
        const distance = 34 + Math.random() * 26;
        const spark = boom.createSpan("vf-shoot-spark");
        spark.style.setProperty("--dx", `${Math.cos(angle) * distance}px`);
        spark.style.setProperty("--dy", `${Math.sin(angle) * distance}px`);
    }
    window.setTimeout(() => boom.remove(), BOOM_DURATION_MS);
}

// After exploding, show the meaning right there, kept inside the field edges
export function showMeaningTip(field: HTMLElement, text: string, x: number, y: number): void {
    const tip = field.createDiv({
        cls: "vf-shoot-meaning",
        text,
    });
    const half = Math.min(tip.offsetWidth / 2, field.clientWidth / 2 - MEANING_TIP_MARGIN);
    const left = Math.min(Math.max(x, half + MEANING_TIP_MARGIN), field.clientWidth - half - MEANING_TIP_MARGIN);
    tip.style.left = `${left}px`;
    tip.style.top = `${Math.max(y, 24)}px`;
    window.setTimeout(() => tip.remove(), MEANING_TIP_DURATION_MS);
}

// Small switch-style toggle, icon only (label shown on hover)
export function renderToggle(button: HTMLElement, on: boolean, iconOn: string, iconOff: string, label: string): void {
    button.empty();
    button.toggleClass("is-on", on);
    button.setAttr("aria-pressed", String(on));

    let state = "đang tắt";
    let icon = iconOff;
    if (on) {
        state = "đang bật";
        icon = iconOn;
    }
    button.setAttr("aria-label", `${label}: ${state}`);
    setIcon(button.createSpan("vf-autospeak-icon"), icon);
    button.createSpan("vf-autospeak-switch");
}
