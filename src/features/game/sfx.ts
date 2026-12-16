// Little game sounds made with WebAudio (no files to load): right / wrong / combo / chest / fanfare / pop.
// Muted with localStorage `afroslang_sound` = off.
let ctx: AudioContext | null = null;

export const soundOn = () => localStorage.getItem('afroslang_sound') !== 'off';
export const setSound = (on: boolean) => localStorage.setItem('afroslang_sound', on ? 'on' : 'off');

function ac(): AudioContext | null {
  if (!soundOn()) return null;
  try {
    ctx = ctx ?? new (window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext)();
    if (ctx.state === 'suspended') void ctx.resume();
    return ctx;
  } catch { return null; }
}

function tone(freq: number, at: number, dur: number, type: OscillatorType = 'triangle', vol = 0.16, slide?: number) {
  const a = ac(); if (!a) return;
  const t = a.currentTime + at;
  const o = a.createOscillator(); const g = a.createGain();
  o.type = type; o.frequency.setValueAtTime(freq, t);
  if (slide) o.frequency.exponentialRampToValueAtTime(slide, t + dur);
  g.gain.setValueAtTime(0.0001, t);
  g.gain.exponentialRampToValueAtTime(vol, t + 0.012);
  g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g).connect(a.destination);
  o.start(t); o.stop(t + dur + 0.02);
}

/** Right answer; the pitch climbs with the combo (a little "talking drum" lift). */
export function sfxRight(combo = 1) {
  const up = Math.min(combo - 1, 8) * 40;
  tone(660 + up, 0, 0.12); tone(990 + up, 0.08, 0.18);
}
export function sfxWrong() { tone(220, 0, 0.22, 'sawtooth', 0.07, 150); }
export function sfxCombo() { [784, 988, 1175, 1568].forEach((f, i) => tone(f, i * 0.06, 0.14, 'square', 0.06)); }
export function sfxPop() { tone(520, 0, 0.08, 'sine', 0.14, 880); }
export function sfxChest() { [523, 659, 784, 1047, 1319].forEach((f, i) => tone(f, i * 0.07, 0.25, 'triangle', 0.12)); }
export function sfxFanfare() {
  [[523, 0], [659, 0.12], [784, 0.24], [1047, 0.4], [784, 0.56], [1047, 0.68]].forEach(([f, t]) => tone(f, t, 0.3, 'square', 0.06));
}
