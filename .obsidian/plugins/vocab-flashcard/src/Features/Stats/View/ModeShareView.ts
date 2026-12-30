import { allModes, Mode, MODES } from "../../Study/Model/StudyMode";
import { DayStat } from "../../Tracking/Model/StudyData";
import { modeTotals } from "../Service/StatsService";

const SVG_NS = "http://www.w3.org/2000/svg";
const CENTER_X = 100;
const CENTER_Y = 100;
const RADIUS = 96;

export function renderModeShare(card: HTMLElement, days: Record<string, DayStat>): void {
    card.createDiv("vf-stats-head").createDiv({
        cls: "vf-stats-title",
        text: "Tỉ lệ theo chế độ",
    });

    const modes = allModes();
    const totals = modeTotals(days);
    const sum = [...totals.values()].reduce((a, b) => a + b, 0);
    if (!sum) {
        card.createDiv({
            cls: "vf-stats-empty",
            text: "Chưa có thời gian học.",
        });
        return;
    }

    const body = card.createDiv("vf-share-body");
    const chart = body.createDiv("vf-share-chart");
    const svg = document.createElementNS(SVG_NS, "svg");
    svg.setAttribute("viewBox", "0 0 200 200");
    chart.appendChild(svg);
    const tip = chart.createDiv("vf-share-tip");

    renderSlices(svg, chart, tip, modes, totals, sum);
    renderLegend(body, modes, totals);
}

// Pie slices

// Solid circle: one slice per mode, 2px background-colored border separates the slices
function renderSlices(
    svg: SVGSVGElement,
    chart: HTMLElement,
    tip: HTMLElement,
    modes: Mode[],
    totals: Map<Mode, number>,
    sum: number,
): void {
    const used = modes.filter((mode) => totals.get(mode));
    let angle = -Math.PI / 2;

    for (const mode of used) {
        const share = totals.get(mode)! / sum;
        const end = angle + share * 2 * Math.PI;

        let slice: SVGElement;
        if (used.length === 1) {
            slice = createFullCircle();
        } else {
            slice = createSlicePath(angle, end);
        }
        slice.setAttribute("class", "vf-share-slice");
        slice.setAttribute("data-mode", mode);
        bindSliceTooltip(slice, chart, tip, `${MODES[mode].label} · ${formatPercent(share * 100)}%`);
        svg.appendChild(slice);

        angle = end;
    }
}

function createFullCircle(): SVGElement {
    const circle = document.createElementNS(SVG_NS, "circle");
    circle.setAttribute("cx", String(CENTER_X));
    circle.setAttribute("cy", String(CENTER_Y));
    circle.setAttribute("r", String(RADIUS));
    return circle;
}

function createSlicePath(from: number, to: number): SVGElement {
    const path = document.createElementNS(SVG_NS, "path");
    let largeArc = 0;
    if (to - from > Math.PI) {
        largeArc = 1;
    }
    path.setAttribute(
        "d",
        `M ${CENTER_X} ${CENTER_Y} L ${pointAt(from)} A ${RADIUS} ${RADIUS} 0 ${largeArc} 1 ${pointAt(to)} Z`,
    );
    return path;
}

function pointAt(angle: number): string {
    return `${CENTER_X + RADIUS * Math.cos(angle)} ${CENTER_Y + RADIUS * Math.sin(angle)}`;
}

function formatPercent(pct: number): string {
    if (pct < 1) {
        return "<1";
    }
    return String(Math.round(pct));
}

// Hovering a slice: show % next to the cursor
function bindSliceTooltip(slice: SVGElement, chart: HTMLElement, tip: HTMLElement, text: string): void {
    slice.addEventListener("mousemove", (evt) => {
        const box = chart.getBoundingClientRect();
        tip.setText(text);
        tip.style.left = `${(evt as MouseEvent).clientX - box.left}px`;
        tip.style.top = `${(evt as MouseEvent).clientY - box.top - 10}px`;
        tip.addClass("is-visible");
    });
    slice.addEventListener("mouseleave", () => tip.removeClass("is-visible"));
}

// Legend: only shows which color is which mode

function renderLegend(body: HTMLElement, modes: Mode[], totals: Map<Mode, number>): void {
    const legend = body.createDiv("vf-share-legend");
    for (const mode of modes) {
        const row = legend.createDiv("vf-share-row");
        row.toggleClass("is-empty", !totals.get(mode));
        row.createSpan({
            cls: "vf-chart-swatch",
            attr: {
                "data-mode": mode,
            },
        });
        row.createSpan({
            cls: "vf-share-name",
            text: MODES[mode].label,
        });
    }
}
