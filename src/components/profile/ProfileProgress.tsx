// Profile: "My progress" (user 12/08 "update my progress profile ui, mobile friendly").
// Player card (your character + name + title + level), stat tiles, the stage journey, word album,
// village friends (hearts), titles and chests. Same warm pink look as the character creator and the stall.
// Everything comes from the same local saves the game uses (UserProgress + afroslang_game_<lang> + avatar).
import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import type { AfricanLanguage, UserProgress } from '../../types';
import { getStagesForLanguage } from '../../data/lessons';
import { useLessons } from '../../data/lessons/useLessons';
import { IGBO_WORDS } from '../../data/igboWords';
import { TITLES, currentTitle, titleLadder, setLearnerName, stars, useGame } from '../../features/game/gameState';
import { castFor, type CastStop } from '../../features/game/stageCast';
import { AlbumSheet, ALBUM_NAME } from '../../features/game/GameSheets';
import { packOf } from '../../features/langpack/langPack';
import { wordsOf } from '../../data/langWords';
import { Avatar } from '../../features/avatar/Avatar';
import { useAvatar } from '../../features/avatar/avatarState';
import { PractiseWords } from './PractiseWords';
import './ProfileProgress.css';
import { Ico } from '@/components/ui/Ico';

interface Props {
  languageId: AfricanLanguage;
  languageName: string;
  progress: UserProgress | null;
  en: boolean;
  onContinue: () => void;
}

export function ProfileProgress({ languageId, languageName, progress, en, onContinue }: Props) {
  const game = useGame(languageId);
  const me = useAvatar();
  const navigate = useNavigate();
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState('');
  const [album, setAlbum] = useState(false);

  useLessons(languageId);                  // 12/18: lessons load per language; re-renders when they are in
  const done = new Set(progress?.completedLessons ?? []);
  const stages = getStagesForLanguage(languageId).filter(s => (s.lessons?.length ?? 0) > 0);
  const firstOpen = stages.findIndex(s => s.lessons.some(l => !done.has(l.id)));
  const [picked, setPicked] = useState<number | null>(null);
  const shown = picked ?? (firstOpen < 0 ? stages.length - 1 : firstOpen);

  // the village layer (Igbo for now): every stage that has a cast
  const casts: CastStop[][] = [];
  for (let i = 0; castFor(languageId, i); i++)
    for (let sec = 0; castFor(languageId, i, sec); sec++) casts.push(castFor(languageId, i, sec)!);
  const hasVillage = casts.length > 0;
  const pack = packOf(languageId);
  const hasGame = hasVillage || !!pack;          // the word album, accuracy, practise words and titles (Yoruba too, 12/11)

  const friends = new Map<string, CastStop>();
  casts.flat().forEach(c => { if (c.kind === 'villager' && c.friend && !friends.has(c.friend)) friends.set(c.friend, c); });
  const chestTotal = casts.flat().filter(c => c.kind === 'chest').length;

  const allWords = hasGame ? Object.keys(wordsOf(languageId)?.words ?? IGBO_WORDS) : [];
  const starCount = [1, 2, 3].map(n => allWords.filter(w => stars(game.words[w]) === n).length);
  const collected = starCount[0] + starCount[1] + starCount[2];

  const xp = progress?.xp ?? 0;
  const level = Math.floor(xp / 100) + 1;
  const lessons = progress?.completedLessons?.length ?? 0;
  const hearts = Object.values(game.friends).reduce((a, b) => a + b, 0);
  // accuracy from real answers (every word in every answer: right / seen), not a guess per lesson
  const seen = Object.values(game.words).reduce((a, w) => a + w.seen, 0);
  const accuracy = seen ? Math.round((Object.values(game.words).reduce((a, w) => a + w.right, 0) / seen) * 100) : null;

  const title = TITLES[currentTitle(game, languageId)];
  const saveName = () => { setLearnerName(languageId, draft); setEditing(false); };
  const stateOf = (i: number) => {
    const n = stages[i].lessons.filter(l => done.has(l.id)).length;
    return n === stages[i].lessons.length ? 'done' : i === firstOpen || n > 0 ? 'now' : 'locked';
  };
  const st = stages[shown];
  const stDone = st ? st.lessons.filter(l => done.has(l.id)).length : 0;

  return (
    <div className="pp">
      {/* ── player card ─────────────────────────────────────────── */}
      <div className="pp-hero">
        <button className="pp-me" onClick={() => navigate('/character')}
          aria-label={me.made ? (en ? 'Edit your character' : 'Modifier ton personnage') : (en ? 'Make your character' : 'Crée ton personnage')}>
          {me.made ? <Avatar look={me.look} height={168} /> : <span className="pp-me-empty">✨<small>{en ? 'Make me' : 'Crée-moi'}</small></span>}
          <span className="pp-me-edit" aria-hidden="true">👕</span>
        </button>
        <div className="pp-id">
          <span className="pp-lang">{languageName}</span>
          {editing ? (
            <form className="pp-name-edit" onSubmit={e => { e.preventDefault(); saveName(); }}>
              <input autoFocus maxLength={24} value={draft} onChange={e => setDraft(e.target.value)}
                placeholder={en ? 'Your name' : 'Ton prénom'} aria-label={en ? 'Your name' : 'Ton prénom'} />
              <button type="submit" aria-label={en ? 'Save' : 'OK'}>✓</button>
            </form>
          ) : (
            <button className="pp-name" onClick={() => { setDraft(game.name); setEditing(true); }}>
              {hasGame && <span className="pp-aha">{packOf(languageId)?.myName ?? 'Aha m bụ'}</span>}
              <b>{game.name || (en ? 'Add your name' : 'Ton prénom')}</b> <span className="pp-pen" aria-hidden="true">✏️</span>
            </button>
          )}
          {hasGame && (
            <span className="pp-title-chip" title={en ? title[1] : title[2]}>🏷️ {title[0]} <small>{en ? title[1] : title[2]}</small></span>
          )}
          <div className="pp-level">
            <span className="pp-lv">{en ? 'Lv' : 'Niv'} {level}</span>
            <div className="pp-bar pp-bar--xp" aria-label={`${xp % 100} / 100 XP`}><i style={{ transform: `scaleX(${(xp % 100) / 100})` }} /></div>
            <small>{xp % 100}/100</small>
          </div>
        </div>
      </div>

      {/* ── stat tiles ──────────────────────────────────────────── */}
      <div className="pp-tiles">
        <div className="pp-tile pp-tile--fire"><b><Ico name="flame" /> {progress?.streak ?? 0}</b><small>{en ? 'day streak' : 'jours de suite'}</small></div>
        <div className="pp-tile pp-tile--xp"><b><Ico name="star" /> {xp.toLocaleString()}</b><small>XP</small></div>
        <div className="pp-tile pp-tile--ls"><b><Ico name="book" /> {lessons}</b><small>{en ? 'lessons' : 'leçons'}</small></div>
        {hasGame
          ? <div className="pp-tile pp-tile--wd"><b><Ico name="target" /> {accuracy === null ? '–' : `${accuracy}%`}</b><small>{en ? 'accuracy' : 'précision'}</small></div>
          : <div className="pp-tile pp-tile--wd"><b>❤️ {progress?.hearts ?? 5}</b><small>{en ? 'hearts' : 'cœurs'}</small></div>}
      </div>
      {hasVillage && (
        <div className="pp-chips">
          <span>🔗 {game.bestCombo} {en ? 'best in a row' : 'meilleure série'}</span>
          <span><Ico name="heart" size="1.1em" /> {hearts} {en ? 'friendship' : 'amitié'}</span>
          <span><Ico name="chest" size="1.1em" /> {game.chests.length}/{chestTotal} {en ? 'chests' : 'coffres'}</span>
        </div>
      )}

      <button className="pp-go" onClick={onContinue}>{en ? 'Continue learning →' : 'Continuer →'}</button>

      {/* ── the journey: one dot per stage, tap to see it ───────── */}
      <section className="pp-card">
        <h3 className="pp-h">{en ? 'Your journey' : 'Ton parcours'}</h3>
        <div className="pp-road" role="tablist">
          {stages.map((s, i) => {
            const state = stateOf(i);
            return (
              <button key={s.id} role="tab" aria-selected={i === shown}
                className={`pp-dot pp-dot--${state}${i === shown ? ' is-on' : ''}`}
                onClick={() => setPicked(i)} aria-label={`${i + 1}. ${en ? s.title : (s.titleFr || s.title)}`}>
                {state === 'done' ? '✓' : state === 'locked' ? <Ico name="lock" size="1.3em" /> : i + 1}
              </button>
            );
          })}
        </div>
        {st && (
          <div className={`pp-stage pp-stage--${stateOf(shown)}`}>
            <div className="pp-row">
              <b>{shown + 1}. {en ? st.title : (st.titleFr || st.title)}</b>
              <small>{stDone}/{st.lessons.length}</small>
            </div>
            <div className="pp-bar"><i style={{ transform: `scaleX(${((stDone / st.lessons.length) * 100) / 100})` }} /></div>
            <small className="pp-stage-note">
              {stateOf(shown) === 'done' ? (en ? 'Finished! 🎉' : 'Terminé ! 🎉')
                : stateOf(shown) === 'locked' ? (en ? 'Finish the stages before to open it.' : 'Termine les étapes d\'avant pour l\'ouvrir.')
                : (en ? `${st.lessons.length - stDone} lessons to go` : `encore ${st.lessons.length - stDone} leçons`)}
            </small>
          </div>
        )}
      </section>

      {hasGame && (
        <>
          {/* ── words to practise (was the old analytics page's "areas for improvement") ── */}
          <PractiseWords languageId={languageId} game={game} en={en} />

          {/* ── word album ───────────────────────────────────── */}
          <button className="pp-card pp-album" onClick={() => setAlbum(true)}>
            <h3 className="pp-h">{en ? 'Word album' : 'Album de mots'} <span className="pp-h-ig">{ALBUM_NAME[languageId] ?? 'Akwụkwọ Okwu'}</span></h3>
            <div className="pp-row">
              <b>{collected} / {allWords.length} {en ? 'words' : 'mots'}</b>
              <small className="pp-open">{en ? 'Open ›' : 'Ouvrir ›'}</small>
            </div>
            <div className="pp-bar pp-bar--gold"><i style={{ transform: `scaleX(${(allWords.length ? (collected / allWords.length) * 100 : 0) / 100})` }} /></div>
            <div className="pp-stars">
              <span>★ {starCount[0]}</span><span>★★ {starCount[1]}</span><span>★★★ {starCount[2]}</span>
            </div>
          </button>

          {/* ── friends ──────────────────────────────────────── */}
          {hasVillage && <section className="pp-card">
            <h3 className="pp-h">{en ? 'Village friends' : 'Amis du village'}</h3>
            <div className="pp-friends">
              {[...friends.entries()].map(([id, c]) => {
                const h = game.friends[id] ?? 0;
                return (
                  <div key={id} className={`pp-friend${h ? '' : ' pp-friend--new'}`}>
                    <img src={`${c.sprite}.webp`} alt="" draggable={false} />
                    <b>{h ? c.name : '???'}</b>
                    <span className="pp-hearts" aria-label={`${h} / 3`}>{'♥'.repeat(h)}{'♡'.repeat(3 - h)}</span>
                  </div>
                );
              })}
            </div>
          </section>}

          {/* ── titles ladder ────────────────────────────────── */}
          <section className="pp-card">
            <h3 className="pp-h">{en ? 'Titles' : 'Titres'}</h3>
            <div className="pp-titles">
              {titleLadder(languageId).map((t, ti) => {
                const got = ti === 0 || game.titles.includes(t);
                return (
                  <div key={t} className={`pp-tl${got ? ' pp-tl--got' : ''}`}>
                    <span aria-hidden="true">{got ? '🏷️' : '🔒'}</span>
                    <b>{TITLES[t][0]}</b>
                    <small>{en ? TITLES[t][1] : TITLES[t][2]}</small>
                  </div>
                );
              })}
            </div>
          </section>
        </>
      )}

      {album && <AlbumSheet languageId={languageId} en={en} onClose={() => setAlbum(false)} />}
    </div>
  );
}
