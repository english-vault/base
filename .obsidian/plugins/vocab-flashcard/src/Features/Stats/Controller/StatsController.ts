import { Plugin } from "obsidian";
import { StudyTrackerService } from "../../Tracking/Service/StudyTrackerService";
import { STATS_TITLE, STATS_VIEW_TYPE } from "../Constants/StatsConstants";
import { StatsView } from "./StatsView";
import { PROGRESSION_ICON } from "../../../Common/Constants/Icons";

export class StatsController {
    constructor(
        private readonly plugin: Plugin,
        private readonly tracker: StudyTrackerService,
    ) {}

    register(): void {
        this.plugin.registerView(STATS_VIEW_TYPE, (leaf) => new StatsView(leaf, this.tracker));
        this.plugin.addRibbonIcon(PROGRESSION_ICON, STATS_TITLE, () => this.openStats());
        this.plugin.addCommand({
            id: "open-study-stats",
            name: "Xem hoạt động học tập",
            callback: () => this.openStats(),
        });
    }

    // Open the "Hoạt động học tập" tab (switch to it if already open)
    private async openStats(): Promise<void> {
        const { workspace } = this.plugin.app;
        const existing = workspace.getLeavesOfType(STATS_VIEW_TYPE)[0];
        if (existing) {
            // No revealLeaf: it makes the tab title flash yellow on every switch.
            // setActiveLeaf switches tabs smoothly like Graph view.
            workspace.setActiveLeaf(existing, {
                focus: true,
            });
            await existing.loadIfDeferred();
            return;
        }
        await workspace.getLeaf("tab").setViewState({
            type: STATS_VIEW_TYPE,
            active: true,
        });
    }
}
