// "Buy me a drink" (12/15, user: a zobo / bissap icon at the top and bottom of the pages; tapping it asks for
// $5, but it is a donation, so the giver can choose any amount up to $1,000).
// No payment code runs on this site: the button opens a hosted pay page (a Stripe Payment Link set to
// "Customers choose what to pay", suggested $5, minimum $1, maximum $1,000). Stripe cannot prefill the amount
// from the link, so the $5 / $1,000 rules live on that Payment Link. Until DONATE_URL is set the card says
// "coming soon" and nothing can be paid.
import { useEffect, useState } from 'react';
import { Ico } from '../ui/Ico';
import './DonateDrink.css';

export const DONATE_URL = 'https://buy.stripe.com/28E6oI3jm4tc1hgeUzdjO0b';
export const DONATE_SUGGESTED = 5;
export const DONATE_MAX = 1000;

const T = {
  en: {
    buy: 'Buy me a drink',
    title: 'Buy me a bissap',
    item: 'Bissap',
    what: 'Bissap (zobo in Nigeria) is a cold hibiscus drink loved all over West Africa.',
    why: '54ling is free. A bissap helps keep it free and the new lessons coming.',
    amount: `$${DONATE_SUGGESTED} suggested. You can give any amount up to $${DONATE_MAX.toLocaleString('en-US')} on the next page.`,
    pay: `Buy a bissap · $${DONATE_SUGGESTED}`,
    soon: 'Donations open soon',
    close: 'Close',
    strip: 'Enjoying 54ling? It stays free thanks to people like you.',
  },
  fr: {
    buy: 'Offre-moi un verre',
    title: 'Offre-moi un bissap',
    item: 'Bissap',
    what: "Le bissap (zobo au Nigeria) est une boisson fraîche d'hibiscus aimée dans toute l'Afrique de l'Ouest.",
    why: '54ling est gratuit. Un bissap aide à le garder gratuit et à ajouter de nouvelles leçons.',
    amount: `${DONATE_SUGGESTED} $ suggérés. Tu peux donner le montant de ton choix, jusqu'à ${DONATE_MAX} $, sur la page suivante.`,
    pay: `Offrir un bissap · ${DONATE_SUGGESTED} $`,
    soon: 'Les dons ouvrent bientôt',
    close: 'Fermer',
    strip: 'Tu aimes 54ling ? Il reste gratuit grâce à des gens comme toi.',
  },
};

const isFr = () => {
  try { return localStorage.getItem('afroslang_interface') === 'fr'; } catch { return false; }
};

function DrinkSheet({ fr, onClose }: { fr: boolean; onClose: () => void }) {
  const t = fr ? T.fr : T.en;
  useEffect(() => {
    const k = (e: KeyboardEvent) => { if (e.key === 'Escape') onClose(); };
    window.addEventListener('keydown', k);
    return () => window.removeEventListener('keydown', k);
  }, [onClose]);
  const pay = () => { if (DONATE_URL) window.open(DONATE_URL, '_blank', 'noopener,noreferrer'); };
  return (
    <div className="dd-overlay" role="dialog" aria-modal="true" aria-label={t.title} onClick={onClose}>
      <div className="dd-card" onClick={e => e.stopPropagation()}>
        <button className="dd-x" onClick={onClose} aria-label={t.close}>×</button>
        <img className="dd-hero" src="/ui/icons/bissap_lg.webp" alt="" draggable={false} />
        <h2 className="dd-title">{t.title}</h2>
        <div className="dd-item">
          <span>{t.item}</span>
          <strong>${DONATE_SUGGESTED}</strong>
        </div>
        <p className="dd-text">{t.what}</p>
        <p className="dd-text">{t.why}</p>
        <p className="dd-note">{t.amount}</p>
        <button className="dd-pay" onClick={pay} disabled={!DONATE_URL}>
          {DONATE_URL ? t.pay : t.soon}
        </button>
      </div>
    </div>
  );
}

/** Top-bar button: the bissap icon + "Buy me a drink" (icon only on small phones). */
export function DonateButton({ fr: frProp, className = '' }: { fr?: boolean; className?: string }) {
  const [open, setOpen] = useState(false);
  const fr = frProp ?? isFr();
  const t = fr ? T.fr : T.en;
  return (
    <>
      <button className={`dd-btn ${className}`} onClick={() => setOpen(true)} aria-label={t.buy} title={t.buy}>
        <Ico name="bissap" size="1.6em" />
        <span className="dd-btn-label">{t.buy}</span>
      </button>
      {open && <DrinkSheet fr={fr} onClose={() => setOpen(false)} />}
    </>
  );
}

/** Bottom-of-page strip with the same button. */
export function DonateStrip({ fr: frProp }: { fr?: boolean }) {
  const fr = frProp ?? isFr();
  return (
    <div className="dd-strip">
      <p>{(fr ? T.fr : T.en).strip}</p>
      <DonateButton fr={fr} className="dd-btn--strip" />
    </div>
  );
}
