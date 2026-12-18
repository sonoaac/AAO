import { useEffect, useSyncExternalStore } from 'react';
import { isLanguageLoaded, loadLanguage, LESSONS_EVENT } from './index';
import type { AfricanLanguage } from '../../types';

const subscribe = (cb: () => void) => { window.addEventListener(LESSONS_EVENT, cb); return () => window.removeEventListener(LESSONS_EVENT, cb); };

/** Fetches a language's lessons (once) and re-renders when they are in. true = getStagesForLanguage(lang) is ready. */
export function useLessons(lang: AfricanLanguage | string | null | undefined): boolean {
  const l = (lang || null) as AfricanLanguage | null;
  const ready = useSyncExternalStore(subscribe, () => (l ? isLanguageLoaded(l) : true));
  useEffect(() => { if (l && !isLanguageLoaded(l)) loadLanguage(l).catch(() => { /* offline: tried again next time */ }); }, [l]);
  return ready;
}
