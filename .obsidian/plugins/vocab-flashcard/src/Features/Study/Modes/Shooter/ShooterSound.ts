// Sound effects of the Shooter mode, synthesized with the Web Audio API (no audio files)

const SHOT_VOLUME = 0.04;
const SHOT_SECONDS = 0.1;
const EXPLOSION_VOLUME = 0.12;
const EXPLOSION_SECONDS = 0.45;
// Exponential ramps cannot reach 0, so fade to this instead
const SILENT = 0.0001;

let context: AudioContext | null = null;
let noiseBuffer: AudioBuffer | null = null;

// Created on first use (after a key press, so the browser allows audio)
function getContext(): AudioContext {
    if (!context) {
        context = new AudioContext();
    }
    if (context.state === "suspended") {
        void context.resume();
    }
    return context;
}

// White noise that fades out, built once and reused for every explosion
function getNoiseBuffer(ctx: AudioContext): AudioBuffer {
    if (!noiseBuffer) {
        noiseBuffer = ctx.createBuffer(1, Math.floor(ctx.sampleRate * EXPLOSION_SECONDS), ctx.sampleRate);
        const data = noiseBuffer.getChannelData(0);
        for (let i = 0; i < data.length; i++) {
            data[i] = (Math.random() * 2 - 1) * (1 - i / data.length);
        }
    }
    return noiseBuffer;
}

// Short laser "pew": a square wave sweeping down quickly
export function playShot(): void {
    const ctx = getContext();
    const now = ctx.currentTime;

    const oscillator = ctx.createOscillator();
    oscillator.type = "square";
    oscillator.frequency.setValueAtTime(1100, now);
    oscillator.frequency.exponentialRampToValueAtTime(260, now + SHOT_SECONDS);

    const gain = ctx.createGain();
    gain.gain.setValueAtTime(SHOT_VOLUME, now);
    gain.gain.exponentialRampToValueAtTime(SILENT, now + SHOT_SECONDS);

    oscillator.connect(gain).connect(ctx.destination);
    oscillator.start(now);
    oscillator.stop(now + SHOT_SECONDS);
}

// Explosion: a burst of noise through a low-pass filter that closes over time
export function playExplosion(): void {
    const ctx = getContext();
    const now = ctx.currentTime;

    const noise = ctx.createBufferSource();
    noise.buffer = getNoiseBuffer(ctx);

    const filter = ctx.createBiquadFilter();
    filter.type = "lowpass";
    filter.frequency.setValueAtTime(1800, now);
    filter.frequency.exponentialRampToValueAtTime(120, now + EXPLOSION_SECONDS);

    const gain = ctx.createGain();
    gain.gain.setValueAtTime(EXPLOSION_VOLUME, now);
    gain.gain.exponentialRampToValueAtTime(SILENT, now + EXPLOSION_SECONDS);

    noise.connect(filter).connect(gain).connect(ctx.destination);
    noise.start(now);
}
