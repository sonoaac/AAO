// Make / dress your character (notes/avatar-creator.md): start from a look (Sims), change skin, build, hair and
// clothes; try anything on; buy with ego earned from lessons; title and friend items unlock in the village
// (GTA-style progress you can wear). Nothing is saved until "Save"; buying keeps the item forever.
import { useMemo, useState } from 'react';
import { moneyWord } from '../live/oneWorld';
import { Avatar, Cowrie } from './Avatar';
import {
  CROP, HAIR_COLS, ITEM, ITEMS, OPTIONAL, PRESETS, TONES, TONE_NAMES, lookOwned, owns, ownsHairCol, randomLook,
  type Item, type Unlock,
} from './avatarCatalog';
import { buyItem, saveLook, updateAvatar, useAvatar, type Look, type Slot } from './avatarState';
import { TITLES } from '../game/gameState';
import { sfxChest, sfxPop } from '../game/sfx';
import './CharacterCreator.css';

type Tab = 'skin' | Slot;
const TABS: [Tab, string, string, string][] = [
  ['skin', '🖐🏿', 'Skin', 'Peau'], ['hair', '💇🏿', 'Hair', 'Cheveux'], ['top', '👕', 'Top', 'Haut'],
  ['bottom', '👖', 'Bottom', 'Bas'], ['feet', '👟', 'Feet', 'Pieds'], ['head', '🧢', 'Head', 'Tête'],
  ['neck', '📿', 'Beads', 'Perles'], ['face', '👓', 'Face', 'Visage'], ['held', '⚽', 'Hold', 'Tenir'],
];

export function CharacterCreator({ en, onDone, onSaved }: { en: boolean; onDone: () => void; onSaved?: () => void }) {
  const s = useAvatar();
  const [draft, setDraft] = useState<Look>(() => ({ ...s.look }));
  const [tab, setTab] = useState<Tab>('skin');
  const [picked, setPicked] = useState<{ kind: 'item'; id: string } | { kind: 'dye'; id: string } | null>(null);
  const [toast, setToast] = useState('');
  const canSave = lookOwned(s, draft);
  const changed = JSON.stringify(draft) !== JSON.stringify(s.look) || !s.made;

  const set = (patch: Partial<Look>) => { sfxPop(); setDraft(d => ({ ...d, ...patch })); };
  const say = (t: string) => { setToast(t); window.setTimeout(() => setToast(''), 2200); };

  const wear = (it: Item | null, slot: Slot) => {
    if (!it) { set({ [slot]: undefined } as Partial<Look>); setPicked(null); return; }
    set({ [slot]: it.id } as Partial<Look>);
    setPicked(owns(s, it) ? null : { kind: 'item', id: it.id });
  };

  const unlockText = (u: Unlock) =>
    u.kind === 'title' ? (en ? `Earn the title ${TITLES[u.title]?.[0]}` : `Obtiens le titre ${TITLES[u.title]?.[0]}`)
      : u.kind === 'friend' ? (en ? `A gift from ${u.name} at ♥♥♥` : `Un cadeau de ${u.name} à ♥♥♥`) : '';

  const buy = () => {
    if (!picked) return;
    const price = picked.kind === 'dye' ? (HAIR_COLS[picked.id].unlock as { price: number }).price
      : (ITEM[picked.id].unlock as { price: number }).price;
    if (buyItem(picked.kind === 'dye' ? 'dye_' + picked.id : picked.id, price)) {
      sfxChest(); setPicked(null); say(en ? 'Yours to keep! Ọ dị mma!' : "C'est à toi ! Ọ dị mma !");
    }
  };

  const save = () => {
    if (!canSave) return;
    saveLook(draft); sfxChest(); say(en ? 'Character saved!' : 'Personnage enregistré !'); onSaved?.();
  };

  const pickedInfo = useMemo(() => {
    if (!picked) return null;
    if (picked.kind === 'dye') {
      const c = HAIR_COLS[picked.id];
      return { name: en ? c.name[0] : c.name[1], ig: undefined, unlock: c.unlock };
    }
    const it = ITEM[picked.id];
    return { name: en ? it.name[0] : it.name[1], ig: it.ig, unlock: it.unlock };
  }, [picked, en]);
  const price = pickedInfo?.unlock.kind === 'ego' ? pickedInfo.unlock.price : 0;

  return (
    <div className="cc">
      <header className="cc-top">
        <button className="cc-icon" onClick={onDone} aria-label={en ? 'Back' : 'Retour'}>←</button>
        <h1>{s.made ? (en ? 'Your character' : 'Ton personnage') : (en ? 'Make your character' : 'Crée ton personnage')}</h1>
        <span className="cc-ego" title={en ? `${moneyWord()}: money in the language you're learning, earned from lessons` : `${moneyWord()} : l'argent dans ta langue, gagné en leçon`}>
          <Cowrie /> {s.ego}
        </span>
      </header>

      <div className="cc-stage">
        <Avatar look={draft} height={290} className="cc-me" key={draft.build + draft.tone} />
        <div className="cc-side">
          <button className="cc-round" onClick={() => { setDraft(randomLook(s)); setPicked(null); sfxPop(); }} aria-label={en ? 'Random look' : 'Look au hasard'}>🎲</button>
          <button className="cc-round" onClick={() => { setDraft({ ...s.look }); setPicked(null); }} aria-label={en ? 'Undo changes' : 'Annuler'}>↺</button>
        </div>
      </div>

      {!s.made && (
        <section className="cc-presets" aria-label={en ? 'Start from a look' : 'Pars d\'un look'}>
          <small>{en ? 'Start from a look, then change anything' : 'Pars d\'un look, puis change tout'}</small>
          <div className="cc-row">
            {PRESETS.map((p, i) => (
              <button key={i} className="cc-preset" onClick={() => { setDraft({ ...p }); setPicked(null); sfxPop(); }}>
                <Avatar look={p} height={84} />
              </button>
            ))}
          </div>
        </section>
      )}

      <nav className="cc-tabs">
        {TABS.map(([t, ico, e, f]) => (
          <button key={t} className={tab === t ? 'is-on' : ''} onClick={() => setTab(t)}>
            <span aria-hidden="true">{ico}</span>{en ? e : f}
          </button>
        ))}
      </nav>

      <section className="cc-panel">
        {tab === 'skin' && (
          <>
            <h3>{en ? 'Skin tone' : 'Teint'}</h3>
            <div className="cc-tones">
              {TONES.map((hex, i) => (
                <button key={hex} className={`cc-tone${draft.tone === i + 1 ? ' is-on' : ''}`} style={{ background: hex }}
                  onClick={() => set({ tone: i + 1 })} aria-label={en ? TONE_NAMES[i][0] : TONE_NAMES[i][1]} title={en ? TONE_NAMES[i][0] : TONE_NAMES[i][1]} />
              ))}
            </div>
            <p className="cc-note">{en ? TONE_NAMES[draft.tone - 1][0] : TONE_NAMES[draft.tone - 1][1]}</p>
            <h3>{en ? 'Body' : 'Corps'}</h3>
            <div className="cc-builds">
              {(['a', 'b'] as const).map((b, i) => (
                <button key={b} className={`cc-build${draft.build === b ? ' is-on' : ''}`} onClick={() => set({ build: b })}>
                  <Avatar look={{ ...draft, build: b, head: undefined, held: undefined }} height={110} />
                  <span>{en ? `Build ${i + 1}` : `Silhouette ${i + 1}`}</span>
                </button>
              ))}
            </div>
          </>
        )}

        {tab === 'hair' && (
          <>
            <h3>{en ? 'Colour' : 'Couleur'}</h3>
            <div className="cc-dyes">
              {Object.entries(HAIR_COLS).map(([id, c]) => {
                const mine = ownsHairCol(s, id);
                return (
                  <button key={id} className={`cc-dye${draft.hairCol === id ? ' is-on' : ''}`} onClick={() => { set({ hairCol: id }); setPicked(mine ? null : { kind: 'dye', id }); }}>
                    <i style={{ background: c.hex }} />
                    <span>{en ? c.name[0] : c.name[1]}</span>
                    {!mine && c.unlock.kind === 'ego' && <small><Cowrie size={12} /> {c.unlock.price}</small>}
                  </button>
                );
              })}
            </div>
            <h3>{en ? 'Style' : 'Coiffure'} <span className="cc-free">{en ? 'all free' : 'toutes gratuites'}</span></h3>
          </>
        )}

        {tab !== 'skin' && (
          <div className="cc-grid">
            {OPTIONAL.includes(tab) && (
              <button className={`cc-tile${!draft[tab as keyof Look] ? ' is-on' : ''}`} onClick={() => wear(null, tab)}>
                <span className="cc-none">✕</span><b>{en ? 'None' : 'Aucun'}</b>
              </button>
            )}
            {ITEMS.filter(i => i.slot === tab).map(it => {
              const mine = owns(s, it);
              const [top, h] = CROP[tab];
              const big = 92 / h;
              const on = draft[tab as keyof Look] === it.id;
              return (
                <button key={it.id} className={`cc-tile${on ? ' is-on' : ''}${mine ? '' : ' is-locked'}`} onClick={() => wear(it, tab)}>
                  <div className="cc-try">
                    <Avatar look={{ ...draft, [tab]: it.id }} height={big} style={{ marginTop: -top * big }} />
                  </div>
                  <b>{en ? it.name[0] : it.name[1]}</b>
                  {it.ig && <i className="cc-ig">{it.ig}</i>}
                  <small className="cc-tag">
                    {mine ? (it.unlock.kind === 'free' ? '' : '✓')
                      : it.unlock.kind === 'ego' ? <><Cowrie size={12} /> {it.unlock.price}</>
                      : it.unlock.kind === 'title' ? '🏷️' : '♥♥♥'}
                  </small>
                </button>
              );
            })}
          </div>
        )}
      </section>

      <footer className="cc-bar">
        {picked && pickedInfo ? (
          <div className="cc-buy">
            <div>
              <b>{pickedInfo.name}</b>{pickedInfo.ig && <i> · {pickedInfo.ig}</i>}
              <small>
                {pickedInfo.unlock.kind === 'ego'
                  ? (s.ego >= price ? (en ? 'Trying it on. Buy to keep it.' : 'Essai. Achète pour le garder.')
                    : (en ? `You need ${price - s.ego} more ${moneyWord()}: finish lessons to earn it.` : `Il te manque ${price - s.ego} ${moneyWord()} : termine des leçons.`))
                  : unlockText(pickedInfo.unlock)}
              </small>
            </div>
            {pickedInfo.unlock.kind === 'ego' && (
              <button className="cc-go" disabled={s.ego < price} onClick={buy}>
                {en ? 'Buy' : 'Acheter'} <Cowrie size={16} /> {price}
              </button>
            )}
          </div>
        ) : (
          <button className="cc-go cc-save" disabled={!canSave || !changed} onClick={save}>
            {!canSave ? (en ? 'Take off what you have not bought' : 'Retire ce que tu n\'as pas acheté')
              : changed ? (en ? 'Save character' : 'Enregistrer') : (en ? 'Saved ✓' : 'Enregistré ✓')}
          </button>
        )}
        {s.made && (
          <div className="cc-outfits">
            {s.outfits.map((o, i) => (
              <button key={i} className="cc-outfit"
                onClick={() => {
                  if (o) { setDraft({ ...o }); setPicked(null); sfxPop(); }
                  else if (canSave) { updateAvatar(st => { st.outfits[i] = { ...draft }; }); say(en ? `Saved as outfit ${i + 1}` : `Tenue ${i + 1} enregistrée`); }
                }}
                onContextMenu={e => { e.preventDefault(); if (o && canSave) updateAvatar(st => { st.outfits[i] = { ...draft }; }); }}
                aria-label={o ? (en ? `Wear outfit ${i + 1}` : `Porter la tenue ${i + 1}`) : (en ? `Save outfit ${i + 1}` : `Enregistrer la tenue ${i + 1}`)}>
                {o ? <Avatar look={o} height={40} /> : <span>+</span>}
              </button>
            ))}
          </div>
        )}
      </footer>

      {toast && <div className="cc-toast" role="status">{toast}</div>}
    </div>
  );
}
