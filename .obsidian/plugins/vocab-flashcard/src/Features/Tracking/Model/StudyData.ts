import { Mode } from "../../Study/Model/StudyMode";

export interface ModeStat {
    ms: number;
}

export interface DayStat {
    // Study time per mode for one day
    byMode: Partial<Record<Mode, ModeStat>>;
}

export interface StudyData {
    version: 2;
    // Key "YYYY-MM-DD" → study time of that day
    days: Record<string, DayStat>;
}

// Year data: key "YYYY" → data of that year (one file per year)
export type YearDataMap = Map<string, StudyData>;

export function createEmptyStudyData(): StudyData {
    return {
        version: 2,
        days: {},
    };
}

// [mode, time] pairs of one day
export function modeEntries(day: DayStat): [Mode, ModeStat][] {
    return Object.entries(day.byMode) as [Mode, ModeStat][];
}
