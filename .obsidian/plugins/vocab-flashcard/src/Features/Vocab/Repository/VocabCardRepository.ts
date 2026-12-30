import { TAbstractFile, TFile, TFolder, Vault } from "obsidian";
import { VocabCard } from "../Model/VocabCard";
import { VOCAB_CARD_START_RE } from "../Constants/VocabPatterns";
import { parseVocab } from "../Service/VocabParserService";

export class VocabCardRepository {
    constructor(private readonly vault: Vault) {}

    // All cards in a note, or in a whole folder (including subfolders)
    async loadCards(target: TAbstractFile): Promise<VocabCard[]> {
        const cards: VocabCard[] = [];
        for (const file of collectMarkdownFiles(target)) {
            cards.push(...parseVocab(await this.vault.cachedRead(file), file.path));
        }
        return cards;
    }

    // Folder at the path; "" is the vault root. Returns null if it is not a folder
    findFolder(path: string): TFolder | null {
        let found: TAbstractFile | null;
        if (path) {
            found = this.vault.getAbstractFileByPath(path);
        } else {
            found = this.vault.getRoot();
        }

        if (found instanceof TFolder) {
            return found;
        }
        return null;
    }

    // Count every `> [!vocab]` card in the vault (including cards without a meaning)
    async countVocabCards(): Promise<number> {
        let count = 0;
        for (const file of this.vault.getMarkdownFiles()) {
            count += (await this.vault.cachedRead(file)).match(VOCAB_CARD_START_RE)?.length ?? 0;
        }
        return count;
    }
}

// Every .md file in the note / folder (recursive)
function collectMarkdownFiles(target: TAbstractFile): TFile[] {
    if (target instanceof TFile) {
        if (target.extension === "md") {
            return [target];
        }
        return [];
    }
    if (target instanceof TFolder) {
        return target.children.flatMap(collectMarkdownFiles);
    }
    return [];
}
