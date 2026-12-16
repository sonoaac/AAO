// AAO before it is unlocked (12/11: one finished lesson, any language, opens it; 12/15: locked for everyone, "coming soon", while AAO_OPEN is false).
import './LiveRoom.css';
import { AAO_OPEN } from './oneWorld';

export function WorldLocked({ en, onExit }: { en: boolean; onExit: () => void }) {
  return (
    <div className="lr as">
      <header className="lr-top">
        <button type="button" className="lr-back" onClick={onExit} aria-label={en ? 'Back' : 'Retour'}>←</button>
        <div className="lr-title"><b>AAO</b><span>{en ? 'Africa as One' : "L'Afrique unie"}</span></div>
      </header>
      <div className="as-map"><img src="/world/africa/map.webp" alt={en ? 'Map of Africa' : "Carte de l'Afrique"} draggable={false} /></div>
      <div className="as-card">
        {AAO_OPEN
          ? <p><b>{en ? 'Finish one lesson to open AAO.' : 'Termine une leçon pour ouvrir AAO.'}</b>{' '}
              {en ? 'Finish any one lesson, in any language, and you can walk the whole of Africa, meet people, work jobs and join servers.'
                : "Termine une leçon, dans n'importe quelle langue, et tu pourras parcourir toute l'Afrique, rencontrer des gens, travailler et rejoindre des serveurs."}</p>
          : <p><b>{en ? 'AAO is coming soon.' : 'AAO arrive bientôt.'}</b>{' '}
              {en ? 'Walk the whole of Africa, meet people, work jobs and join servers. For now, keep learning: it opens later.'
                : "Parcours toute l'Afrique, rencontre des gens, travaille et rejoins des serveurs. Pour l'instant, continue d'apprendre : ça ouvre plus tard."}</p>}
        <button type="button" className="lr-card-go" onClick={onExit}>{en ? 'Back to lessons' : 'Retour aux leçons'}</button>
      </div>
    </div>
  );
}
