import { Mode } from "../../Study/Model/StudyMode";
import { StudyData, YearDataMap } from "../Model/StudyData";
import { splitByYear } from "./StudyDataService";
import { addDays, dayKey, yearOf } from "../../../Common/Utils/DateUtils";

// After 60s without key presses / clicks the clock pauses, resuming on the next action
export const IDLE_PAUSE_MS = 60_000;
// While studying, save about every 30s, so quitting Obsidian midway loses little
const SAVE_EVERY_MS = 30_000;
// The clock checks itself every second: accumulates time and detects when to pause
const TICK_MS = 1_000;

interface RunningSession {
    mode: Mode;
    // Time has been accumulated up to this point
    countedUntil: number;
    lastActivity: number;
}

type PersistFn = (years: YearDataMap) => Promise<void>;

// - `begin(mode)`: a study mode is chosen → the clock starts.
// - `activity()`: every key press / click. If the clock is paused it resumes from now.
// - After 60s without activity it pauses: only time up to 60s after the last action counts, the rest is dropped.
// - `end()`: finished (result screen), mode switch, back to the mode picker or modal closed.
export class StudyTrackerService {
    private current: RunningSession | null = null;
    private timer: ReturnType<typeof setInterval> | null = null;
    private lastSave = 0;
    private listeners = new Set<() => void>();
    // Years with unsaved changes; only these year files are written
    private dirtyYears = new Set<string>();

    constructor(
        public data: StudyData,
        private readonly persist: PersistFn,
        private readonly now: () => number = () => Date.now(),
        // Disable the self-checking clock (for tests, call `tick()` manually)
        private readonly autoTick = true,
    ) {}

    // State

    get mode(): Mode | null {
        return this.current?.mode ?? null;
    }

    // Timing but over 60s without activity
    get paused(): boolean {
        const current = this.current;
        return !!current && this.now() - current.lastActivity >= IDLE_PAUSE_MS;
    }

    // Clock control

    begin(mode: Mode): void {
        this.end();
        const time = this.now();
        this.current = {
            mode,
            countedUntil: time,
            lastActivity: time,
        };
        // First save after ~30s of study, not right at the start
        this.lastSave = time;
        if (this.autoTick) {
            this.timer = setInterval(() => this.tick(), TICK_MS);
        }
    }

    // Called on every key press / click in the modal
    activity(): void {
        const current = this.current;
        if (!current) {
            return;
        }
        const time = this.now();
        this.count(time);
        // If paused, the absence is skipped and timing resumes from now
        current.countedUntil = Math.max(current.countedUntil, time);
        current.lastActivity = time;
    }

    // Accumulate up to now (the clock calls this every second) and save periodically
    tick(): void {
        if (!this.current) {
            return;
        }
        const time = this.now();
        this.count(time);
        if (time - this.lastSave >= SAVE_EVERY_MS) {
            this.save();
        }
    }

    // Finished / switched mode / closed the modal: settle the time and save
    end(): void {
        if (!this.current) {
            return;
        }
        this.count(this.now());
        this.current = null;
        if (this.timer !== null) {
            clearInterval(this.timer);
        }
        this.timer = null;
        this.save();
    }

    // Change listeners

    onChange(callback: () => void): () => void {
        this.listeners.add(callback);
        return () => this.listeners.delete(callback);
    }

    // Internals

    // Add the span [countedUntil, t] but not past the pause point; studying past midnight is split correctly across 2 days
    private count(time: number): void {
        const current = this.current!;
        const until = Math.min(time, current.lastActivity + IDLE_PAUSE_MS);
        let from = current.countedUntil;
        if (until <= from) {
            return;
        }

        while (from < until) {
            const nextDay = addDays(from, 1);
            const to = Math.min(until, nextDay);
            const key = dayKey(from);
            const day = (this.data.days[key] ??= {
                byMode: {},
            });
            (day.byMode[current.mode] ??= {
                ms: 0,
            }).ms += to - from;
            this.dirtyYears.add(yearOf(key));
            from = to;
        }
        current.countedUntil = until;
    }

    private save(): void {
        this.lastSave = this.now();
        this.listeners.forEach((callback) => callback());
        if (!this.dirtyYears.size) {
            return;
        }
        const years = splitByYear(this.data, this.dirtyYears);
        this.dirtyYears = new Set();
        void this.persist(years);
    }
}
