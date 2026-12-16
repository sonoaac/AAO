// Igbo voice recorder (user 12/07: "record my voice, use it for vocals, AI vocals are bad").
//
//   npm run record:igbo      then open http://localhost:4320 in Chrome / Edge and allow the microphone
//
// Lists everything the app says in Igbo, in lesson order: what the characters say in each lesson, the Igbo
// answers and options, the guide's praise, then every phrase and word in src/data/igboWords.ts. Record one
// at a time (R = record / stop, P = play back, ↓ / ↑ = next / previous). Each take is trimmed of silence,
// levelled and saved as public/audio/igbo/<slug>.mp3 (the raw take stays in art/voice/raw), and
// public/audio/igbo/manifest.json maps igboKey(text) → file. The app (src/utils/igboVoice.ts) plays these
// wherever a recording exists and keeps the old fallback elsewhere. Listens on 127.0.0.1 only.
import http from 'node:http';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync, unlinkSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { IGBO_WORDS, IGBO_PHRASES, breakdown, igboKey } from '../src/data/igboWords';
import { igboLessons } from '../src/data/lessons/igbo';

const ROOT = resolve(import.meta.dirname ?? __dirname, '..');
const OUT = join(ROOT, 'public', 'audio', 'igbo');
const RAW = join(ROOT, 'art', 'voice', 'raw');
const MANIFEST = join(OUT, 'manifest.json');
const PORT = 4320;
mkdirSync(OUT, { recursive: true }); mkdirSync(RAW, { recursive: true });

type Item = { key: string; text: string; mean: string; say: string; where: string };
const items: Item[] = [];
const seen = new Set<string>();
function add(text: string | undefined, where: string) {
  if (!text) return;
  const clean = text.replace(/\{name\}/g, '').replace(/[,\s]+$/, '').trim();
  const key = igboKey(clean);
  if (!key || seen.has(key)) return;
  const phrase = IGBO_PHRASES[key];
  const words = breakdown(clean, true);
  const word = IGBO_WORDS[key];
  if (!phrase && !words && !word) return;                      // not Igbo (an English option, a name…)
  seen.add(key);
  items.push({
    key, text: clean, where,
    mean: phrase?.mean ?? word?.mean ?? (words ? words.map(w => w.mean.split(/[,(]/)[0].trim()).join(' · ') : ''),
    say: word?.say ?? (words ? words.map(w => w.say).join('  ') : ''),
  });
}
for (const lesson of igboLessons) {
  for (const e of lesson.exercises.filter(x => !x.about)) {
    const where = `${lesson.title}`;
    add(e.talk?.line, where); add(e.scene?.line, where); add(e.place?.line, where); add(e.talk?.reply, where);
    add(e.correctAnswer, where); (e.options ?? []).forEach(o => add(o, where));
  }
}
['Ọ dị mma!', 'Ọma ọma!', 'Ị mere nke ọma!', 'Nwaa ọzọ!', 'Daalụ!', 'Mba!', 'Ee!', 'Nnọọ'].forEach(t => add(t, 'The guide and the characters'));
Object.keys(IGBO_PHRASES).forEach(k => add(k, 'Phrases'));
Object.keys(IGBO_WORDS).forEach(k => add(k, 'Words'));

const slug = (key: string) => {
  const ascii = key.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);
  return `${ascii || 'x'}-${createHash('sha1').update(key).digest('hex').slice(0, 6)}`;
};
const readManifest = (): Record<string, string> => (existsSync(MANIFEST) ? JSON.parse(readFileSync(MANIFEST, 'utf8')) : {});
const writeManifest = (m: Record<string, string>) => writeFileSync(MANIFEST, JSON.stringify(m, Object.keys(m).sort(), 1));

function save(key: string, body: Buffer): string {
  const name = slug(key);
  const raw = join(RAW, `${name}.webm`);
  writeFileSync(raw, body);
  // trim silence at both ends, level to -16 LUFS, mono 44.1 kHz MP3 (plays on every browser and phone)
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', raw, '-af',
    'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,' +
    'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse,loudnorm=I=-16:TP=-1.5:LRA=11',
    '-ac', '1', '-ar', '44100', '-b:a', '80k', join(OUT, `${name}.mp3`)]);
  const m = readManifest(); m[key] = `${name}.mp3`; writeManifest(m);
  return `${name}.mp3`;
}

const PAGE = readFileSync(join(ROOT, 'scripts', 'record-igbo.html'), 'utf8');

http.createServer((req, res) => {
  const url = new URL(req.url ?? '/', `http://localhost:${PORT}`);
  const send = (code: number, type: string, body: string | Buffer) => { res.writeHead(code, { 'Content-Type': type, 'Cache-Control': 'no-store' }); res.end(body); };
  try {
    if (req.method === 'GET' && url.pathname === '/') return send(200, 'text/html; charset=utf-8', PAGE);
    if (req.method === 'GET' && url.pathname === '/items') {
      const m = readManifest();
      return send(200, 'application/json', JSON.stringify(items.map(i => ({ ...i, file: m[i.key] ?? null }))));
    }
    if (req.method === 'GET' && url.pathname.startsWith('/audio/')) {
      const f = join(OUT, url.pathname.slice(7).replace(/[^\w.-]/g, ''));
      return existsSync(f) ? send(200, 'audio/mpeg', readFileSync(f)) : send(404, 'text/plain', 'no');
    }
    if (req.method === 'POST' && (url.pathname === '/save' || url.pathname === '/delete')) {
      const key = url.searchParams.get('key') ?? '';
      if (!items.some(i => i.key === key)) return send(400, 'text/plain', 'unknown item');
      if (url.pathname === '/delete') {
        const m = readManifest(); const f = m[key];
        if (f && existsSync(join(OUT, f))) unlinkSync(join(OUT, f));
        delete m[key]; writeManifest(m); return send(200, 'application/json', '{}');
      }
      const chunks: Buffer[] = [];
      req.on('data', c => chunks.push(c));
      req.on('end', () => {
        try { send(200, 'application/json', JSON.stringify({ file: save(key, Buffer.concat(chunks)) })); }
        catch (e) { send(500, 'text/plain', String(e)); }
      });
      return;
    }
    send(404, 'text/plain', 'not found');
  } catch (e) { send(500, 'text/plain', String(e)); }
}).listen(PORT, '127.0.0.1', () => {
  const done = Object.keys(readManifest()).length;
  console.log(`Igbo voice recorder: http://localhost:${PORT}  (${items.length} items, ${done} recorded)`);
});
