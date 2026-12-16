// End of a lesson (game layer, notes/game-design.md): the villager you helped thanks you in the language,
// XP counts up, best combo / accuracy / new word cards, friendship heart, quest progress, and the title
// ceremony after the village head's test. Works for every language (the villager parts only show for Igbo stage 1).
import { useEffect, useState } from 'react';
import { moneyWord } from '../live/oneWorld';
import { InterfaceLanguage } from '../../types';
import { Home } from 'lucide-react';
import { wordsOf } from '../../data/langWords';
import { speakIgbo } from '../../utils/igboVoice';
import { VOICE_ON } from '../../utils/voiceSwitch';
import { packOf } from '../langpack/langPack';
import { QUEST_TEXT, TITLE_LINE, TITLES, useGame } from '../game/gameState';
import type { CastStop } from '../game/stageCast';
import { sfxFanfare } from '../game/sfx';
import { useNavigate } from 'react-router-dom';
import { Avatar, Cowrie } from '../avatar/Avatar';
import { useAvatar } from '../avatar/avatarState';
import './LessonComplete.css';
import { Ico } from '@/components/ui/Ico';

export interface LessonRecap {
  mistakes: number;
  bestCombo: number;
  newWords: string[];
  questions: number;
  host?: CastStop;
  hearts?: number;
  title?: string;
  ego?: number;
}

interface LessonCompleteProps {
  interfaceLanguage: InterfaceLanguage;
  xpEarned: number;
  onContinue: () => void;
  onBackToLanguageSelect: () => void;
  languageId?: string;
  recap?: LessonRecap | null;
}

export function LessonComplete({ interfaceLanguage, xpEarned, onContinue, onBackToLanguageSelect, languageId, recap }: LessonCompleteProps) {
  const en = interfaceLanguage === 'en';
  const game = useGame(languageId);
  const WORDS = wordsOf(languageId)?.words ?? {};
  const me = useAvatar();
  const navigate = useNavigate();
  const [xp, setXp] = useState(0);

  useEffect(() => {
    sfxFanfare();
    const t0 = performance.now();
    let raf = 0;
    const tick = (t: number) => {
      const k = Math.min(1, (t - t0) / 900);
      setXp(Math.round(xpEarned * (1 - Math.pow(1 - k, 3))));
      if (k < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [xpEarned]);

  const host = recap?.host;
  const title = recap?.title ? TITLES[recap.title] : undefined;
  const perfect = recap ? recap.mistakes === 0 : false;
  const accuracy = recap && recap.questions ? Math.round((recap.questions / (recap.questions + recap.mistakes)) * 100) : 100;
  const tLine = recap?.title ? TITLE_LINE[recap.title] : undefined;
  const thanks = tLine ? tLine[0] : host?.kind === 'chest' ? (languageId === 'igbo' ? 'Meghee akpati!' : `${host.name}!`) : (packOf(languageId)?.thanks ?? 'Daalụ!');
  const thanksGloss = tLine ? (en ? tLine[1] : tLine[2])
    : host?.kind === 'chest' ? (en ? 'Open the chest! (on the village path)' : 'Ouvre le coffre ! (sur le chemin du village)')
    : (en ? 'Thank you!' : 'Merci !');
  const sprite = host ? (host.kind === 'chest' ? `${host.sprite}_open.webp` : `${host.sprite}${host.poses ? '_cheer' : ''}.webp`) : null;

  return (
    <div className="lc">
      <div className="lc-confetti" aria-hidden="true">
        {Array.from({ length: title ? 46 : 26 }).map((_, i) => <i key={i} style={{ left: `${(i * 37) % 100}%`, animationDelay: `${(i % 9) * 0.12}s`, background: ['#e0218a', '#ffd65c', '#2bb673', '#5bc8ff', '#ff8a00'][i % 5] }} />)}
      </div>
      <div className="lc-wrap">
        <div className="lc-home">
          <button onClick={onBackToLanguageSelect} aria-label={en ? 'Home' : 'Accueil'}><Home style={{ width: 20, height: 20 }} /></button>
        </div>

        {title && (
          <div className="lc-title" role="status">
            <small>{en ? 'New title!' : 'Nouveau titre !'}</small>
            <b>🏷️ {title[0]}</b>
            <span>{en ? title[1] : title[2]}</span>
          </div>
        )}

        <div className="lc-card">
          {host && sprite ? (
            <div className="lc-host">
              <img src={sprite} alt={host.name} />
              <button className="lc-bubble" onClick={() => speakIgbo(thanks)}>
                <span className="lc-who">{host.name}</span>
                <b>{game.name && !title && host.kind !== 'chest' ? `${thanks.replace(/!$/, '')}, ${game.name}!` : thanks}</b>{VOICE_ON && ' 🔊'}
                <small>{thanksGloss}</small>
              </button>
            </div>
          ) : (
            <div className="lc-trophy">🏆</div>
          )}

          <h1 className="lc-h">{perfect ? (en ? 'Perfect lesson!' : 'Leçon parfaite !') : (en ? 'Lesson complete!' : 'Leçon terminée !')}</h1>
          <div className="lc-xp">+{xp} <small>XP</small></div>
          {!!recap?.ego && (
            <div className="lc-ego">
              {me.made && <Avatar look={me.look} height={64} />}
              <span>+{recap.ego} <Cowrie size={20} /> {moneyWord()}</span>
              <small>{en ? `${me.ego} to spend on your character` : `${me.ego} à dépenser pour ton personnage`}</small>
            </div>
          )}

          {recap && (
            <div className="lc-stats">
              <div><b><Ico name="flame" /> {recap.bestCombo}</b><small>{en ? 'best in a row' : 'meilleure série'}</small></div>
              <div><b><Ico name="target" /> {accuracy}%</b><small>{perfect ? (en ? 'no mistakes' : 'sans faute') : `${recap.mistakes} ${en ? 'to practise' : 'à revoir'}`}</small></div>
              <div><b><Ico name="book" /> +{recap.newWords.length}</b><small>{en ? 'new words' : 'nouveaux mots'}</small></div>
            </div>
          )}

          {recap && recap.newWords.length > 0 && (
            <div className="lc-words">
              {recap.newWords.slice(0, 12).map((w, i) => (
                <button key={w} style={{ animationDelay: `${0.3 + i * 0.08}s` }} onClick={() => speakIgbo(w, WORDS[w]?.say)}>
                  <b>{w}</b><small>{WORDS[w] ? (en ? WORDS[w].mean : WORDS[w].meanFr).split(/[,(]/)[0] : ''}</small>
                </button>
              ))}
            </div>
          )}

          {host?.friend && recap?.hearts !== undefined && (
            <p className="lc-friend">{'♥'.repeat(recap.hearts)}{'♡'.repeat(3 - recap.hearts)} {en ? `friendship with ${host.name}` : `amitié avec ${host.name}`}</p>
          )}

          {languageId && game.quests.length > 0 && (
            <div className="lc-quests">
              {game.quests.map(q => (
                <div key={q.id} className={q.progress >= q.target ? 'is-done' : ''}>
                  <span>{q.progress >= q.target ? '✅' : '⭐'} {(en ? QUEST_TEXT[q.kind][0] : QUEST_TEXT[q.kind][1]).replace('{n}', String(q.target)).replace(/\(s\)/, q.target > 1 ? 's' : '')}</span>
                  <small>{q.progress}/{q.target}</small>
                </div>
              ))}
            </div>
          )}

          <button className="lc-me" onClick={() => navigate('/character')}>
            {me.made ? (en ? '👕 Dress your character' : '👕 Habille ton personnage') : (en ? '✨ Make your character' : '✨ Crée ton personnage')}
          </button>
          <button className="lc-go" onClick={onContinue}>{en ? 'Continue →' : 'Continuer →'}</button>
        </div>
      </div>
    </div>
  );
}
