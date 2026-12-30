import { App, TFile } from "obsidian";
import { VocabCard } from "../../Vocab/Model/VocabCard";
import { parentFolder, resolveRelativePath } from "../../../Common/Utils/PathUtils";

export class VaultImageRepository {
    constructor(private readonly app: App) {}

    // Displayable image path of the card (null if the card has no image or the file is not found)
    resolveImageUrl(card: VocabCard): string | null {
        if (!card.image) {
            return null;
        }
        const file = this.findImageFile(card.image, card.sourcePath);
        if (!file) {
            return null;
        }
        return this.app.vault.getResourcePath(file);
    }

    // Markdown links are relative to the note (`../assets/a.webp`), wiki links are a file name
    private findImageFile(link: string, sourcePath: string): TFile | null {
        const relativePath = resolveRelativePath(parentFolder(sourcePath), link);
        const relativeFile = this.app.vault.getAbstractFileByPath(relativePath);
        if (relativeFile instanceof TFile) {
            return relativeFile;
        }
        return this.app.metadataCache.getFirstLinkpathDest(link, sourcePath);
    }
}
