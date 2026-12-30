import { DayStat } from "../../Tracking/Model/StudyData";
import { currentStreak, longestStreak, totalStudyMs } from "../Service/StatsService";
import { formatDuration } from "../../../Common/Utils/DurationUtils";

export function renderSummary(el: HTMLElement, days: Record<string, DayStat>, vocabCount: number | null): void {
    let vocabText = "…";
    if (vocabCount !== null) {
        vocabText = vocabCount.toLocaleString("vi-VN");
    }

    const items: [string, string][] = [
        [`${currentStreak(days)} ngày`, "Chuỗi hiện tại"],
        [`${longestStreak(days)} ngày`, "Chuỗi dài nhất"],
        [vocabText, "Thẻ từ vựng"],
        // Total of all data (all years), not affected by the selected year
        [formatDuration(totalStudyMs(days)), "Tổng thời gian học"],
    ];

    for (const [value, label] of items) {
        const box = el.createDiv("vf-stats-box");
        box.createDiv({
            cls: "vf-stats-box-value",
            text: value,
        });
        box.createDiv({
            cls: "vf-stats-box-label",
            text: label,
        });
    }
}
