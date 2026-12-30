import { StatsRange } from "../Model/StatsModel";

export const STATS_VIEW_TYPE = "vocab-stats";
export const STATS_TITLE = "Hoạt động học tập";

// Number of week columns of the "Recent" heatmap
export const WEEKS = 53;

export const WEEKDAYS = ["CN", "Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7"];

// Row labels of the heatmap (only Mon, Wed, Fri shown)
export const HEATMAP_WEEKDAY_LABELS = ["", "Mon", "", "Wed", "", "Fri", ""];

export const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

// Time range of the bar chart; days = 0 means the whole year
export const RANGES: StatsRange[] = [
    {
        label: "7 ngày",
        days: 7,
    },
    {
        label: "30 ngày",
        days: 30,
    },
    {
        label: "Năm nay",
        days: 0,
    },
];

// 20 minutes of study in a day is the darkest level
export const FULL_DAY_MS = 20 * 60_000;

// Number of heatmap color levels (0 = no study)
export const MAX_LEVEL = 4;

// When notes are created/modified/deleted, recount vocab after this delay (batching consecutive changes)
export const RECOUNT_DEBOUNCE_MS = 2000;
