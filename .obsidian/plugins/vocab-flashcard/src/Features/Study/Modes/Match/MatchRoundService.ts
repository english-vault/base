import { VocabCard } from "../../../Vocab/Model/VocabCard";
import { shuffle } from "../../../../Common/Utils/ArrayUtils";

// Pairs per round: 4×4 grid = 8 English words + 8 Vietnamese meanings
export const PAIRS_PER_ROUND = 8;
// Each round brings in 4 new words; rounds = total words / 4 (rounded up)
const ROUND_STEP = 4;
const MIN_CARDS = 2;

// Split cards into rounds of 8 pairs (4×4 grid), rounds = total words / 4 rounded up.
// Arrange the words randomly in a ring and slide an 8-word window, shifting 4 words per round (wrapping around
// at the end): each word appears in exactly 2 consecutive rounds. Within a round, no two cards share a word or a
// meaning (it would be impossible to tell which pair is correct) — duplicates are skipped for the next card in the ring.
export function buildRounds(cards: VocabCard[]): VocabCard[][] {
    const order = shuffle(cards.filter((card) => card.short && card.word));
    const count = order.length;
    if (count < MIN_CARDS) {
        return [];
    }

    const rounds: VocabCard[][] = [];
    for (let i = 0; i < Math.ceil(count / ROUND_STEP); i++) {
        const round: VocabCard[] = [];
        for (let k = 0; k < count && round.length < PAIRS_PER_ROUND; k++) {
            const card = order[(i * ROUND_STEP + k) % count];
            if (!clashes(round, card)) {
                round.push(card);
            }
        }
        rounds.push(round);
    }
    return rounds;
}

// Card identical to, or sharing a word or meaning with, a card already in the round
function clashes(round: VocabCard[], card: VocabCard): boolean {
    return round.some(
        (other) =>
            other === card ||
            other.word.toLowerCase() === card.word.toLowerCase() ||
            other.short.toLowerCase() === card.short.toLowerCase(),
    );
}
