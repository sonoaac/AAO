// ── Landing page ─────────────────────────────────────────────────────────────
// The whole first page is the drag-around Blender map of Africa (12/07: the old
// main page — hero, D3 explorer, footer — was removed; it is in git history).
// Tap a village → "Start learning" picks that language.
import { AfricaDragMap } from './AfricaDragMap';
import './LandingPage.css';
import { DonateButton } from '../support/DonateDrink';

interface LandingPageProps {
  hasStarted?: boolean;           // learner already picked a language on this device
  onContinue?: () => void;
  onSelectLanguage?: (languageId: string) => void;
  onSetPlacementScore?: (lang: string, score: number) => void;
  userProgressMap?: Record<string, { completedLessons: string[] }>;
}

export function LandingPage({ hasStarted, onContinue, onSelectLanguage, userProgressMap = {} }: LandingPageProps) {
  return (
    <div className="lp">
      <header className="lp-header">
        <div className="lp-header-left">
          <img src="/logo_glass.webp" className="lp-logo" alt="" />
          <span className="lp-brand" aria-label="54ling">
            <span className="lp-brand-54" aria-hidden="true">54</span>
            <em className="lp-brand-ling" aria-hidden="true">LING</em>
          </span>
        </div>
        <div className="lp-header-right">
          <DonateButton />
          {hasStarted && onContinue && (
            <button className="lp-btn-header-cta" onClick={onContinue}>Continue →</button>
          )}
        </div>
      </header>

      <AfricaDragMap onSelectLanguage={onSelectLanguage} userProgressMap={userProgressMap} />
    </div>
  );
}
