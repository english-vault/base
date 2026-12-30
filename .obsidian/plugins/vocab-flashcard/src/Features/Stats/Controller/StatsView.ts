import { debounce, ItemView, WorkspaceLeaf } from "obsidian";
import { StudyTrackerService } from "../../Tracking/Service/StudyTrackerService";
import { VocabCardRepository } from "../../Vocab/Repository/VocabCardRepository";
import { RECOUNT_DEBOUNCE_MS, STATS_TITLE, STATS_VIEW_TYPE } from "../Constants/StatsConstants";
import { renderHeatmap } from "../View/HeatmapView";
import { renderSummary } from "../View/SummaryView";
import { renderModeShare } from "../View/ModeShareView";
import { renderModeTime } from "../View/ModeTimeView";
import { PROGRESSION_ICON } from "../../../Common/Constants/Icons";

const VAULT_EVENTS = ["modify", "create", "delete", "rename"] as const;

export class StatsView extends ItemView {
    // Opens on "7 ngày" by default
    private rangeIndex = 0;
    // Year shown on the heatmap; null = "Gần đây" (53 weeks up to today)
    private year: number | null = null;
    // Clicking outside closes the year menu
    private closeYearMenu: (() => void) | null = null;
    private unsubscribe: (() => void) | null = null;
    // Total vocab cards in the vault; null while counting
    private vocabCount: number | null = null;
    private readonly cardRepository: VocabCardRepository;
    private readonly recount = debounce(() => this.countVocab(), RECOUNT_DEBOUNCE_MS, true);

    constructor(
        leaf: WorkspaceLeaf,
        private readonly tracker: StudyTrackerService,
    ) {
        super(leaf);
        this.cardRepository = new VocabCardRepository(this.app.vault);
    }

    // ItemView

    getViewType(): string {
        return STATS_VIEW_TYPE;
    }

    getDisplayText(): string {
        return STATS_TITLE;
    }

    getIcon(): string {
        return PROGRESSION_ICON;
    }

    async onOpen(): Promise<void> {
        this.unsubscribe = this.tracker.onChange(() => this.render());
        // When notes are created/modified/deleted, recount vocab (batching consecutive changes)
        for (const evt of VAULT_EVENTS) {
            this.registerEvent(this.app.vault.on(evt as "modify", () => this.recount()));
        }
        this.render();
        void this.countVocab();
    }

    async onClose(): Promise<void> {
        this.unsubscribe?.();
        this.closeYearMenu?.();
    }

    // Data

    // Count every `> [!vocab]` card in the vault (including cards without a meaning), following the defined card format
    private async countVocab(): Promise<void> {
        this.vocabCount = await this.cardRepository.countVocabCards();
        this.render();
    }

    // Render

    private render(): void {
        const root = this.contentEl;
        const { days } = this.tracker.data;
        root.empty();
        root.addClass("vf-stats");

        renderHeatmap(root.createDiv("vf-stats-card"), {
            days,
            year: this.year,
            onYearChange: (year) => {
                this.year = year;
                this.render();
            },
            setCloseMenuHandler: (close) => (this.closeYearMenu = close),
        });

        // Middle row: 4 summary tiles (2×2) on the left, mode share pie chart on the right
        const row = root.createDiv("vf-stats-row");
        renderSummary(row.createDiv("vf-stats-summary"), days, this.vocabCount);
        renderModeShare(row.createDiv("vf-stats-card vf-stats-share"), days);

        renderModeTime(root.createDiv("vf-stats-card"), {
            days,
            rangeIndex: this.rangeIndex,
            year: this.year,
            onRangeChange: (index) => {
                this.rangeIndex = index;
                this.render();
            },
        });
    }
}
