import { Plugin } from "obsidian";
import { addCardSpeaker } from "../Service/CardSpeakerDecorator";
import { decorateCardMeta } from "../Service/CardMetaDecorator";
import { findVocabCallouts } from "../../../Common/Utils/DomUtils";

export function registerCardDecorations(plugin: Plugin): void {
    // Speaker button to hear the pronunciation
    plugin.registerMarkdownPostProcessor((el) => {
        for (const callout of findVocabCallouts(el)) {
            addCardSpeaker(callout);
        }
    });

    // Part-of-speech label + IPA
    plugin.registerMarkdownPostProcessor((el) => {
        for (const callout of findVocabCallouts(el)) {
            decorateCardMeta(callout);
        }
    });
}
