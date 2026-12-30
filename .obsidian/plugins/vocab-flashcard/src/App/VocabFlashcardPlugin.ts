import { addIcon, Notice, Plugin } from "obsidian";
import { StudyDataRepository } from "../Features/Tracking/Repository/StudyDataRepository";
import { StudyTrackerService } from "../Features/Tracking/Service/StudyTrackerService";
import { createEmptyStudyData } from "../Features/Tracking/Model/StudyData";
import { StatsController } from "../Features/Stats/Controller/StatsController";
import { StudyCommandController } from "../Features/Study/Controller/StudyCommandController";
import { registerEditorCommands } from "../Features/Editor/Controller/EditorCommandController";
import { registerCardDecorations } from "../Features/CardDecoration/Controller/CardDecorationController";
import { ClipServerController } from "../Features/Clip/Controller/ClipServerController";
import { PROGRESSION_ICON, PROGRESSION_SVG } from "../Common/Constants/Icons";
import { LOG_PREFIX, NOTICE_PREFIX } from "../Common/Constants/AppConstants";

export default class VocabFlashcardPlugin extends Plugin {
    private studyController: StudyCommandController | null = null;
    private clipController: ClipServerController | null = null;

    async onload(): Promise<void> {
        const tracker = await this.createTracker();

        addIcon(PROGRESSION_ICON, PROGRESSION_SVG);
        new StatsController(this, tracker).register();

        this.studyController = new StudyCommandController(this, tracker);
        this.studyController.register();

        registerEditorCommands(this);
        registerCardDecorations(this);

        this.clipController = new ClipServerController(this.app);
        this.clipController.start();
    }

    onunload(): void {
        this.studyController?.closeModal();
        this.clipController?.stop();
        this.clipController = null;
    }

    // Study time is stored in data/YYYY.json in the plugin folder, one file per year
    private async createTracker(): Promise<StudyTrackerService> {
        const repository = new StudyDataRepository(this.app.vault.adapter, this.manifest.dir!);
        try {
            return new StudyTrackerService(await repository.loadAll(), (years) => repository.saveYears(years));
        } catch (err) {
            // If loading fails, still allow studying, but skip saving for now so old data is not overwritten
            console.error(`${LOG_PREFIX} Không đọc được dữ liệu thời gian học`, err);
            new Notice(`${NOTICE_PREFIX}: không đọc được dữ liệu thời gian học, lần này sẽ không lưu thời gian.`);
            return new StudyTrackerService(createEmptyStudyData(), async () => {});
        }
    }
}
