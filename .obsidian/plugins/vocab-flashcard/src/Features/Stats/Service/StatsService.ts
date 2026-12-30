import { allModes, Mode } from "../../Study/Model/StudyMode";
import { DayStat, modeEntries } from "../../Tracking/Model/StudyData";
import { dayMs } from "../../Tracking/Service/StudyDataService";
import { Bucket, ChartScale, HeatmapRange } from "../Model/StatsModel";
import { FULL_DAY_MS, MAX_LEVEL, WEEKDAYS, WEEKS } from "../Constants/StatsConstants";
import { addDays, dayKey, daysBetween, startOfDay } from "../../../Common/Utils/DateUtils";

type Days = Record<string, DayStat>;

// Allowed grid steps (minutes)
const SCALE_STEPS_MINUTES = [5, 10, 15, 30, 60, 120, 180, 300, 600, 1200, 1800, 3000, 6000];
// Max number of grid lines
const MAX_GRID_LINES = 4;

// Heatmap

// `year` = null: "Gần đây" — the last column contains today, the first starts on the Sunday 52 weeks ago.
// With `year`: the whole year — from the Sunday of the week containing 1/1 to the week containing 31/12.
export function heatmapRange(year: number | null, today: number): HeatmapRange {
    let start: number;
    let first: number;
    let last: number;
    if (year === null) {
        start = addDays(today, -(7 * (WEEKS - 1) + new Date(today).getDay()));
        first = start;
        last = today;
    } else {
        first = new Date(year, 0, 1).getTime();
        last = new Date(year, 11, 31).getTime();
        start = addDays(first, -new Date(first).getDay());
    }
    const weeks = Math.floor(daysBetween(start, last) / 7) + 1;
    return {
        start,
        first,
        last,
        weeks,
    };
}

// Current year + years with data, newest first
export function availableYears(days: Days, thisYear: number): number[] {
    const years = new Set([thisYear, ...Object.keys(days).map((key) => Number(key.slice(0, 4)))]);
    return [...years].sort((a, b) => b - a);
}

// 5 color levels by daily study time: 0 is empty, 20 minutes or more is level 4 (darkest),
// under 20 minutes split evenly into 3 levels: <1/3 (≈6m40s), <2/3 (≈13m20s), <20 minutes.
export function activityLevel(ms: number): number {
    if (ms <= 0) {
        return 0;
    }
    if (ms >= FULL_DAY_MS) {
        return MAX_LEVEL;
    }
    return 1 + Math.floor((ms / FULL_DAY_MS) * 3);
}

// Study streaks / totals

function hasStudied(days: Days, time: number): boolean {
    return dayMs(days[dayKey(time)]) > 0;
}

// Consecutive study days up to today (if not studied today yet, count up to yesterday, the streak is still alive)
export function currentStreak(days: Days): number {
    let time = startOfDay(Date.now());
    if (!hasStudied(days, time)) {
        time = addDays(time, -1);
    }
    let streak = 0;
    while (hasStudied(days, time)) {
        streak++;
        time = addDays(time, -1);
    }
    return streak;
}

export function longestStreak(days: Days): number {
    const keys = Object.keys(days)
        .filter((key) => dayMs(days[key]) > 0)
        .sort();

    let best = 0;
    let run = 0;
    let prev = "";
    for (const key of keys) {
        // If the previous day is adjacent, extend the streak, otherwise start a new one
        const isNextDay = prev && dayKey(addDays(new Date(`${prev}T00:00:00`).getTime(), 1)) === key;
        if (isNextDay) {
            run = run + 1;
        } else {
            run = 1;
        }
        best = Math.max(best, run);
        prev = key;
    }
    return best;
}

// Total study time across all data
export function totalStudyMs(days: Days): number {
    return Object.values(days).reduce((sum, day) => sum + dayMs(day), 0);
}

// Total time per mode across all data (all years)
export function modeTotals(days: Days): Map<Mode, number> {
    const totals = new Map<Mode, number>(allModes().map((mode) => [mode, 0]));
    for (const day of Object.values(days)) {
        for (const [mode, stat] of modeEntries(day)) {
            totals.set(mode, (totals.get(mode) ?? 0) + stat.ms);
        }
    }
    return totals;
}

// Bar chart

// days > 0: one bar per day; days = 0: one bar per month of `year` (current year: up to the current month)
export function buildBuckets(data: Days, days: number, year: number): Bucket[] {
    const today = startOfDay(Date.now());
    if (days) {
        return buildDayBuckets(data, days, today);
    }
    return buildMonthBuckets(data, year, today);
}

function buildDayBuckets(data: Days, days: number, today: number): Bucket[] {
    const buckets: Bucket[] = [];
    for (let i = days - 1; i >= 0; i--) {
        const date = new Date(addDays(today, -i));
        const bucket: Bucket = {
            short: `${date.getDate()}/${date.getMonth() + 1}`,
            long: `${WEEKDAYS[date.getDay()]}, ${date.toLocaleDateString("vi-VN")}`,
            total: 0,
            ms: {},
        };
        addToBucket(bucket, data[dayKey(date.getTime())]);
        buckets.push(bucket);
    }
    return buckets;
}

function buildMonthBuckets(data: Days, year: number, today: number): Bucket[] {
    const buckets: Bucket[] = [];
    const now = new Date(today);
    let lastMonth = 11;
    if (year === now.getFullYear()) {
        lastMonth = now.getMonth();
    }
    for (let month = 0; month <= lastMonth; month++) {
        buckets.push({
            short: `Th${month + 1}`,
            long: `Tháng ${month + 1}/${year}`,
            total: 0,
            ms: {},
        });
    }
    for (const [key, stat] of Object.entries(data)) {
        const [y, m] = key.split("-").map(Number);
        if (y === year && buckets[m - 1]) {
            addToBucket(buckets[m - 1], stat);
        }
    }
    return buckets;
}

function addToBucket(bucket: Bucket, stat?: DayStat): void {
    if (!stat) {
        return;
    }
    for (const [mode, modeStat] of modeEntries(stat)) {
        bucket.ms[mode] = (bucket.ms[mode] ?? 0) + modeStat.ms;
        bucket.total += modeStat.ms;
    }
}

// Total time per mode across the visible bars
export function bucketTotals(buckets: Bucket[]): Map<Mode, number> {
    const modes = allModes();
    const totals = new Map<Mode, number>(modes.map((mode) => [mode, 0]));
    for (const bucket of buckets) {
        for (const mode of modes) {
            totals.set(mode, totals.get(mode)! + (bucket.ms[mode] ?? 0));
        }
    }
    return totals;
}

// "Nice" grid step (5 minutes, 15 minutes, 1 hour…) giving about 3–4 lines
export function niceScale(maxMs: number): ChartScale {
    const steps = SCALE_STEPS_MINUTES.map((minutes) => minutes * 60_000);
    const step = steps.find((candidate) => maxMs / candidate <= MAX_GRID_LINES) ?? steps[steps.length - 1];
    return {
        step,
        top: Math.ceil(maxMs / step) * step,
    };
}
