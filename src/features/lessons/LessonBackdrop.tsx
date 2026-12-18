// ── Lesson backdrop ──────────────────────────────────────────────────────────
// Behind every lesson page: an eye-level view across Igboland (12/07, after research — see
// art/IGBO_RESEARCH.md). Layers, all Blender renders, a few dozen KB each:
//   far.webp       sky, Udi-plateau hills, oil palms, yam-mound farms, red laterite road (every stage)
//   stage_N.webp   that stage's place from the village (square, obi, compound, shop, market, kitchen, festival)
//   sprites        the people of that place, moved by CSS only (dance frames, masquerade sway, breathing)
// Igbo and Yoruba (12/11, art/blender/yoruba_backdrops.py: granite inselbergs, rust zinc roofs, the Yoruba places)
// Hausa (12/13, hausa_backdrops.py: Kano plain, red mud + zanko) Swahili (12/13, swahili_backdrops.py: Lamu coast) and Zulu (12/14, zulu_backdrops.py: KwaZulu-Natal hills) and Twi (12/14, twi_backdrops.py: Asante forest town) and Lingala (12/14, lingala_backdrops.py: Kinshasa quarter) and Shona (12/14, shona_backdrops.py: Masvingo village) and Chichewa (12/15, chichewa_backdrops.py: Salima lakeshore) and Wolof (12/16, wolof_backdrops.py: Dakar neighbourhood) and Somali (12/16, somali_backdrops.py: Marka-style coast town), Mooré (12/17) and Amharic (12/18, amharic_backdrops.py: highland town) have one; other languages render nothing.
import './LessonBackdrop.css';

type Sprite = { src: string; alt?: string; x: number; h: number; anim: 'idle' | 'dance' | 'sway'; flip?: boolean; delay?: number };

const BASE: Record<string, string> = { igbo: '/world/igbo/backdrop', yoruba: '/world/yoruba/backdrop', hausa: '/world/hausa/backdrop', swahili: '/world/swahili/backdrop', zulu: '/world/zulu/backdrop', twi: '/world/twi/backdrop', lingala: '/world/lingala/backdrop', shona: '/world/shona/backdrop', chichewa: '/world/chichewa/backdrop', wolof: '/world/wolof/backdrop', somali: '/world/somali/backdrop', moore: '/world/moore/backdrop', amharic: '/world/amharic/backdrop' };
// x = horizontal centre (% of the backdrop), h = height (% of the backdrop)
const PEOPLE: Sprite[][] = [
  /* 1 square: elders greet under the big tree */   [{ src: 'elder', x: 38, h: 34, anim: 'idle' }, { src: 'woman', x: 45, h: 32, anim: 'idle', flip: true, delay: 0.8 }],
  /* 2 obi: the elder receives guests (kola) */      [{ src: 'elder', x: 43, h: 35, anim: 'idle' }],
  /* 3 compound: family at the gate */                [{ src: 'woman', x: 38, h: 33, anim: 'idle' }, { src: 'elder', x: 45, h: 34, anim: 'idle', flip: true, delay: 1.1 }],
  /* 4 shop */                                        [{ src: 'woman', x: 43, h: 33, anim: 'idle' }],
  /* 5 Nkwọ market */                                 [{ src: 'woman', x: 37, h: 33, anim: 'idle' }, { src: 'elder', x: 44, h: 34, anim: 'idle', flip: true, delay: 0.6 }],
  /* 6 kitchen (usekwu) */                            [{ src: 'woman', x: 43, h: 33, anim: 'idle' }],
  /* 7 New Yam festival: Atilogwu + Mmanwu */         [{ src: 'dancer', x: 33, h: 35, anim: 'dance' }, { src: 'mmanwu', x: 42, h: 44, anim: 'sway' }, { src: 'dancer', x: 51, h: 35, anim: 'dance', flip: true, delay: 0.3 }],
];

/** Yoruba: same places and spots, with the Egúngún instead of the Mmanwu at the festival. */
const PEOPLE_YO: Sprite[][] = PEOPLE.map((row, i) => (i === 6
  ? [{ src: 'dancer', x: 33, h: 35, anim: 'dance' }, { src: 'egungun', x: 42, h: 44, anim: 'sway' }, { src: 'dancer', x: 51, h: 35, anim: 'dance', flip: true, delay: 0.3 }]
  : row));

/** Hausa (12/13, art/blender/hausa_backdrops.py): no masquerade; at the Durbar the elder stands between Sani's dancers. */
const PEOPLE_HA: Sprite[][] = PEOPLE.map((row, i) => (i === 6
  ? [{ src: 'dancer', x: 33, h: 35, anim: 'dance' }, { src: 'elder', x: 42, h: 35, anim: 'idle', delay: 0.5 }, { src: 'dancer', x: 51, h: 35, anim: 'dance', flip: true, delay: 0.3 }]
  : row));

export function LessonBackdrop({ languageId, stageId }: { languageId: string; stageId: string }) {
  const IGBO = BASE[languageId];
  if (!IGBO) return null;
  const people = languageId === 'yoruba' ? PEOPLE_YO : (languageId === 'hausa' || languageId === 'swahili' || languageId === 'zulu' || languageId === 'twi' || languageId === 'lingala' || languageId === 'shona' || languageId === 'chichewa' || languageId === 'wolof' || languageId === 'somali' || languageId === 'moore' || languageId === 'amharic') ? PEOPLE_HA : PEOPLE;   // Swahili + Zulu: no masquerade either, the drummers' dancers
  // localStorage 'afroslang_dev_backdrop' = 1..7 forces a stage (to check the art without playing that far)
  const forced = typeof localStorage !== 'undefined' ? parseInt(localStorage.getItem('afroslang_dev_backdrop') || '', 10) : NaN;
  const n = Math.min(7, Math.max(1, forced || parseInt(stageId.split('-').pop() || '1', 10) || 1));
  return (
    <div className="lbd" aria-hidden="true">
      <div className="lbd-box">
        <img className="lbd-far" src={`${IGBO}/far.webp`} alt="" draggable={false} />
        <i className="lbd-cloud lbd-cloud--1" /><i className="lbd-cloud lbd-cloud--2" /><i className="lbd-cloud lbd-cloud--3" />
        <img className="lbd-stage" src={`${IGBO}/stage_${n}.webp`} alt="" draggable={false} />
        {people[n - 1].map((p, i) => (
          <div key={i} className={`lbd-person lbd-person--${p.anim}${p.flip ? ' lbd-person--flip' : ''}`}
               style={{ left: `${p.x}%`, height: `${p.h}%`, animationDelay: `${p.delay ?? 0}s` }}>
            {p.anim === 'idle' ? (
              <img src={`${IGBO}/${p.src}.webp`} alt="" draggable={false} style={{ animationDelay: `${p.delay ?? 0}s` }} />
            ) : (
              <>
                <img className="lbd-frame lbd-frame--a" src={`${IGBO}/${p.src}_a.webp`} alt="" draggable={false} style={{ animationDelay: `${p.delay ?? 0}s` }} />
                <img className="lbd-frame lbd-frame--b" src={`${IGBO}/${p.src}_b.webp`} alt="" draggable={false} style={{ animationDelay: `${p.delay ?? 0}s` }} />
              </>
            )}
          </div>
        ))}
      </div>
      <div className="lbd-fade" />
    </div>
  );
}
