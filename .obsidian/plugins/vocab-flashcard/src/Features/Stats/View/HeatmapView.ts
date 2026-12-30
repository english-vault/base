import { DayStat } from "../../Tracking/Model/StudyData";
import { dayMs } from "../../Tracking/Service/StudyDataService";
import { HeatmapRange } from "../Model/StatsModel";
import { activityLevel, availableYears, heatmapRange } from "../Service/StatsService";
import { HEATMAP_WEEKDAY_LABELS, MAX_LEVEL, MONTHS, STATS_TITLE, WEEKDAYS } from "../Constants/StatsConstants";
import { renderYearPicker, YearPickerOptions } from "./YearPickerView";
import { addDays, dayKey, startOfDay } from "../../../Common/Utils/DateUtils";
import { formatDuration } from "../../../Common/Utils/DurationUtils";

// A month label must be at least this many columns from the previous one to avoid overlapping text
const MONTH_LABEL_MIN_GAP = 3;
// The tooltip bubble sits this many px above the cell
const TIP_OFFSET_Y = 8;

export interface HeatmapViewOptions {
    days: Record<string, DayStat>;
    // Year being viewed; null = "Gần đây" (53 weeks up to today)
    year: number | null;
    onYearChange: (year: number | null) => void;
    setCloseMenuHandler: YearPickerOptions["setCloseHandler"];
}

export function renderHeatmap(card: HTMLElement, options: HeatmapViewOptions): void {
    const { days, year } = options;
    const head = card.createDiv("vf-stats-head");
    head.createDiv({
        cls: "vf-stats-title",
        text: STATS_TITLE,
    });

    // Year picker like GitHub: "Gần đây" + years with data (always includes the current year)
    renderYearPicker(head, {
        years: [null, ...availableYears(days, new Date().getFullYear())],
        selected: year,
        onSelect: options.onYearChange,
        setCloseHandler: options.setCloseMenuHandler,
    });

    const today = startOfDay(Date.now());
    const range = heatmapRange(year, today);

    const wrap = card.createDiv("vf-heatmap");
    const months = wrap.createDiv("vf-heatmap-months");
    const body = wrap.createDiv("vf-heatmap-body");
    const labels = body.createDiv("vf-heatmap-weekdays");
    HEATMAP_WEEKDAY_LABELS.forEach((text) =>
        labels.createDiv({
            text,
        }),
    );
    const grid = body.createDiv("vf-heatmap-grid");
    // A year may have 53 or 54 week columns
    for (const el of [months, grid]) {
        el.style.gridTemplateColumns = `repeat(${range.weeks}, minmax(0, 1fr))`;
    }

    renderWeeks(grid, months, range, days, today);
    bindTooltip(wrap, grid);
    renderLegend(card);
}

// Day grid

function renderWeeks(
    grid: HTMLElement,
    months: HTMLElement,
    range: HeatmapRange,
    days: Record<string, DayStat>,
    today: number,
): void {
    let lastMonth = -1;
    let lastLabelCol = -10;

    for (let w = 0; w < range.weeks; w++) {
        const col = grid.createDiv("vf-heatmap-col");
        const weekStart = addDays(range.start, w * 7);

        // Month label on the column whose first day enters a new month (≥ 3 columns from the previous label to avoid overlap)
        const month = new Date(Math.max(weekStart, range.first)).getMonth();
        const label = months.createDiv("vf-heatmap-month");
        if (month !== lastMonth && w - lastLabelCol >= MONTH_LABEL_MIN_GAP) {
            label.setText(MONTHS[month]);
            lastLabelCol = w;
        }
        lastMonth = month;

        for (let d = 0; d < 7; d++) {
            renderDayCell(col, addDays(weekStart, d), range, days, today);
        }
    }
}

function renderDayCell(
    col: HTMLElement,
    time: number,
    range: HeatmapRange,
    days: Record<string, DayStat>,
    today: number,
): void {
    const cell = col.createDiv("vf-heatmap-cell");
    // Future days or days outside the viewed year: empty cell
    if (time > today || time < range.first || time > range.last) {
        cell.addClass("is-future");
        return;
    }

    const ms = dayMs(days[dayKey(time)]);
    cell.dataset.level = String(activityLevel(ms));

    const date = new Date(time);
    let duration = "Không học";
    if (ms) {
        duration = formatDuration(ms);
    }
    cell.dataset.tip = `${duration} · ${WEEKDAYS[date.getDay()]}, ${date.toLocaleDateString("vi-VN")}`;
}

// Tooltip + legend

// Custom tooltip: shows immediately on hover (Obsidian's default tooltip has a delay)
function bindTooltip(wrap: HTMLElement, grid: HTMLElement): void {
    const tip = wrap.createDiv("vf-heatmap-tip");

    grid.addEventListener("mouseover", (evt) => {
        const cell = (evt.target as HTMLElement).closest<HTMLElement>(".vf-heatmap-cell[data-tip]");
        if (!cell) {
            return;
        }
        tip.setText(cell.dataset.tip!);
        tip.addClass("is-visible");

        // Place the bubble above, centered on the cell; shift it inward near the edges so it is not clipped
        const box = wrap.getBoundingClientRect();
        const rect = cell.getBoundingClientRect();
        const half = tip.offsetWidth / 2;
        const center = rect.left - box.left + rect.width / 2;
        const left = Math.min(Math.max(center, half), box.width - half);
        tip.style.left = `${left}px`;
        tip.style.top = `${rect.top - box.top - TIP_OFFSET_Y}px`;
        tip.style.setProperty("--vf-tip-arrow", `${center - left}px`);
    });
    grid.addEventListener("mouseleave", () => tip.removeClass("is-visible"));
}

function renderLegend(card: HTMLElement): void {
    const legend = card.createDiv("vf-heatmap-legend");
    legend.createSpan({
        text: "Ít",
    });
    for (let i = 0; i <= MAX_LEVEL; i++) {
        legend.createDiv({
            cls: "vf-heatmap-cell",
            attr: {
                "data-level": String(i),
            },
        });
    }
    legend.createSpan({
        text: "Nhiều",
    });
}
