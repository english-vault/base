import { Notice, Plugin, TAbstractFile, TFolder } from "obsidian";
import { StudyTrackerService } from "../../Tracking/Service/StudyTrackerService";
import { VocabCardRepository } from "../../Vocab/Repository/VocabCardRepository";
import { VocabCard } from "../../Vocab/Model/VocabCard";
import { StudyModal } from "./StudyModal";

const OPEN_NOTE_FIRST = "Hãy mở một note trước.";
const NO_CARDS_FOUND = "Không tìm thấy từ vựng nào (cần thẻ > [!vocab] từ, hoặc khối Multi-Column có ## từ).";

export class StudyCommandController {
    private modal: StudyModal | null = null;
    private readonly cardRepository: VocabCardRepository;

    constructor(
        private readonly plugin: Plugin,
        private readonly tracker: StudyTrackerService,
    ) {
        this.cardRepository = new VocabCardRepository(plugin.app.vault);
    }

    // Registration

    register(): void {
        this.plugin.addRibbonIcon("brain", "Học từ vựng trong note hiện tại", () => this.studyActiveFile());

        this.plugin.addCommand({
            id: "study-current-note",
            name: "Học từ vựng trong note hiện tại",
            callback: () => this.studyActiveFile(),
        });

        this.plugin.addCommand({
            id: "study-current-folder",
            name: "Học từ vựng trong cả thư mục của note hiện tại",
            callback: () => this.studyActiveFolder(),
        });
    }

    // The modal blocks Esc/outside clicks, so it must be closed manually when the plugin is disabled or reloaded
    closeModal(): void {
        this.modal?.forceClose();
        this.modal = null;
    }

    // Open the modal

    private studyActiveFile(): void {
        const file = this.plugin.app.workspace.getActiveFile();
        if (file) {
            void this.study(file);
        } else {
            new Notice(OPEN_NOTE_FIRST);
        }
    }

    private studyActiveFolder(): void {
        const folder = this.plugin.app.workspace.getActiveFile()?.parent;
        if (folder) {
            void this.study(folder);
        } else {
            new Notice(OPEN_NOTE_FIRST);
        }
    }

    private async study(target: TAbstractFile): Promise<void> {
        const cards = await this.cardRepository.loadCards(target);
        if (cards.length === 0) {
            new Notice(NO_CARDS_FOUND);
            return;
        }

        // "Mở rộng" is prefilled with the note's folder (or the folder itself when opened from a folder)
        let folder: TFolder | null;
        if (target instanceof TFolder) {
            folder = target;
        } else {
            folder = target.parent;
        }
        let folderPath = "";
        if (folder && !folder.isRoot()) {
            folderPath = folder.path;
        }

        this.modal = new StudyModal(this.plugin.app, cards, this.tracker, {
            folder: folderPath,
            load: (path) => this.loadFolderCards(path),
        });
        this.modal.open();
    }

    // Cards in the folder (including subfolders); null if the folder does not exist
    private async loadFolderCards(path: string): Promise<VocabCard[] | null> {
        const folder = this.cardRepository.findFolder(path);
        if (!folder) {
            return null;
        }
        return this.cardRepository.loadCards(folder);
    }
}
