import { setIcon } from "obsidian";
import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { StudySession } from "../../Model/StudySession";
import { FallingWord, Point, ShooterGameOptions, ShooterSettingKey } from "./ShooterModel";
import { hintText, scrambleWords } from "./ShooterTextService";
import { playExplosion, playShot } from "./ShooterSound";
import { popEffect, renderExplosion, renderToggle, showMeaningTip } from "./ShooterEffects";
import { SHOOTER_SPEED_MAX, SHOOTER_SPEED_MIN, SHOOTER_SPEED_STEP } from "./ShooterConstants";
import { SHOOTER_SHIP_SVG } from "../../../../Common/Constants/Icons";
import { MODE_PICKER_SELECTOR } from "../../../../Common/Constants/AppConstants";
import { shuffle } from "../../../../Common/Utils/ArrayUtils";
import { toShooterText } from "../../../../Common/Utils/TextUtils";
import {
    createTypingInput,
    focusInputOnMouseDown,
    keepInputFocused,
    restartAnimation,
} from "../../../../Common/Utils/DomUtils";

// Game settings

const LIVES = 6;
// Max words falling at once
const MAX_ON_FIELD = 4;
// Words too long to fit the field are skipped
const MAX_LEN = 30;
const SHIP_BOTTOM = 34;
// Distance from the plane's nose to its center (bullets fire from the nose)
const SHIP_NOSE = 24;
// Distance from the bottom of the field to the danger line
const DANGER_GAP = 72;
// Bullet trail length (px), matching the width of .vf-shoot-bullet
const BULLET_LEN = 32;
// Min spacing between falling words (px): horizontal and vertical
const GAP_X = 56;
const GAP_Y = 110;
// Side margins of the field when choosing where to drop a word
const FIELD_PADDING = 16;
const SPAWN_TRIES = 16;
// rAF stops when the tab is hidden; on return it must not jump ahead, so each step is capped at 50ms
const MAX_FRAME_SECONDS = 0.05;
const FIRST_SPAWN_SECONDS = 0.6;
// No free spot yet: wait a bit and retry
const RETRY_SPAWN_SECONDS = 0.4;
const POINTS_PER_LETTER = 10;

// Typing the first letter locks onto the lowest word starting with that letter; Backspace drops the target.
// After exploding, the word's meaning appears right there. A word touching the bottom line costs 1 life.
export class ShooterGame implements StudySession {
    private queue: VocabCard[] = [];
    private total = 0;
    private active: FallingWord[] = [];
    private target: FallingWord | null = null;
    private missed: VocabCard[] = [];
    private cleared = 0;
    private score = 0;
    private lives = LIVES;
    private frame: number | null = null;
    private lastTime = 0;
    private spawnIn = 0;
    private over = false;

    private wrapEl!: HTMLElement;
    private fieldEl!: HTMLElement;
    private shipEl!: HTMLElement;
    // Typing caret, inside the targeted word
    private caretEl!: HTMLElement;
    private inputEl!: HTMLInputElement;
    private scoreEl!: HTMLElement;
    private livesEl!: HTMLElement;
    private progressEl!: HTMLElement;
    private livesToggleEl!: HTMLElement;
    private wordToggleEl!: HTMLElement;
    private speedSliderEl!: HTMLInputElement;
    private speedValueEl!: HTMLElement;

    constructor(
        private readonly root: HTMLElement,
        private readonly cards: VocabCard[],
        private readonly options: ShooterGameOptions,
    ) {}

    private get settings() {
        return this.options.settings;
    }

    // Lifecycle

    start(): void {
        this.queue = shuffle(this.cards.filter((card) => toShooterText(card.word).length <= MAX_LEN));
        if (!this.queue.length) {
            this.queue = shuffle(this.cards);
        }
        this.total = this.queue.length;
        this.render();
        this.spawnIn = FIRST_SPAWN_SECONDS;
        this.lastTime = performance.now();
        this.frame = requestAnimationFrame(this.loop);
    }

    destroy(): void {
        this.over = true;
        if (this.frame !== null) {
            cancelAnimationFrame(this.frame);
        }
        this.frame = null;
    }

    focus(): void {
        if (!this.over) {
            this.inputEl?.focus();
        }
    }

    // UI

    private render(): void {
        this.root.empty();
        this.wrapEl = this.root.createDiv("vf-shoot vf-enter");

        this.renderHud();

        this.fieldEl = this.wrapEl.createDiv("vf-shoot-field");
        this.fieldEl.createDiv("vf-shoot-danger").style.bottom = `${DANGER_GAP}px`;
        this.caretEl = createDiv("vf-shoot-caret");
        this.shipEl = this.fieldEl.createDiv("vf-shoot-ship");
        this.shipEl.innerHTML = SHOOTER_SHIP_SVG;

        this.renderInput();

        this.updateHud();
        requestAnimationFrame(() => this.inputEl.focus());
    }

    private renderHud(): void {
        const hud = this.wrapEl.createDiv("vf-shoot-hud");
        this.scoreEl = hud.createDiv("vf-shoot-score");
        this.livesEl = hud.createDiv("vf-shoot-lives");

        const right = hud.createDiv("vf-shoot-hud-right");
        this.renderSpeedPicker(right);
        this.wordToggleEl = right.createEl("button", {
            cls: "vf-autospeak vf-shoot-toggle",
        });
        this.wordToggleEl.onclick = () => this.toggleSetting("showWord");
        this.livesToggleEl = right.createEl("button", {
            cls: "vf-autospeak vf-shoot-toggle",
        });
        this.livesToggleEl.onclick = () => this.toggleSetting("lives");
        this.progressEl = right.createDiv("vf-shoot-progress");
    }

    // Speed slider: "Speed" label + slider + current multiplier
    private renderSpeedPicker(container: HTMLElement): void {
        const picker = container.createDiv({
            cls: "vf-shoot-speed",
            attr: {
                "aria-label": "Tốc độ",
            },
        });
        picker.createSpan({
            cls: "vf-shoot-speed-label",
            text: "Speed",
        });

        this.speedSliderEl = picker.createEl("input", {
            cls: "slider vf-shoot-speed-slider",
            type: "range",
            attr: {
                min: String(SHOOTER_SPEED_MIN),
                max: String(SHOOTER_SPEED_MAX),
                step: String(SHOOTER_SPEED_STEP),
                "aria-label": "Tốc độ",
            },
        });
        this.speedSliderEl.value = String(this.settings.speed);
        this.speedValueEl = picker.createSpan("vf-shoot-speed-value");

        // The play area blocks mousedown to keep focus in the typing input; let the slider receive it so it can be dragged
        this.speedSliderEl.addEventListener("mousedown", (evt) => evt.stopPropagation());
        // Dragging changes the speed live; releasing saves it and returns focus to the typing input
        this.speedSliderEl.addEventListener("input", () => {
            this.settings.speed = Number(this.speedSliderEl.value);
            this.updateHud();
        });
        this.speedSliderEl.addEventListener("change", () => {
            this.settings.saveSpeed(this.settings.speed);
            this.inputEl.focus();
        });
    }

    private renderInput(): void {
        this.inputEl = createTypingInput(this.wrapEl);
        this.inputEl.addEventListener("keydown", (evt) => this.onKey(evt));
        // Virtual keyboards (mobile) send keydown without the letter: read it from the input then clear it
        this.inputEl.addEventListener("input", () => {
            const text = this.inputEl.value;
            this.inputEl.value = "";
            if (this.over) {
                return;
            }
            for (const ch of text) {
                this.handleChar(ch);
            }
        });
        keepInputFocused(
            this.inputEl,
            () => this.inputEl,
            () => this.over,
            `${MODE_PICKER_SELECTOR}, .vf-autospeak, .vf-shoot-speed`,
        );
        focusInputOnMouseDown(this.wrapEl, () => this.inputEl, false);
    }

    private toggleSetting(key: ShooterSettingKey): void {
        this.settings[key] = !this.settings[key];
        this.settings.save(key, this.settings[key]);
        if (key === "showWord") {
            this.active.forEach((word) => this.paintWord(word));
        }
        this.updateHud();
        this.inputEl.focus();
    }

    private get speedFactor(): number {
        return this.settings.speed;
    }

    private updateHud(): void {
        this.scoreEl.setText(`${this.score} điểm`);

        const livesOn = this.settings.lives;
        this.livesEl.empty();
        for (let i = 0; i < LIVES; i++) {
            let cls = "";
            if (i < this.lives) {
                cls = "is-on";
            }
            setIcon(
                this.livesEl.createSpan({
                    cls,
                }),
                "heart",
            );
        }
        // With lives off, hide the hearts but keep their space so the top bar does not shift
        this.livesEl.toggleClass("is-hidden", !livesOn);

        renderToggle(
            this.wordToggleEl,
            this.settings.showWord,
            "eye",
            "eye-off",
            "Hiện chữ (tắt: chỉ ảnh + chữ cái bị đảo)",
        );
        renderToggle(this.livesToggleEl, livesOn, "heart", "heart-off", "Tính mạng");
        this.speedValueEl.setText(`×${this.settings.speed.toFixed(1)}`);
        // Obsidian's slider fills the track up to the thumb from this ratio (0–1)
        const ratio = (this.settings.speed - SHOOTER_SPEED_MIN) / (SHOOTER_SPEED_MAX - SHOOTER_SPEED_MIN);
        this.speedSliderEl.style.setProperty("--slider-fill-ratio", String(ratio));
        this.progressEl.setText(`${this.cleared + this.missed.length} / ${this.total}`);
    }

    // Game loop

    private loop = (now: number): void => {
        const dt = Math.min((now - this.lastTime) / 1000, MAX_FRAME_SECONDS);
        this.lastTime = now;
        if (this.over) {
            return;
        }

        this.spawnIn -= dt;
        if (this.spawnIn <= 0 && this.queue.length && this.active.length < MAX_ON_FIELD) {
            // The more words shot, the faster new words spawn; no free spot yet: wait a bit and retry
            if (this.spawn()) {
                this.spawnIn = Math.max(3, 5.5 - this.cleared * 0.06) / this.speedFactor;
            } else {
                this.spawnIn = RETRY_SPAWN_SECONDS;
            }
        }

        const danger = this.fieldEl.clientHeight - DANGER_GAP;
        const factor = this.speedFactor;
        for (const word of [...this.active]) {
            word.y += word.speed * factor * dt;
            word.el.style.transform = `translate(${word.x}px, ${word.y}px)`;
            if (word.y + word.el.offsetHeight >= danger) {
                this.miss(word);
            }
            // Stop immediately on the last life, without deducting for other words hitting the bottom at the same time
            if (this.over) {
                return;
            }
        }

        if (!this.over && !this.queue.length && !this.active.length) {
            this.finish();
            return;
        }
        this.frame = requestAnimationFrame(this.loop);
    };

    // Drop a new word from the top; returns false if there is no free spot (the word is kept for next time)
    private spawn(): boolean {
        const card = this.queue.shift()!;
        const text = toShooterText(card.word);

        const el = this.fieldEl.createDiv("vf-shoot-word");
        const url = this.options.imageUrl(card);
        if (url) {
            el.createEl("img", {
                cls: "vf-shoot-image",
                attr: {
                    src: url,
                    alt: "",
                },
            });
        }
        const textEl = el.createDiv("vf-shoot-text");
        const charEls = [...text].map((ch) =>
            textEl.createSpan({
                cls: "vf-shoot-char",
                text: ch,
            }),
        );

        const width = el.offsetWidth;
        const height = el.offsetHeight;
        const x = this.findFreeX(width, height);
        if (x === null) {
            el.remove();
            this.queue.unshift(card);
            return false;
        }

        const word: FallingWord = {
            card,
            text,
            x,
            // Appear fully inside the field so the image is visible right away
            y: 0,
            // Falls slowly at first, speeding up with the number of words shot (px/second)
            speed: Math.min(18 + this.cleared * 0.8, 45),
            input: "",
            scramble: scrambleWords(text),
            el,
            textEl,
            charEls,
        };
        this.paintWord(word);
        el.style.transform = `translate(${word.x}px, ${word.y}px)`;
        this.active.push(word);
        return true;
    }

    // Do not drop near other words: keep GAP_X horizontally, and older words must fall far enough (GAP_Y) before sharing a column
    private findFreeX(width: number, height: number): number | null {
        const fieldWidth = this.fieldEl.clientWidth;
        const isFree = (x: number): boolean =>
            this.active.every(
                (word) =>
                    x + width + GAP_X <= word.x || x >= word.x + word.el.offsetWidth + GAP_X || word.y > height + GAP_Y,
            );

        for (let tries = 0; tries < SPAWN_TRIES; tries++) {
            const pick = FIELD_PADDING + Math.random() * Math.max(0, fieldWidth - width - FIELD_PADDING * 2);
            if (isFree(pick)) {
                return pick;
            }
        }
        return null;
    }

    // Key input

    private onKey(evt: KeyboardEvent): void {
        if (this.over || evt.isComposing || evt.keyCode === 229) {
            return;
        }
        if (evt.key === "Tab") {
            evt.preventDefault();
            this.nextTarget();
            return;
        }
        if (evt.key === "Backspace") {
            evt.preventDefault();
            // Like Typing mode: delete letter by letter; Alt/Ctrl/Cmd + Backspace deletes the whole word
            this.backspace(evt.altKey || evt.ctrlKey || evt.metaKey);
            return;
        }
        if (evt.metaKey || evt.ctrlKey || evt.altKey || evt.key.length !== 1) {
            return;
        }
        evt.preventDefault();
        this.handleChar(evt.key);
    }

    private handleChar(ch: string): void {
        const key = ch.toLowerCase();
        let word = this.target;
        if (!word) {
            // Lock onto the lowest (most dangerous) word starting with the typed letter
            const pick = this.active
                .filter((candidate) => candidate.text[0].toLowerCase() === key)
                .sort((a, b) => b.y - a.y)[0];
            if (!pick) {
                this.wrongKey();
                return;
            }
            this.setTarget(pick);
            word = pick;
        }

        // The caret only advances on the correct next letter; a wrong letter keeps it in place and the word flashes
        if (word.text[word.input.length]?.toLowerCase() !== key) {
            this.wrongKey();
            return;
        }
        word.input += word.text[word.input.length];
        this.paintWord(word);
        this.aimAndFire(word);
        if (word.input.toLowerCase() === word.text.toLowerCase()) {
            this.explode(word);
        }
    }

    private backspace(wholeWord: boolean): void {
        const word = this.target;
        if (!word) {
            return;
        }
        if (wholeWord) {
            word.input = "";
        } else {
            word.input = word.input.slice(0, -1);
        }
        this.paintWord(word);
        // Deleting everything drops the target; type another letter to pick another word
        if (!word.input) {
            this.setTarget(null);
        }
    }

    // Tab: drop the targeted word (clearing typed text) and move to the next one — from the lowest upward, wrapping around
    private nextTarget(): void {
        const order = [...this.active].sort((a, b) => b.y - a.y);
        if (!order.length) {
            return;
        }

        const current = this.target;
        let next = order[0];
        if (current) {
            next = order[(order.indexOf(current) + 1) % order.length];
            current.input = "";
            this.paintWord(current);
        }
        this.setTarget(next);
    }

    private setTarget(word: FallingWord | null): void {
        if (this.target && this.target !== word) {
            this.target.el.removeClass("is-target");
        }
        this.target = word;
        if (!word) {
            this.caretEl.detach();
            return;
        }

        word.el.addClass("is-target");
        word.textEl.appendChild(this.caretEl);
        // Switching to a new word places the caret immediately, without sliding from the old word
        this.caretEl.addClass("is-jump");
        this.placeCaret(word);
        void this.caretEl.offsetWidth;
        this.caretEl.removeClass("is-jump");
    }

    // Place the caret before the next letter (after the last letter once complete)
    private placeCaret(word: FallingWord): void {
        const i = word.input.length;
        const charEl = word.charEls[Math.min(i, word.charEls.length - 1)];
        let left: number;
        if (i < word.charEls.length) {
            left = charEl.offsetLeft;
        } else {
            left = charEl.offsetLeft + charEl.offsetWidth;
        }
        this.caretEl.style.left = `${left}px`;
        // While typing the caret stays still, restarting the blink animation
        restartAnimation(this.caretEl, "is-blinking");
    }

    // Redraw the text: the correctly typed part shows the real letters (orange).
    // With hidden text the untyped part is a scrambled hint: in the current word only unused letters remain, in scrambled order.
    private paintWord(word: FallingWord): void {
        let shown = word.text;
        if (!this.settings.showWord) {
            shown = hintText(word.text, word.scramble, word.input.length);
        }
        word.charEls.forEach((el, i) => {
            el.setText(shown[i]);
            el.toggleClass("is-typed", i < word.input.length);
        });
        word.textEl.toggleClass("is-scrambled", !this.settings.showWord);
        if (word === this.target) {
            this.placeCaret(word);
        }
    }

    private wrongKey(): void {
        restartAnimation(this.target?.textEl ?? this.shipEl, "is-wrong");
    }

    // Shoot, explode, miss

    // Aim at the text line, not the center of the whole block (there is an image above)
    private center(word: FallingWord): Point {
        return {
            x: word.x + word.textEl.offsetLeft + word.textEl.offsetWidth / 2,
            y: word.y + word.textEl.offsetTop + word.textEl.offsetHeight / 2,
        };
    }

    private aimAndFire(word: FallingWord): void {
        const shipX = this.fieldEl.clientWidth / 2;
        const shipY = this.fieldEl.clientHeight - SHIP_BOTTOM;
        const to = this.center(word);
        const angle = Math.atan2(to.x - shipX, shipY - to.y);
        this.shipEl.style.transform = `translateX(-50%) rotate(${(angle * 180) / Math.PI}deg)`;

        // Bullets fire from the plane's nose, in the aiming direction
        const nose = {
            x: shipX + Math.sin(angle) * SHIP_NOSE,
            y: shipY - Math.cos(angle) * SHIP_NOSE,
        };

        // Muzzle flash + slight plane recoil
        popEffect(this.fieldEl, "vf-shoot-flash", nose.x, nose.y, 140, [
            {
                transform: "translate(-50%, -50%) scale(0.4)",
                opacity: 1,
            },
            {
                transform: "translate(-50%, -50%) scale(1.3)",
                opacity: 0,
            },
        ]);
        this.shipEl.querySelector("svg")?.animate(
            [
                {
                    translate: "0 0",
                },
                {
                    translate: "0 4px",
                },
                {
                    translate: "0 0",
                },
            ],
            {
                duration: 120,
                easing: "ease-out",
            },
        );

        this.fireBullet(nose, to);
        playShot();
    }

    // Bullet trail: bright head, fading tail, rotated along the flight direction; the pivot is at the head so it follows the path
    private fireBullet(from: Point, to: Point): void {
        const dx = to.x - from.x;
        const dy = to.y - from.y;
        const distance = Math.hypot(dx, dy);
        const rotation = (Math.atan2(dy, dx) * 180) / Math.PI;
        const at = (x: number, y: number): string =>
            `translate(${x - BULLET_LEN}px, ${y - 1.5}px) rotate(${rotation}deg)`;

        const bullet = this.fieldEl.createDiv("vf-shoot-bullet");
        const flight = bullet.animate(
            [
                {
                    transform: at(from.x, from.y),
                },
                {
                    transform: at(to.x, to.y),
                },
            ],
            {
                duration: Math.max(90, distance / 2.6),
                easing: "cubic-bezier(0.25, 0.6, 0.45, 1)",
            },
        );
        flight.onfinish = () => {
            bullet.remove();
            // Bullet hits the text: a small ring flashes (the word may already have exploded, so use the aimed position)
            popEffect(this.fieldEl, "vf-shoot-impact", to.x, to.y, 260, [
                {
                    transform: "translate(-50%, -50%) scale(0.3)",
                    opacity: 0.9,
                },
                {
                    transform: "translate(-50%, -50%) scale(1.6)",
                    opacity: 0,
                },
            ]);
        };
    }

    private explode(word: FallingWord): void {
        // Measure the text position before removing the word from the field (once removed it measures 0)
        const { x, y } = this.center(word);
        this.removeWord(word, false);
        this.cleared++;
        this.score += POINTS_PER_LETTER * word.text.length;
        this.updateHud();
        this.options.onClear(word.card);

        renderExplosion(this.fieldEl, x, y);
        playExplosion();
        if (word.card.short) {
            showMeaningTip(this.fieldEl, word.card.short, x, y);
        }
    }

    private miss(word: FallingWord): void {
        if (this.over) {
            return;
        }
        this.removeWord(word, true);
        this.missed.push(word.card);
        // Without lives, a missed word is only recorded for review, no life lost
        if (this.settings.lives) {
            this.lives--;
        }
        this.updateHud();
        restartAnimation(this.fieldEl, "is-hit");
        if (this.settings.lives && this.lives <= 0) {
            this.finish();
        }
    }

    private removeWord(word: FallingWord, missed: boolean): void {
        this.active.splice(this.active.indexOf(word), 1);
        if (this.target === word) {
            this.setTarget(null);
        }
        if (missed) {
            word.el.addClass("is-missed");
            window.setTimeout(() => word.el.remove(), 400);
        } else {
            word.el.remove();
        }
    }

    private finish(): void {
        if (this.over) {
            return;
        }
        this.destroy();
        // Out of lives: words still on the field and not yet dropped also count as missed
        const missed = [...this.missed, ...this.active.map((word) => word.card), ...this.queue];
        let delay = 300;
        if (this.lives <= 0) {
            delay = 600;
        }
        window.setTimeout(() => this.options.onFinish(this.total, missed), delay);
    }
}
