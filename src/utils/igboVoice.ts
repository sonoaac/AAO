// Real recorded voices for Igbo (user 12/07: "record my voice, use it for vocals, AI vocals are bad").
// Recordings are made with `npm run record:igbo` (scripts/record-igbo.ts) and saved as
// public/audio/igbo/<slug>.mp3 + manifest.json { "<igboKey(text)>": "<slug>.mp3" }.
// speakIgbo(text): the recording of the whole phrase if there is one, else the recordings of its words one
// after another, else the old fallback (the en-US voice reading the say-it guide). No recordings = old behaviour.
import { breakdown, igboKey } from '../data/igboWords';
import { recordListen } from '../features/game/gameState';
import { VOICE_ON } from './voiceSwitch';
export { VOICE_ON };

const DIR = '/audio/igbo/';
let manifest: Record<string, string> = {};
let loading: Promise<void> | null = null;
let current: HTMLAudioElement | null = null;
let queueToken = 0;

export function loadVoices(): Promise<void> {
  if (!loading) {
    loading = fetch(`${DIR}manifest.json`, { cache: 'no-cache' })
      .then(r => (r.ok ? r.json() : {}))
      .then((m: unknown) => { manifest = m && typeof m === 'object' ? (m as Record<string, string>) : {}; })
      .catch(() => { manifest = {}; });
  }
  return loading;
}

/** The recorded file(s) for a text, or null when it can't be said with real recordings. */
export function voiceFiles(text: string): string[] | null {
  const key = igboKey(text.replace(/\{name\}/g, ''));
  if (!key) return null;
  if (manifest[key]) return [manifest[key]];
  const files = key.split(' ').map(w => manifest[w]);
  return files.length && files.every(Boolean) ? files : null;
}

export function stopVoice() {
  queueToken++;
  if (current) { current.pause(); current = null; }
  if ('speechSynthesis' in window) window.speechSynthesis.cancel();
}

function playFiles(files: string[]) {
  const token = ++queueToken;
  let i = 0;
  const next = () => {
    if (token !== queueToken || i >= files.length) return;
    const a = new Audio(DIR + files[i++]);
    current = a;
    a.onended = () => window.setTimeout(next, 90);          // a breath between words
    a.play().catch(() => { /* autoplay blocked or file missing: stay silent */ });
  };
  next();
}

function ttsGuide(sayText: string) {
  if (!('speechSynthesis' in window)) return;
  const u = new SpeechSynthesisUtterance(sayText.replace(/\(.*?\)/g, '').replace(/-/g, ' ').toLowerCase().trim());
  u.lang = 'en-US'; u.rate = 0.8;
  window.speechSynthesis.speak(u);
}

/** Say Igbo text: a real recording if one exists, else the en-US reading of its say-it guide. */
export async function speakIgbo(text: string, sayGuide?: string) {
  if (!VOICE_ON) return;
  stopVoice();
  recordListen('igbo');                                     // daily quest "tap 🔊 n times"
  await loadVoices();
  const files = voiceFiles(text);
  if (files) { playFiles(files); return; }
  const words = breakdown(text, true);
  ttsGuide(sayGuide ?? (words ? words.map(w => w.say).join(' ') : text));
}

/** For exercises shared by every language: play a recording when this exact text has one, else run `fallback`. */
export async function playRecordedOr(text: string, fallback: () => void) {
  if (!VOICE_ON) return;
  await loadVoices();
  const key = igboKey(text);
  if (manifest[key]) { stopVoice(); playFiles([manifest[key]]); return; }
  fallback();
}

/** Speak only when a real recording exists (used when something talks without being asked, e.g. a villager
 *  you tap): the robot fallback is fine on a 🔊 tap, not as a surprise. */
export async function speakIgboIfRecorded(text: string) {
  if (!VOICE_ON) return;
  await loadVoices();
  if (voiceFiles(text)) await speakIgbo(text);
}
