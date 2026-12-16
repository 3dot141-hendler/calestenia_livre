/**
 * Motor de bipes e sinais sonoros via Web Audio API (réplica fiel do MVP legado).
 */

let audioCtx = null;

export function ensureAudioContext() {
  try {
    if (!audioCtx) {
      const AudioContextCtor = window.AudioContext || window.webkitAudioContext;
      if (AudioContextCtor) {
        audioCtx = new AudioContextCtor();
      }
    }
    if (audioCtx && audioCtx.state === 'suspended') {
      audioCtx.resume();
    }
  } catch {
    // Dispositivo sem suporte ou bloqueado antes de interação
  }
}

export function playTone(freq = 660, duration = 0.14, type = 'sine', volume = 0.18, delay = 0) {
  try {
    ensureAudioContext();
    if (!audioCtx) return;

    const now = audioCtx.currentTime + delay;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();

    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    gain.gain.setValueAtTime(0.001, now);
    gain.gain.exponentialRampToValueAtTime(volume, now + 0.015);
    gain.gain.exponentialRampToValueAtTime(0.001, now + duration);

    osc.connect(gain);
    gain.connect(audioCtx.destination);
    osc.start(now);
    osc.stop(now + duration + 0.02);
  } catch {
    // Falha silenciosa em caso de áudio indisponível
  }
}

export const SFX = {
  start() {
    playTone(587.33, 0.11, 'triangle', 0.2, 0);
    playTone(880, 0.22, 'triangle', 0.24, 0.12);
  },
  split() {
    playTone(740, 0.12, 'sine', 0.2, 0);
    playTone(740, 0.16, 'sine', 0.2, 0.16);
  },
  tick() {
    playTone(520, 0.07, 'sine', 0.14, 0);
  },
  restEnd() {
    playTone(660, 0.12, 'triangle', 0.2, 0);
    playTone(990, 0.24, 'triangle', 0.22, 0.14);
  },
  complete() {
    playTone(523.25, 0.14, 'triangle', 0.22, 0);
    playTone(659.25, 0.14, 'triangle', 0.22, 0.15);
    playTone(783.99, 0.16, 'triangle', 0.22, 0.3);
    playTone(1046.5, 0.32, 'triangle', 0.25, 0.46);
  },
};
