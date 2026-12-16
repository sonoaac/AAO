// The market stall (Ahịa) on the village path (user 12/08 "add the market stall in the village").
// Mama Nkechi sells today's goods for ego. Buying is a little Igbo conversation (notes/avatar-creator.md):
//   she greets you ("Nnọọ! Gịnị ka ị chọrọ?"), you pick something, you ASK THE PRICE in Igbo ("Ego ole?",
//   asking right the first time gets 10 % off), she says the price, you buy, you thank her ("Daalụ!") and she
//   says goodbye ("Ka ọ dị! Bịa ọzọ."). Stock changes every day; one thing is today's deal (20 % off).
// Art: art/blender/market_stall.py (two layers, the trader is a character-kit avatar standing between them).
import { useMemo, useState } from 'react';
import { createPortal } from 'react-dom';
import { useNavigate } from 'react-router-dom';
import { Avatar, Cowrie } from './Avatar';
import { CROP, ITEMS, lookOwned, owns, type Item } from './avatarCatalog';
import { buyItem, saveLook, useAvatar, type Look } from './avatarState';
import { sfxChest, sfxPop, sfxRight, sfxWrong } from '../game/sfx';
import './MarketStall.css';

const TRADER: Look = { build: 'b', tone: 3, hair: 'twa', hairCol: 'black', top: 'buba', bottom: 'george', feet: 'sandals', head: 'gele_gold', neck: 'coral' };
const NAME = 'Mama Nkechi';
const STALL = '/world/avatar/stall';

// what to say (Igbo, EN, FR); the first is right for that moment
const ASK: [string, string, string][] = [
  ['Ego ole?', 'How much (money)?', 'Combien (d\'argent) ?'],
  ['Kedụ?', 'How are you?', 'Comment ça va ?'],
  ['Daalụ!', 'Thank you!', 'Merci !'],
];
const THANK: [string, string, string][] = [
  ['Daalụ!', 'Thank you!', 'Merci !'],
  ['Ego ole?', 'How much?', 'Combien ?'],
  ['Mba!', 'No!', 'Non !'],
];

function seeded(day: string) {
  let h = 2166136261;
  for (const c of day) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); }
  return () => { h = Math.imul(h ^ (h >>> 15), 2246822507); h = Math.imul(h ^ (h >>> 13), 3266489909); return ((h ^= h >>> 16) >>> 0) / 4294967296; };
}

/** Today's 4 goods: ego items, the same for everyone all day; the first is the deal. */
function todaysGoods(): { item: Item; deal: boolean }[] {
  const rnd = seeded(new Date().toDateString() + ':ahia');
  const pool = ITEMS.filter(i => i.unlock.kind === 'ego');
  const out: Item[] = [];
  while (out.length < 4 && pool.length) out.push(pool.splice(Math.floor(rnd() * pool.length), 1)[0]);
  return out.map((item, i) => ({ item, deal: i === 0 }));
}

const basePrice = (it: Item, deal: boolean) => {
  const p = it.unlock.kind === 'ego' ? it.unlock.price : 0;
  return deal ? Math.round(p * 0.8) : p;
};

type Step =
  | { at: 'greet' }
  | { at: 'ask'; item: Item; deal: boolean; tries: number; wrong?: string }
  | { at: 'price'; item: Item; deal: boolean; price: number; igbo: boolean }
  | { at: 'thank'; item: Item; wrong?: string }
  | { at: 'bye'; item: Item };

function shuffle<T>(a: T[]): T[] { return [...a].sort(() => Math.random() - 0.5); }

/** The stall standing on the village path (opens the shop). */
export function MarketStall({ en, style }: { en: boolean; style?: React.CSSProperties }) {
  const [open, setOpen] = useState(false);
  return (
    <>
      <button className="ms" style={style} onClick={() => { sfxPop(); setOpen(true); }} aria-label={en ? `Market stall: ${NAME}` : `Étal du marché : ${NAME}`}>
        <span className="ms-art">
          <img src={`${STALL}/stall_back.webp`} alt="" draggable={false} />
          <Avatar look={TRADER} height={84} className="ms-trader" />
          <img src={`${STALL}/stall_front.webp`} alt="" draggable={false} />
        </span>
        <span className="ms-name">🛍️ Ahịa<small>{NAME}</small></span>
      </button>
      {open && <MarketSheet en={en} onClose={() => setOpen(false)} />}
    </>
  );
}

export function MarketSheet({ en, onClose }: { en: boolean; onClose: () => void }) {
  const s = useAvatar();
  const navigate = useNavigate();
  const goods = useMemo(todaysGoods, []);
  const [step, setStep] = useState<Step>({ at: 'greet' });
  const ask = useMemo(() => shuffle(ASK), [step.at === 'ask' ? step.item.id : '']);   // eslint-disable-line react-hooks/exhaustive-deps
  const thank = useMemo(() => shuffle(THANK), [step.at === 'thank' ? step.item.id : '']);   // eslint-disable-line react-hooks/exhaustive-deps
  const g = (t: [string, string, string]) => (en ? t[1] : t[2]);

  // what Mama Nkechi is saying now
  const line: [string, string] = step.at === 'greet' ? ['Nnọọ! Gịnị ka ị chọrọ?', en ? 'Welcome! What would you like?' : 'Bienvenue ! Que veux-tu ?']
    : step.at === 'ask' ? (step.wrong ? ['Mba! 😄', en ? `"${step.wrong}" doesn't ask the price. Try again!` : `« ${step.wrong} » ne demande pas le prix. Essaie encore !`]
      : ['Ọ dị mma, nke a?', en ? 'Nice, this one? Ask her the price in Igbo.' : 'Joli, celui-ci ? Demande le prix en igbo.'])
    : step.at === 'price' ? [`Ọ bụ ego ${step.price}.`, en ? `It's ${step.price} ego.${step.igbo ? ' You asked in Igbo, so 10% off!' : ''}` : `C'est ${step.price} ego.${step.igbo ? ' Tu as demandé en igbo : -10 % !' : ''}`]
    : step.at === 'thank' ? (step.wrong ? ['Ehee? 🤔', en ? 'Say thank you to her in Igbo.' : 'Dis-lui merci en igbo.'] : ['Nke a bụ nke gị!', en ? 'This is yours now! What do you say?' : "C'est à toi maintenant ! Que dis-tu ?"])
    : ['Ka ọ dị! Bịa ọzọ.', en ? 'Goodbye! Come again.' : 'Au revoir ! Reviens.'];

  const pick = (item: Item, deal: boolean) => {
    sfxPop();
    if (owns(s, item)) return;
    setStep({ at: 'ask', item, deal, tries: 0 });
  };

  const say = (t: [string, string, string]) => {
    if (step.at === 'ask') {
      if (t[0] === 'Ego ole?') {
        sfxRight();
        const igbo = step.tries === 0;
        const p = basePrice(step.item, step.deal);
        setStep({ at: 'price', item: step.item, deal: step.deal, igbo, price: igbo ? Math.round(p * 0.9) : p });
      } else { sfxWrong(); setStep({ ...step, tries: step.tries + 1, wrong: t[0] }); }
    } else if (step.at === 'thank') {
      if (t[0] === 'Daalụ!') { sfxRight(); setStep({ at: 'bye', item: step.item }); }
      else { sfxWrong(); setStep({ ...step, wrong: t[0] }); }
    }
  };

  const buy = () => {
    if (step.at !== 'price') return;
    if (buyItem(step.item.id, step.price)) { sfxChest(); setStep({ at: 'thank', item: step.item }); }
  };

  const wearNow = (item: Item) => {
    if (!s.made) { onClose(); navigate('/character'); return; }
    const look = { ...s.look, [item.slot]: item.id } as Look;
    if (lookOwned({ ...s, owned: [...s.owned, item.id] }, look)) saveLook(look);
    onClose();
  };

  const tile = (item: Item, h = 92) => {
    const [top, part] = CROP[item.slot];
    const big = h / part;
    return (
      <div className="ms-try" style={{ width: h, height: h }}>
        <Avatar look={{ ...s.look, [item.slot]: item.id } as Look} height={big} style={{ marginTop: -top * big }} />
      </div>
    );
  };

  return createPortal(
    <div className="ms-back" onClick={onClose}>
      <div className="ms-sheet" role="dialog" aria-label={`Ahịa: ${NAME}`} onClick={e => e.stopPropagation()}>
        <button className="ms-x" onClick={onClose} aria-label={en ? 'Close' : 'Fermer'}>×</button>
        <div className="ms-head">
          <span className="ms-art ms-art--big">
            <img src={`${STALL}/stall_back.webp`} alt="" draggable={false} />
            <Avatar look={TRADER} height={118} className="ms-trader" />
            <img src={`${STALL}/stall_front.webp`} alt="" draggable={false} />
          </span>
          <div className="ms-bubble" key={line[0] + (step.at)}>
            <span className="ms-who">{NAME}</span>
            <b>{line[0]}</b>
            <small>{line[1]}</small>
          </div>
        </div>
        <p className="ms-ego"><Cowrie /> {s.ego} ego <small>{en ? '· earned from lessons' : '· gagné en leçon'}</small></p>

        {step.at === 'greet' && (
          <>
            <h4>{en ? "Today's goods" : 'Marchandise du jour'} <small>{en ? '(new every day)' : '(nouvelle chaque jour)'}</small></h4>
            <div className="ms-goods">
              {goods.map(({ item, deal }) => {
                const mine = owns(s, item);
                return (
                  <button key={item.id} className={`ms-good${mine ? ' is-mine' : ''}`} onClick={() => pick(item, deal)} disabled={mine}>
                    {deal && !mine && <span className="ms-deal">{en ? 'Deal −20%' : 'Promo −20 %'}</span>}
                    {tile(item)}
                    <b>{en ? item.name[0] : item.name[1]}</b>
                    {item.ig && <i>{item.ig}</i>}
                    <small>{mine ? (en ? '✓ yours' : '✓ à toi') : <><Cowrie size={12} /> {basePrice(item, deal)}</>}</small>
                  </button>
                );
              })}
            </div>
            <button className="ms-link" onClick={() => { onClose(); navigate('/character'); }}>👕 {en ? 'Open your wardrobe' : 'Ouvre ta garde-robe'}</button>
          </>
        )}

        {(step.at === 'ask' || step.at === 'thank') && (
          <>
            <div className="ms-chosen">{tile(step.item, 76)}<b>{en ? step.item.name[0] : step.item.name[1]}</b></div>
            <h4>{step.at === 'ask' ? (en ? 'Ask the price:' : 'Demande le prix :') : (en ? 'Thank her:' : 'Remercie-la :')}</h4>
            <div className="ms-say">
              {(step.at === 'ask' ? ask : thank).map(t => (
                <button key={t[0]} onClick={() => say(t)} disabled={step.wrong === t[0]}>
                  <b>{t[0]}</b><small>{step.wrong === t[0] ? g(t) : ''}</small>
                </button>
              ))}
            </div>
            {step.at === 'ask' && <button className="ms-link" onClick={() => setStep({ at: 'greet' })}>← {en ? 'Back to the goods' : 'Retour'}</button>}
          </>
        )}

        {step.at === 'price' && (
          <>
            <div className="ms-chosen">{tile(step.item, 76)}<b>{en ? step.item.name[0] : step.item.name[1]}</b></div>
            {s.ego >= step.price ? (
              <button className="ms-go" onClick={buy}>{en ? 'Buy' : 'Acheter'} <Cowrie size={16} /> {step.price}</button>
            ) : (
              <p className="ms-short">{en ? `You need ${step.price - s.ego} more ego. Finish lessons to earn it, then come back!` : `Il te manque ${step.price - s.ego} ego. Termine des leçons et reviens !`}</p>
            )}
            <button className="ms-link" onClick={() => setStep({ at: 'greet' })}>← {en ? 'Not today' : "Pas aujourd'hui"}</button>
          </>
        )}

        {step.at === 'bye' && (
          <>
            <div className="ms-chosen">{tile(step.item, 76)}<b>{en ? step.item.name[0] : step.item.name[1]}</b></div>
            <button className="ms-go" onClick={() => wearNow(step.item)}>{s.made ? (en ? 'Wear it now' : 'Le porter') : (en ? 'Make your character' : 'Crée ton personnage')} →</button>
            <button className="ms-link" onClick={() => setStep({ at: 'greet' })}>🛍️ {en ? 'Keep shopping' : 'Continuer'}</button>
          </>
        )}
      </div>
    </div>,
    document.body,
  );
}
