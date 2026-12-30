import { Mode } from "../../Study/Model/StudyMode";
import { createEmptyStudyData, DayStat, modeEntries, StudyData, YearDataMap } from "../Model/StudyData";
import { yearOf } from "../../../Common/Utils/DateUtils";

type RawStudyData = { days?: Record<string, { byMode?: Record<string, { ms?: number }> }> } | null;

// Total study time of one day
export function dayMs(day: DayStat | undefined): number {
    if (!day) {
        return 0;
    }
    return Object.values(day.byMode).reduce((sum, stat) => sum + (stat?.ms ?? 0), 0);
}

// Normalize data read from file (including old version-1 data.json with session counts + history): keep only the minutes.
export function normalizeStudyData(raw: unknown): StudyData {
    const data = createEmptyStudyData();
    const days = (raw as RawStudyData)?.days;

    for (const [key, day] of Object.entries(days ?? {})) {
        const byMode: DayStat["byMode"] = {};
        for (const [mode, stat] of Object.entries(day.byMode ?? {})) {
            if (stat?.ms) {
                byMode[mode as Mode] = {
                    ms: stat.ms,
                };
            }
        }
        if (Object.keys(byMode).length) {
            data.days[key] = {
                byMode,
            };
        }
    }
    return data;
}

// Split data by year; `only` = only these years
export function splitByYear(data: StudyData, only?: Set<string>): YearDataMap {
    const years: YearDataMap = new Map();

    for (const [key, day] of Object.entries(data.days)) {
        const year = yearOf(key);
        if (only && !only.has(year)) {
            continue;
        }
        if (!years.has(year)) {
            years.set(year, createEmptyStudyData());
        }
        years.get(year)!.days[key] = day;
    }

    // A requested year with no days left is still returned (empty file) so it is overwritten correctly
    for (const year of only ?? []) {
        if (!years.has(year)) {
            years.set(year, createEmptyStudyData());
        }
    }
    return years;
}

// Merge old data into `target`. For days present in both, take the larger minutes per mode,
// to avoid double counting. Returns the years that were touched.
export function mergeKeepingMax(target: StudyData, source: StudyData): Set<string> {
    const touched = new Set<string>();

    for (const [key, day] of Object.entries(source.days)) {
        const targetDay = (target.days[key] ??= {
            byMode: {},
        });
        for (const [mode, stat] of modeEntries(day)) {
            const current = targetDay.byMode[mode]?.ms ?? 0;
            if (stat.ms > current) {
                targetDay.byMode[mode] = {
                    ms: stat.ms,
                };
            }
        }
        touched.add(yearOf(key));
    }
    return touched;
}
