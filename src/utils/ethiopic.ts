// Ge'ez (Ethiopic) -> everyday Latin for Amharic (12/17, user: "Ge'ez + Latin under it"). Same rules as
// Downloads/Afroslang_tests/amharic_dict/ethiopic.py (keep both in step). Popular spelling, not scholarly:
// ሰላም selam, እንጀራ injera, ትምህርት timhirt, መስቀል meskel, አመሰግናለሁ amesegnalehu. ä and é are both 'e', ejectives
// plain (ጠ t, ጨ ch, ቀ k, ጰ p, ጸ ts), ኘ 'gn'. The 6th order (ə) is only voiced ('i', after w 'u') to break a cluster at
// the start of a word (ልጅ lij) or before a third consonant (ትምህርት timhirt).

const ROWS: Record<number, string> = {
  0x1200: 'h', 0x1208: 'l', 0x1210: 'h', 0x1218: 'm', 0x1220: 's', 0x1228: 'r', 0x1230: 's', 0x1238: 'sh',
  0x1240: 'k', 0x1250: 'k', 0x1260: 'b', 0x1268: 'v', 0x1270: 't', 0x1278: 'ch', 0x1280: 'h', 0x1290: 'n',
  0x1298: 'gn', 0x12a0: '', 0x12a8: 'k', 0x12b8: 'h', 0x12c8: 'w', 0x12d0: '', 0x12d8: 'z', 0x12e0: 'zh',
  0x12e8: 'y', 0x12f0: 'd', 0x12f8: 'd', 0x1300: 'j', 0x1308: 'g', 0x1318: 'g', 0x1320: 't', 0x1328: 'ch',
  0x1330: 'p', 0x1338: 'ts', 0x1340: 'ts', 0x1348: 'f', 0x1350: 'p',
};
const LABIAL: Record<number, string> = { 0x1248: 'kw', 0x1258: 'kw', 0x1288: 'hw', 0x12b0: 'kw', 0x12c0: 'hw', 0x1310: 'gw' };
const VOW: (string | null)[] = ['e', 'u', 'i', 'a', 'e', null, 'o', 'wa'];
const LVOW: Record<number, string | null> = { 0: 'e', 2: 'i', 3: 'a', 4: 'e', 5: null };
const GLOTTAL = new Set([0x12a0, 0x12d0]);
const HROWS = new Set([0x1200, 0x1210, 0x1280]);

export const ETHIOPIC_RE = /[ሀ-፿]/;
export const hasEthiopic = (t?: string | null) => !!t && ETHIOPIC_RE.test(t);

function syl(ch: string): [string, string | null] | null {
  const c = ch.codePointAt(0)!;
  if (c < 0x1200 || c > 0x1357) return null;
  const k = (c - 0x1200) % 8, base = c - k;
  if (base in LABIAL) return [LABIAL[base], k in LVOW ? LVOW[k] : 'a'];
  if (!(base in ROWS)) return null;
  let v = VOW[k];
  if (GLOTTAL.has(base)) v = k === 0 ? 'a' : k === 5 ? 'i' : v;   // አ a, እ i
  if (HROWS.has(base) && k === 0) v = 'a';                          // ሀ ha
  return [ROWS[base], v];
}

function wordToLatin(w: string): string {
  const out: string[] = [];
  let k = 0, seen = false;
  for (const ch of w) {
    const s = syl(ch);
    if (!s) { out.push(ch); k = 0; seen = false; continue; }
    const [cons, v] = s;
    if (cons === '') { out.push(v ?? 'i'); k = 0; seen = true; continue; }
    k += 1;
    if ((!seen && k === 2) || k === 3) { out.push(out[out.length - 1] === 'w' ? 'u' : 'i'); k = 1; seen = true; }
    out.push(cons);
    if (v !== null) { out.push(v); k = 0; seen = true; }
  }
  return out.join('');
}

/** Ge'ez text -> everyday Latin (punctuation ። ፣ ፧ become . , ?). Other text passes through. */
export function toLatin(text: string): string {
  return text.replace(/።/g, '.').replace(/፣/g, ',').replace(/፤/g, ';').replace(/፧/g, '?').replace(/፡/g, ' ')
    .replace(/[ሀ-፿]+/g, wordToLatin);
}

/** Consonants only, doubles collapsed: "amesegnalehu" ~ "ameseginalew" ~ "ahmesugenalew" (loose typed-answer match). */
export function latinSkeleton(latin: string): string {
  return latin.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '')
    .replace(/ñ|gn|ny/g, 'n').replace(/[^a-z]/g, '').replace(/[aeiouy]/g, '').replace(/(.)\1+/g, '$1');
}
