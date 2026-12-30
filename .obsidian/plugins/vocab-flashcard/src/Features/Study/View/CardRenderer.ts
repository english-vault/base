import { App, Component, MarkdownRenderer, setIcon } from "obsidian";
import { VocabCard } from "../../Vocab/Model/VocabCard";
import { maskWord } from "../../Vocab/Service/CardContentService";
import { lookupPronunciation, toShortPos } from "../../Pronunciation/Service/PronunciationService";
import { speak } from "../../Pronunciation/Service/SpeechService";
import { VaultImageRepository } from "../Repository/VaultImageRepository";

export class CardRenderer {
    private readonly imageRepository: VaultImageRepository;

    constructor(
        private readonly app: App,
        // Component owning the rendered markdown (unloaded when the modal closes)
        private readonly component: Component,
    ) {
        this.imageRepository = new VaultImageRepository(app);
    }

    // Pronunciation

    renderSpeaker(parent: HTMLElement, word: string): void {
        const button = parent.createEl("button", {
            cls: "vf-speak clickable-icon",
            attr: {
                "aria-label": "Phát âm (S)",
            },
        });
        setIcon(button, "volume-2");
        button.onclick = (evt) => {
            evt.stopPropagation();
            speak(word);
        };
    }

    // Part of speech + IPA from the note; looked up in the online dictionary if missing
    renderPronunciation(parent: HTMLElement, card: VocabCard): void {
        const row = parent.createDiv("vf-pron");
        const posEl = row.createSpan("vf-pos");
        const ipaEl = row.createSpan("vf-ipa");

        const fill = (pos?: string, ipa?: string): void => {
            posEl.setText(pos ?? "");
            posEl.toggle(!!pos);
            ipaEl.setText(ipa ?? "");
            ipaEl.toggle(!!ipa);
        };
        fill(card.pos, card.ipa);

        if (card.reading) {
            parent.createDiv({
                cls: "vf-reading",
                text: card.reading,
            });
        }

        if (!card.pos || !card.ipa) {
            lookupPronunciation(card.word).then((found) =>
                fill(card.pos ?? toShortPos(found.pos), card.ipa ?? found.ipa),
            );
        }
    }

    // Card content

    // Image + full meaning
    renderAnswer(card: VocabCard, el: HTMLElement): void {
        this.renderImage(card, el);
        this.renderBody(card, el);
    }

    // Clue that does not reveal the answer: part of speech, image, meaning (English word masked in examples)
    renderClue(card: VocabCard, el: HTMLElement): void {
        if (card.pos) {
            el.createDiv({
                cls: "vf-pos vf-check-pos",
                text: card.pos,
            });
        }
        this.renderImage(card, el);
        this.renderBody(
            {
                ...card,
                body: maskWord(card.body, card.word),
            },
            el,
        );
    }

    // Card like the multi-column block in the note: image on the left, word + meaning on the right
    renderNoteCard(card: VocabCard, parent: HTMLElement): void {
        const cardEl = parent.createDiv("vf-note-card");
        if (card.image) {
            this.renderImage(card, cardEl.createDiv("vf-note-card-image"));
        } else {
            cardEl.addClass("is-text-only");
        }

        const textEl = cardEl.createDiv("vf-note-card-text");
        textEl.createDiv({
            cls: "vf-note-card-word",
            text: card.word,
        });
        this.renderBody(card, textEl);
    }

    renderImage(card: VocabCard, el: HTMLElement): void {
        const src = this.imageUrl(card);
        if (src) {
            el.createEl("img", {
                cls: "vf-image",
                attr: {
                    src,
                },
            });
        }
    }

    renderBody(card: VocabCard, el: HTMLElement): void {
        if (!card.body) {
            return;
        }
        MarkdownRenderer.render(this.app, card.body, el.createDiv("vf-markdown"), card.sourcePath, this.component);
    }

    // Displayable image path of the card
    imageUrl(card: VocabCard): string | null {
        return this.imageRepository.resolveImageUrl(card);
    }
}
