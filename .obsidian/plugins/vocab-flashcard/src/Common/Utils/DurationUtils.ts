const MINUTE_MS = 60_000;

// Compact axis label: 30p, 1h, 1h30
export function formatShort(ms: number): string {
    const minutes = Math.round(ms / MINUTE_MS);
    if (!minutes) {
        return "0";
    }
    if (minutes < 60) {
        return `${minutes}p`;
    }
    const hours = Math.floor(minutes / 60);
    const restMinutes = minutes % 60;
    if (restMinutes) {
        return `${hours}h${restMinutes}`;
    }
    return `${hours}h`;
}

// Duration down to the second for charts: 34s, 1p34s, 1h54p (seconds dropped once it reaches hours)
export function formatPrecise(ms: number): string {
    const totalSeconds = Math.round(ms / 1000);
    if (ms > 0 && totalSeconds === 0) {
        return "<1s";
    }
    if (totalSeconds < 60) {
        return `${totalSeconds}s`;
    }
    if (totalSeconds < 3600) {
        const minutes = Math.floor(totalSeconds / 60);
        const seconds = totalSeconds % 60;
        if (seconds) {
            return `${minutes}p${seconds}s`;
        }
        return `${minutes}p`;
    }
    const hours = Math.floor(totalSeconds / 3600);
    const minutes = Math.floor((totalSeconds % 3600) / 60);
    if (minutes) {
        return `${hours}h${minutes}p`;
    }
    return `${hours}h`;
}

// Full duration in words: "<1 phút", "25 phút", "1 giờ 5 phút"
export function formatDuration(ms: number): string {
    const minutes = Math.round(ms / MINUTE_MS);
    if (ms > 0 && minutes < 1) {
        return "<1 phút";
    }
    if (minutes < 60) {
        return `${minutes} phút`;
    }
    const hours = Math.floor(minutes / 60);
    const restMinutes = minutes % 60;
    if (restMinutes) {
        return `${hours} giờ ${restMinutes} phút`;
    }
    return `${hours} giờ`;
}
