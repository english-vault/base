export const DAY_MS = 86_400_000;

function padTwoDigits(value: number): string {
    return String(value).padStart(2, "0");
}

// Day key "YYYY-MM-DD" in local time (studying around midnight does not shift to another day)
export function dayKey(time: number): string {
    const date = new Date(time);
    return `${date.getFullYear()}-${padTwoDigits(date.getMonth() + 1)}-${padTwoDigits(date.getDate())}`;
}

// Year of a "YYYY-MM-DD" day key
export function yearOf(key: string): string {
    return key.slice(0, 4);
}

// Add calendar days (not 24h), so places with daylight saving time (23/25h days) still land on the right day.
// The result is always midnight of the target day.
export function addDays(time: number, days: number): number {
    const date = new Date(time);
    return new Date(date.getFullYear(), date.getMonth(), date.getDate() + days).getTime();
}

// Number of calendar days between two midnights
export function daysBetween(from: number, to: number): number {
    return Math.round((to - from) / DAY_MS);
}

// Midnight of the day containing `time`
export function startOfDay(time: number): number {
    const date = new Date(time);
    date.setHours(0, 0, 0, 0);
    return date.getTime();
}
