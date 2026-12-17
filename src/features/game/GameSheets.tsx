// Daily quests + the word album (Akwụkwọ Okwu), shown as bottom sheets over the path (notes/game-design.md).
import { useState } from 'react';
import { createPortal } from 'react-dom';
import { IGBO_WORDS as IGBO_IG } from '../../data/igboWords';
import { wordsOf } from '../../data/langWords';

/** The word album's name in each language (native review). */
export const ALBUM_NAME: Record<string, string> = { igbo: 'Akwụkwọ Okwu', yoruba: 'Ìwé Ọ̀rọ̀', hausa: 'Littafin Kalmomi', swahili: 'Kitabu cha Maneno', zulu: 'Incwadi Yamagama', twi: 'Nsɛmfua Nwoma', lingala: 'Buku ya Maloba', shona: 'Bhuku reMashoko', chichewa: 'Buku la Mawu', wolof: 'Téereb Baat' };
import { speakIgbo } from '../../utils/igboVoice';
import { VOICE_ON } from '../../utils/voiceSwitch';
import { claimQuest, QUEST_TEXT, stars, useGame } from './gameState';
import { sfxChest } from './sfx';
import './VillageStreet.css';
import './GameSheets.css';
import { Ico } from '@/components/ui/Ico';

function Sheet({ title, onClose, en, children }: { title: string; onClose: () => void; en: boolean; children: React.ReactNode }) {
  return createPortal(
    <div className="vs-sheet-back" onClick={onClose}>
      <div className="vs-sheet gs-sheet" role="dialog" aria-label={title} onClick={e => e.stopPropagation()}>
        <button className="vs-x" onClick={onClose} aria-label={en ? 'Close' : 'Fermer'}>×</button>
        <h3 className="gs-title">{title}</h3>
        {children}
      </div>
    </div>,
    document.body,
  );
}

export function QuestsSheet({ languageId, en, streak, onClose, onBonusXp }: {
  languageId: string; en: boolean; streak: number; onClose: () => void; onBonusXp?: (xp: number) => void;
}) {
  const g = useGame(languageId);
  const [popped, setPopped] = useState<string | null>(null);
  const hoursLeft = 24 - new Date().getHours();
  return (
    <Sheet title={en ? "Today's quests" : 'Quêtes du jour'} onClose={onClose} en={en}>
      <p className="gs-sub"><Ico name="flame" /> {streak} {en ? 'day streak' : 'jours de suite'} · {en ? `new quests in ${hoursLeft} h` : `nouvelles quêtes dans ${hoursLeft} h`}</p>
      <div className="gs-quests">
        {g.quests.map(q => {
          const done = q.progress >= q.target;
          const text = (en ? QUEST_TEXT[q.kind][0] : QUEST_TEXT[q.kind][1]).replace('{n}', String(q.target)).replace(/\(s\)/, q.target > 1 ? 's' : '');
          return (
            <div key={q.id} className={`gs-quest${q.claimed ? ' is-claimed' : done ? ' is-done' : ''}`}>
              <div className="gs-quest-main">
                <b>{text}</b>
                <div className="gs-bar"><i style={{ transform: `scaleX(${((q.progress / q.target) * 100) / 100})` }} /></div>
                <small>{q.progress}/{q.target}</small>
              </div>
              {q.claimed ? <span className="gs-claimed">✓</span> : (
                <button className={`gs-chest${popped === q.id ? ' vs-shake' : ''}`} disabled={!done}
                  onClick={() => { const xp = claimQuest(languageId, q.id); if (xp) { sfxChest(); setPopped(q.id); onBonusXp?.(xp); } }}
                  aria-label={en ? `Open: +${q.xp} XP` : `Ouvrir : +${q.xp} XP`}>
                  <img src={`/world/igbo/items/akpati.webp`} alt="" />
                  <small>+{q.xp} XP</small>
                </button>
              )}
            </div>
          );
        })}
      </div>
    </Sheet>
  );
}

export function AlbumSheet({ languageId, en, onClose }: { languageId: string; en: boolean; onClose: () => void }) {
  const g = useGame(languageId);
  const IGBO_WORDS = wordsOf(languageId)?.words ?? IGBO_IG;
  const all = Object.keys(IGBO_WORDS);
  const got = all.filter(w => stars(g.words[w]) > 0)
    .sort((a, b) => stars(g.words[b]) - stars(g.words[a]) || a.localeCompare(b));
  const [show, setShow] = useState<string | null>(null);
  return (
    <Sheet title={ALBUM_NAME[languageId] ?? 'Akwụkwọ Okwu'} onClose={onClose} en={en}>
      <p className="gs-sub">{en ? 'Your word album' : 'Ton album de mots'} · {got.length} / {all.length} {en ? 'words collected' : 'mots collectés'} · ★ {en ? 'right once' : 'juste 1 fois'} · ★★ 3× · ★★★ 7×</p>
      <div className="gs-bar gs-bar--big"><i style={{ transform: `scaleX(${((got.length / all.length) * 100) / 100})` }} /></div>
      {got.length === 0 && <p className="gs-empty">{en ? 'Answer questions right to collect word cards.' : 'Réponds juste pour collectionner des cartes.'}</p>}
      <div className="gs-cards">
        {got.map(w => {
          const s = stars(g.words[w]);
          const info = IGBO_WORDS[w];
          return (
            <button key={w} className={`gs-card gs-card--${s}`} onClick={() => { setShow(show === w ? null : w); if (VOICE_ON) void speakIgbo(w, info.say); }}>
              <b>{w}</b>
              <span className="gs-stars">{'★'.repeat(s)}{'☆'.repeat(3 - s)}</span>
              {show === w ? <small>{en ? info.mean : info.meanFr}<br /><i>{info.say}</i></small> : <small>{(en ? info.mean : info.meanFr).split(/[,(]/)[0]}</small>}
            </button>
          );
        })}
        {all.length - got.length > 0 && Array.from({ length: Math.min(6, all.length - got.length) }).map((_, i) => (
          <div key={`x${i}`} className="gs-card gs-card--locked" aria-hidden="true"><b>?</b></div>
        ))}
      </div>
    </Sheet>
  );
}
