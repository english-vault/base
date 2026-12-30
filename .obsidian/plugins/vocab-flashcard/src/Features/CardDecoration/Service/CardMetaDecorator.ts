import { POS_FULL_NAMES } from "../../Vocab/Constants/PartOfSpeech";
import { RENDERED_META_RE } from "../../Vocab/Constants/VocabPatterns";

export function decorateCardMeta(callout: HTMLElement): void {
    const content = callout.querySelector<HTMLElement>(":scope > .callout-content");
    if (!content || content.querySelector(":scope > .vf-meta")) {
        return;
    }

    for (const paragraph of Array.from(content.querySelectorAll<HTMLElement>(":scope > p"))) {
        const first = paragraph.firstChild;
        let match: RegExpMatchArray | null | undefined = null;
        if (first?.nodeType === Node.TEXT_NODE) {
            match = first.textContent?.trim().match(RENDERED_META_RE);
        }
        if (!match) {
            continue;
        }

        content.insertBefore(createMetaRow(match[1], match[2]), paragraph);
        removeMetaLine(paragraph, first!);
        return;
    }
}

function createMetaRow(pos: string, ipa: string | undefined): HTMLElement {
    const meta = createDiv({
        cls: "vf-meta",
    });
    meta.createSpan({
        cls: "vf-pos",
        text: POS_FULL_NAMES[pos],
        attr: {
            "data-pos": pos,
        },
    });
    if (ipa) {
        meta.createSpan({
            cls: "vf-ipa",
            text: ipa,
        });
    }
    return meta;
}

// Remove the meta line from the paragraph, including the <br> separating it from the meaning line
function removeMetaLine(paragraph: HTMLElement, metaNode: ChildNode): void {
    metaNode.remove();
    while (isLeadingBreakOrBlank(paragraph.firstChild)) {
        paragraph.firstChild!.remove();
    }
    if (!paragraph.hasChildNodes()) {
        paragraph.remove();
    }
}

function isLeadingBreakOrBlank(node: ChildNode | null): boolean {
    if (node?.nodeName === "BR") {
        return true;
    }
    return node?.nodeType === Node.TEXT_NODE && !node.textContent?.trim();
}
