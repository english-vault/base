import { allModes, Mode, MODES } from "../../Study/Model/StudyMode";
import { DayStat } from "../../Tracking/Model/StudyData";
import { Bucket } from "../Model/StatsModel";
import { bucketTotals, buildBuckets, niceScale } from "../Service/StatsService";
import { RANGES } from "../Constants/StatsConstants";
import { formatPrecise, formatShort } from "../../../Common/Utils/DurationUtils";

// Too many bars: one label every 5 bars
const DENSE_BUCKETS = 12;
const DENSE_LABEL_EVERY = 5;
// Gap between tooltip and bar (px)
const TOOLTIP_GAP = 14;

export interface ModeTimeViewOptions {
    days: Record<string, DayStat>;
    rangeIndex: number;
    // Year shown on the heatmap; null = "Gần đây"
    year: number | null;
    onRangeChange: (index: number) => void;
}

export function renderModeTime(card: HTMLElement, options: ModeTimeViewOptions): void {
    const head = card.createDiv("vf-stats-head");
    head.createDiv({
        cls: "vf-stats-title",
        text: "Thời gian theo chế độ",
    });
    renderRangeTabs(head, options);

    const modes = allModes();
    const buckets = buildBuckets(
        options.days,
        RANGES[options.rangeIndex].days,
        options.year ?? new Date().getFullYear(),
    );
    const totals = bucketTotals(buckets);

    const maxMs = Math.max(0, ...buckets.map((bucket) => bucket.total));
    if (!maxMs) {
        card.createDiv({
            cls: "vf-stats-empty",
            text: "Chưa có thời gian học trong khoảng này.",
        });
        return;
    }

    const chart = card.createDiv("vf-chart");
    const plot = renderAxes(chart, maxMs);
    renderColumns(chart, plot, buckets, modes, niceScale(maxMs).top);
    renderLegend(card, modes, totals);
}

// Time range tabs

function renderRangeTabs(head: HTMLElement, options: ModeTimeViewOptions): void {
    const tabs = head.createDiv("vf-stats-tabs");
    RANGES.forEach((range, i) => {
        const button = tabs.createEl("button", {
            text: rangeLabel(range.label, range.days, options.year),
        });
        button.toggleClass("is-active", i === options.rangeIndex);
        button.onclick = () => options.onRangeChange(i);
    });
}

// The "Năm nay" button becomes "Năm 2025" while viewing another year on the heatmap
function rangeLabel(label: string, days: number, year: number | null): string {
    if (!days && year && year !== new Date().getFullYear()) {
        return `Năm ${year}`;
    }
    return label;
}

// Axes + grid

// Draw the y-axis + grid lines; returns the bar plotting area
function renderAxes(chart: HTMLElement, maxMs: number): HTMLElement {
    const { step, top } = niceScale(maxMs);
    const yAxis = chart.createDiv("vf-chart-yaxis");
    const plot = chart.createDiv("vf-chart-plot");
    for (let value = 0; value <= top; value += step) {
        const pct = (value / top) * 100;
        plot.createDiv("vf-chart-grid").style.bottom = `${pct}%`;
        const label = yAxis.createDiv({
            cls: "vf-chart-ylabel",
            text: formatShort(value),
        });
        label.style.bottom = `${pct}%`;
    }
    return plot;
}

// Bars + tooltip

function renderColumns(chart: HTMLElement, plot: HTMLElement, buckets: Bucket[], modes: Mode[], top: number): void {
    const cols = plot.createDiv("vf-chart-cols");
    const tooltip = plot.createDiv("vf-chart-tooltip");
    const xAxis = chart.createDiv("vf-chart-xaxis");

    let labelEvery = 1;
    if (buckets.length > DENSE_BUCKETS) {
        labelEvery = DENSE_LABEL_EVERY;
    }

    buckets.forEach((bucket, i) => {
        // The whole column (full height) is the hover area, larger than the colored part
        const col = cols.createDiv("vf-chart-col");
        const stack = col.createDiv("vf-chart-stack");
        stack.style.height = `${(bucket.total / top) * 100}%`;
        for (const mode of modes) {
            const ms = bucket.ms[mode] ?? 0;
            if (!ms) {
                continue;
            }
            const segment = stack.createDiv({
                cls: "vf-chart-seg",
                attr: {
                    "data-mode": mode,
                },
            });
            segment.style.flexGrow = String(ms);
        }

        const xLabel = xAxis.createDiv("vf-chart-xlabel");
        // This year: label every month; 30 days: one label every 5 days, today always labeled
        if (i % labelEvery === 0 || i === buckets.length - 1) {
            xLabel.setText(bucket.short);
        }

        col.onmouseenter = () => showTooltip(tooltip, bucket, modes, i, buckets.length);
        col.onmouseleave = () => tooltip.removeClass("is-visible");
    });
}

function showTooltip(tooltip: HTMLElement, bucket: Bucket, modes: Mode[], index: number, count: number): void {
    tooltip.empty();
    tooltip.createDiv({
        cls: "vf-chart-tooltip-title",
        text: bucket.long,
    });
    for (const mode of modes) {
        const ms = bucket.ms[mode] ?? 0;
        if (!ms) {
            continue;
        }
        const row = tooltip.createDiv("vf-chart-tooltip-row");
        row.createSpan({
            cls: "vf-chart-swatch",
            attr: {
                "data-mode": mode,
            },
        });
        row.createSpan({
            text: MODES[mode].label,
        });
        row.createSpan({
            cls: "vf-chart-tooltip-value",
            text: formatPrecise(ms),
        });
    }

    let totalText = "Không học";
    if (bucket.total) {
        totalText = formatPrecise(bucket.total);
    }
    const total = tooltip.createDiv("vf-chart-tooltip-row vf-chart-tooltip-total");
    total.createSpan({
        text: "Tổng",
    });
    total.createSpan({
        cls: "vf-chart-tooltip-value",
        text: totalText,
    });

    // Place the tooltip next to the bar, flipping to the left when the bar is in the right half
    const center = ((index + 0.5) / count) * 100;
    if (center > 50) {
        tooltip.style.left = "";
        tooltip.style.right = `calc(${100 - center}% + ${TOOLTIP_GAP}px)`;
    } else {
        tooltip.style.left = `calc(${center}% + ${TOOLTIP_GAP}px)`;
        tooltip.style.right = "";
    }
    tooltip.addClass("is-visible");
}

// Legend: always lists every mode, with total time so it does not rely on color alone

function renderLegend(card: HTMLElement, modes: Mode[], totals: Map<Mode, number>): void {
    const legend = card.createDiv("vf-chart-legend");
    for (const mode of modes) {
        const ms = totals.get(mode)!;
        const item = legend.createDiv("vf-chart-legend-item");
        item.toggleClass("is-empty", !ms);
        item.createSpan({
            cls: "vf-chart-swatch",
            attr: {
                "data-mode": mode,
            },
        });
        item.createSpan({
            cls: "vf-chart-legend-label",
            text: MODES[mode].label,
        });
        item.createSpan({
            cls: "vf-chart-legend-value",
            text: formatPrecise(ms),
        });
    }
}
