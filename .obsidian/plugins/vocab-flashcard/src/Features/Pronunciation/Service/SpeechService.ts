const ENGLISH_LANG = "en-US";
const VIETNAMESE_LANG = "vi-VN";
const SPEECH_RATE = 0.9;
// Pause between two looped readings
const LOOP_PAUSE_MS = 900;

// Incremented on every stop, so an old reading loop knows it has been cancelled
let loopId = 0;

// Stop everything being read, including the reading loop
export function stopSpeaking(): void {
    loopId++;
    speechSynthesis.cancel();
}

// Read a word with an English voice
export function speak(word: string): void {
    stopSpeaking();
    speechSynthesis.speak(createUtterance(word, ENGLISH_LANG));
}

// Read the English sentence then the Vietnamese translation, repeating until
// stopSpeaking() or speak()/speakLoop() is called again (Advanced typing).
export function speakLoop(english: string, vietnamese: string): void {
    stopSpeaking();
    const id = loopId;

    const parts = [createUtterance(english, ENGLISH_LANG)];
    if (vietnamese) {
        parts.push(createUtterance(vietnamese, VIETNAMESE_LANG));
    }

    const play = (index: number): void => {
        if (id !== loopId) {
            return;
        }
        if (index === parts.length) {
            window.setTimeout(() => play(0), LOOP_PAUSE_MS);
            return;
        }
        // When cancelled, cancel() fires error/end; loopId is checked at the start of play() to stop the loop
        parts[index].onend = () => play(index + 1);
        parts[index].onerror = () => {
            if (id === loopId) {
                play(index + 1);
            }
        };
        speechSynthesis.speak(parts[index]);
    };

    play(0);
}

function createUtterance(text: string, lang: string): SpeechSynthesisUtterance {
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = lang;
    utterance.rate = SPEECH_RATE;
    return utterance;
}
