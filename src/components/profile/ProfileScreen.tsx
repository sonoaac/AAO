import React from 'react';
import { moneyWord } from '../../features/live/oneWorld';
import { AfricanLanguage, InterfaceLanguage, UserProgress } from '../../types';
import { getLanguageById } from '../../data/languages';
import { ProfileProgress } from './ProfileProgress';
import { useNavigate } from 'react-router-dom';
import { Avatar, Cowrie } from '../../features/avatar/Avatar';
import { useAvatar } from '../../features/avatar/avatarState';
import './ProfileScreen.css';

interface ProfileScreenProps {
  userProgressMap: Record<string, UserProgress>;
  currentLanguage: AfricanLanguage | null;
  interfaceLanguage: InterfaceLanguage;
  onBack: () => void;
  onContinueLearning: (languageId: string) => void;
  onChangeInterfaceLanguage: (lang: InterfaceLanguage) => void;
  onGoToLegal?: () => void;
}

export const ProfileScreen: React.FC<ProfileScreenProps> = ({
  userProgressMap,
  currentLanguage,
  interfaceLanguage,
  onBack,
  onContinueLearning,
  onChangeInterfaceLanguage,
  onGoToLegal,
}) => {
  const isEn = interfaceLanguage === 'en';
  const me = useAvatar();
  const navigate = useNavigate();
  const activeLanguages = Object.entries(userProgressMap)
    .filter(([, p]) => (p.completedLessons?.length ?? 0) > 0)
    .sort(([, a], [, b]) => (b.xp ?? 0) - (a.xp ?? 0));

  const resumeLanguage = currentLanguage ?? (activeLanguages[0]?.[0] as AfricanLanguage | undefined) ?? null;
  const resumeProgress = resumeLanguage ? userProgressMap[resumeLanguage] : null;
  const resumeLangMeta = resumeLanguage ? getLanguageById(resumeLanguage) : null;

  return (
    <div className="ps-screen">
      <header className="ps-header">
        <button className="ps-back-btn" onClick={onBack} aria-label={isEn ? 'Go back' : 'Retour'}>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.6" strokeLinecap="round" strokeLinejoin="round">
            <path d="M19 12H5M12 5l-7 7 7 7" />
          </svg>
        </button>
        <h1 className="ps-title">{isEn ? 'Profile' : 'Profil'}</h1>
        <button className="ps-ego" onClick={() => navigate('/character')} aria-label={`${me.ego} ${moneyWord()}`}><Cowrie /> {me.ego}</button>
      </header>

      <div className="ps-body">
        {resumeLanguage ? (
          <ProfileProgress
            languageId={resumeLanguage}
            languageName={resumeLangMeta?.name ?? resumeLanguage}
            progress={resumeProgress ?? null}
            en={isEn}
            onContinue={() => onContinueLearning(resumeLanguage)}
          />
        ) : (
          <div className="ps-empty">
            <button className="ps-me" onClick={() => navigate('/character')}>
              {me.made ? <Avatar look={me.look} height={150} /> : <span className="ps-avatar-emoji">🌍</span>}
            </button>
            <p>{isEn ? 'Pick a language to start your journey.' : 'Choisis une langue pour commencer.'}</p>
            <button className="ps-me-btn" onClick={onBack}>{isEn ? 'Choose a language' : 'Choisir une langue'}</button>
          </div>
        )}

        {/* other languages with progress */}
        {activeLanguages.length > 1 && (
          <section className="ps-section">
            <h3 className="ps-section-title">{isEn ? 'My languages' : 'Mes langues'}</h3>
            <div className="ps-list">
              {activeLanguages.map(([langId, prog]) => {
                const meta = getLanguageById(langId as AfricanLanguage);
                return (
                  <button key={langId} className="ps-row" onClick={() => onContinueLearning(langId)}>
                    <span className="ps-row-label">{meta?.name ?? langId}</span>
                    <span className="ps-row-meta">{(prog.xp ?? 0).toLocaleString()} XP</span>
                    <span className="ps-chev" aria-hidden="true">›</span>
                  </button>
                );
              })}
            </div>
          </section>
        )}

        {/* settings */}
        <section className="ps-section">
          <h3 className="ps-section-title">{isEn ? 'Settings' : 'Paramètres'}</h3>
          <div className="ps-list">
            <div className="ps-row ps-row--static">
              <span className="ps-row-label">{isEn ? 'Menu language' : 'Langue du menu'}</span>
              <div className="ps-toggle" role="group">
                {(['en', 'fr'] as const).map(l => (
                  <button key={l} className={interfaceLanguage === l ? 'is-on' : ''} aria-pressed={interfaceLanguage === l}
                    onClick={() => onChangeInterfaceLanguage(l)}>{l.toUpperCase()}</button>
                ))}
              </div>
            </div>
            <button className="ps-row" onClick={onGoToLegal}>
              <span className="ps-row-label">{isEn ? 'Privacy & terms' : 'Confidentialité et conditions'}</span>
              <span className="ps-chev" aria-hidden="true">›</span>
            </button>
          </div>
          <p className="ps-saved">🔒 {isEn ? 'Your progress is saved on this device only.' : 'Ta progression est enregistrée sur cet appareil uniquement.'}</p>
        </section>
      </div>
    </div>
  );
};
