import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { FinishHandler, StudySession } from "../../Model/StudySession";
import { buildRounds } from "./MatchRoundService";
import { shuffle } from "../../../../Common/Utils/ArrayUtils";

// Animation time before accepting the next click
const MATCHED_DELAY_MS = 380;
const WRONG_DELAY_MS = 480;

type TileKind = "en" | "vi";

interface Tile {
    card: VocabCard;
    kind: TileKind;
    el: HTMLElement;
}

export interface MatchGameOptions {
    // All rounds matched: total words and the words matched wrongly
    onFinish: FinishHandler;
    // One pair matched correctly (used to read the word)
    onMatch: (card: VocabCard) => void;
}

// Pick a tile then a tile on the other side: a correct pair disappears (and is read aloud), a wrong one flashes red.
// After 8 pairs, move to a new round with the next 8 words.
export class MatchGame implements StudySession {
    private rounds: VocabCard[][] = [];
    private round = 0;
    private left = 0;
    private selected: Tile | null = null;
    // Ignore clicks while the wrong/correct animation is running, to avoid rapid clicking
    private busy = false;
    private wrong = new Set<VocabCard>();
    private timers: number[] = [];
    private headEl!: HTMLElement;

    constructor(
        private readonly root: HTMLElement,
        private readonly cards: VocabCard[],
        private readonly options: MatchGameOptions,
    ) {}

    // Lifecycle

    start(): void {
        this.rounds = buildRounds(this.cards);
        this.round = 0;
        this.wrong.clear();
        if (!this.rounds.length) {
            this.root.empty();
            this.root.createDiv({
                cls: "vf-done",
                text: "Cần ít nhất 2 từ có phần nghĩa để chơi ghép thẻ.",
            });
            return;
        }
        this.renderRound();
    }

    destroy(): void {
        this.timers.forEach((timer) => window.clearTimeout(timer));
        this.timers = [];
    }

    focus(): void {}

    private later(callback: () => void, ms: number): void {
        this.timers.push(window.setTimeout(callback, ms));
    }

    // UI

    private renderRound(): void {
        const cards = this.rounds[this.round];
        this.left = cards.length;
        this.selected = null;
        this.busy = false;

        this.root.empty();
        const wrap = this.root.createDiv("vf-match vf-enter");
        this.headEl = wrap.createDiv("vf-match-head");
        const grid = wrap.createDiv("vf-match-grid");

        const tiles = shuffle(
            cards.flatMap((card) => [
                {
                    card,
                    kind: "en" as const,
                },
                {
                    card,
                    kind: "vi" as const,
                },
            ]),
        );
        for (const tileData of tiles) {
            const el = grid.createEl("button", {
                cls: `vf-match-tile is-${tileData.kind}`,
            });
            el.createSpan({
                cls: "vf-match-text",
                text: tileText(tileData.card, tileData.kind),
            });
            const tile: Tile = {
                ...tileData,
                el,
            };
            el.onclick = () => this.pick(tile);
        }
        this.updateHead();
    }

    private updateHead(): void {
        const roundSize = this.rounds[this.round].length;
        const done = roundSize - this.left;
        this.headEl.setText(`Lượt ${this.round + 1}/${this.rounds.length} · ${done}/${roundSize} cặp`);
    }

    // Tile selection

    private pick(tile: Tile): void {
        if (this.busy || tile.el.hasClass("is-matched")) {
            return;
        }

        const first = this.selected;
        // Clicking the selected tile again deselects it
        if (first === tile) {
            tile.el.removeClass("is-selected");
            this.selected = null;
            return;
        }
        // Nothing selected yet, or a tile of the same side: switch selection to it
        if (!first || first.kind === tile.kind) {
            first?.el.removeClass("is-selected");
            tile.el.addClass("is-selected");
            this.selected = tile;
            return;
        }

        this.selected = null;
        this.busy = true;
        if (first.card === tile.card) {
            this.onPairMatched(first, tile);
        } else {
            this.onPairWrong(first, tile);
        }
    }

    private onPairMatched(first: Tile, second: Tile): void {
        for (const tile of [first, second]) {
            tile.el.removeClass("is-selected");
            tile.el.addClass("is-matched");
        }
        this.options.onMatch(second.card);
        this.left--;
        this.updateHead();
        this.later(() => {
            this.busy = false;
            if (this.left === 0) {
                this.nextRound();
            }
        }, MATCHED_DELAY_MS);
    }

    // Wrong: both flash red; record both words for review
    private onPairWrong(first: Tile, second: Tile): void {
        this.wrong.add(first.card);
        this.wrong.add(second.card);
        second.el.addClass("is-selected");
        for (const tile of [first, second]) {
            tile.el.addClass("is-wrong");
        }
        this.later(() => {
            for (const tile of [first, second]) {
                tile.el.removeClass("is-wrong", "is-selected");
            }
            this.busy = false;
        }, WRONG_DELAY_MS);
    }

    private nextRound(): void {
        this.round++;
        if (this.round < this.rounds.length) {
            this.renderRound();
            return;
        }
        // Filler words in the last round already appeared earlier: count each word only once
        const total = new Set(this.rounds.flat()).size;
        this.options.onFinish(total, [...this.wrong]);
    }
}

function tileText(card: VocabCard, kind: TileKind): string {
    if (kind === "en") {
        return card.word;
    }
    return card.short;
}
