// Caret smoothing time constant: larger drifts slower (≈95% of the distance after 3× this value)
const CARET_SMOOTH_MS = 30;
// Max step per frame (rAF stops when the tab is hidden; on return it must not jump ahead)
const MAX_FRAME_MS = 50;
// Closer than this (px) to the target counts as arrived
const ARRIVE_THRESHOLD_PX = 0.3;

export class SmoothCaret {
    private el!: HTMLElement;
    // Current drawn caret position and target; each frame moves toward the target
    private x = 0;
    private y = 0;
    private targetX = 0;
    private targetY = 0;
    private frame: number | null = null;
    private lastTime = 0;

    // Caret element (redrawn for each new passage)
    get element(): HTMLElement {
        return this.el;
    }

    setElement(el: HTMLElement): void {
        this.el = el;
    }

    // snap = jump straight there (on first render / resize), otherwise slide smoothly
    moveTo(x: number, y: number, snap: boolean): void {
        this.targetX = x;
        this.targetY = y;
        if (snap) {
            this.x = x;
            this.y = y;
            this.paint();
            return;
        }
        if (this.frame === null) {
            this.lastTime = performance.now();
            this.frame = requestAnimationFrame(this.step);
        }
    }

    stop(): void {
        if (this.frame !== null) {
            cancelAnimationFrame(this.frame);
        }
        this.frame = null;
    }

    // "Chase" smoothing: each frame covers a fraction of the remaining distance.
    // Fast typing changes the target constantly but the caret still flows smoothly, without the jerkiness of CSS transitions.
    private step = (now: number): void => {
        const dt = Math.min(now - this.lastTime, MAX_FRAME_MS);
        this.lastTime = now;
        const k = 1 - Math.exp(-dt / CARET_SMOOTH_MS);
        this.x += (this.targetX - this.x) * k;
        this.y += (this.targetY - this.y) * k;

        const arrived =
            Math.abs(this.targetX - this.x) < ARRIVE_THRESHOLD_PX &&
            Math.abs(this.targetY - this.y) < ARRIVE_THRESHOLD_PX;
        if (arrived) {
            this.x = this.targetX;
            this.y = this.targetY;
            this.frame = null;
        } else {
            this.frame = requestAnimationFrame(this.step);
        }
        this.paint();
    };

    private paint(): void {
        this.el.style.transform = `translate3d(${this.x}px, ${this.y}px, 0)`;
    }
}
