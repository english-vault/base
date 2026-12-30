import { Mode } from "../../Study/Model/StudyMode";

// One bar of the "Thời gian theo chế độ" chart: 1 day or 1 month
export interface Bucket {
    // X-axis label
    short: string;
    // Tooltip title
    long: string;
    total: number;
    ms: Partial<Record<Mode, number>>;
}

export interface StatsRange {
    label: string;
    // Number of recent days; 0 = one bar per month of the year
    days: number;
}

// Date frame of the heatmap
export interface HeatmapRange {
    // Sunday of the first column
    start: number;
    // First colored day
    first: number;
    // Last colored day
    last: number;
    // Number of week columns
    weeks: number;
}

// Y-axis grid step
export interface ChartScale {
    step: number;
    top: number;
}
