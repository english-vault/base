import { DataAdapter, Notice } from "obsidian";
import { createEmptyStudyData, StudyData, YearDataMap } from "../Model/StudyData";
import { mergeKeepingMax, normalizeStudyData, splitByYear } from "../Service/StudyDataService";
import { LOG_PREFIX, NOTICE_PREFIX } from "../../../Common/Constants/AppConstants";

const YEAR_FILE_RE = /^(\d{4})\.json$/;
const TMP_SUFFIX = ".tmp";

// Store study time as one file per year: `<plugin>/data/2025.json`, `2026.json`…
// On load all years are merged, so the "last 53 weeks" heatmap spanning 2 years stays continuous.
// On save only changed years are written; older year files are left untouched.
export class StudyDataRepository {
    // Write sequentially so two close saves do not overwrite each other
    private writeQueue: Promise<void> = Promise.resolve();

    constructor(
        private readonly adapter: DataAdapter,
        private readonly pluginDir: string,
    ) {}

    // Paths

    private get dataDir(): string {
        return `${this.pluginDir}/data`;
    }

    private get legacyFile(): string {
        return `${this.pluginDir}/data.json`;
    }

    // Read

    async loadAll(): Promise<StudyData> {
        const merged = createEmptyStudyData();

        if (await this.adapter.exists(this.dataDir)) {
            const names = (await this.adapter.list(this.dataDir)).files.map((path) => path.split("/").pop()!);
            const years = new Set(
                names.map((name) => name.replace(/\.tmp$/, "").match(YEAR_FILE_RE)?.[1]).filter(Boolean) as string[],
            );
            for (const year of years) {
                const data = await this.readYear(year, names);
                if (data) {
                    Object.assign(merged.days, data.days);
                }
            }
        }

        await this.migrateLegacy(merged);
        return merged;
    }

    // Read one year. A leftover .tmp means the previous write was interrupted; .tmp is always fully written
    // before touching the main file, so it is the newest → prefer .tmp, fall back to the main file if it is broken.
    // An unreadable file is renamed to .broken-<timestamp> so the next save does not overwrite it.
    private async readYear(year: string, names: string[]): Promise<StudyData | null> {
        const candidates = [`${year}.json${TMP_SUFFIX}`, `${year}.json`].filter((name) => names.includes(name));

        let data: StudyData | null = null;
        for (const name of candidates) {
            const path = `${this.dataDir}/${name}`;
            try {
                data = normalizeStudyData(JSON.parse(await this.adapter.read(path)));
                break;
            } catch (err) {
                await this.keepBrokenFile(path, name, err);
            }
        }
        return data;
    }

    private async keepBrokenFile(path: string, name: string, err: unknown): Promise<void> {
        const backup = `${path}.broken-${Date.now()}`;
        console.error(`${LOG_PREFIX} Không đọc được data/${name}, giữ lại ở ${backup}`, err);
        new Notice(`${NOTICE_PREFIX}: data/${name} bị hỏng, đã giữ lại bản sao ${backup.split("/").pop()}.`);
        await this.adapter.rename(path, backup);
    }

    // Old data.json (one file for everything) → merged into year files then deleted
    private async migrateLegacy(merged: StudyData): Promise<void> {
        if (!(await this.adapter.exists(this.legacyFile))) {
            return;
        }

        let legacy: StudyData;
        try {
            legacy = normalizeStudyData(JSON.parse(await this.adapter.read(this.legacyFile)));
        } catch (err) {
            console.error(`${LOG_PREFIX} data.json cũ bị hỏng, giữ nguyên file`, err);
            return;
        }

        const touched = mergeKeepingMax(merged, legacy);
        await this.saveYears(splitByYear(merged, touched));
        await this.adapter.remove(this.legacyFile);
    }

    // Write

    saveYears(years: YearDataMap): Promise<void> {
        this.writeQueue = this.writeQueue
            .then(() => this.writeYears(years))
            .catch((err) => {
                console.error(`${LOG_PREFIX} Lưu thời gian học thất bại`, err);
            });
        return this.writeQueue;
    }

    // Write to a temp file then rename it over the main file, so a shutdown midway does not corrupt it
    private async writeYears(years: YearDataMap): Promise<void> {
        if (!(await this.adapter.exists(this.dataDir))) {
            await this.adapter.mkdir(this.dataDir);
        }

        for (const [year, data] of years) {
            const file = `${this.dataDir}/${year}.json`;
            const tmp = `${file}${TMP_SUFFIX}`;
            await this.adapter.write(tmp, JSON.stringify(data));
            if (await this.adapter.exists(file)) {
                await this.adapter.remove(file);
            }
            await this.adapter.rename(tmp, file);
        }
    }
}
