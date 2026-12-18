// Ge'ez with its Latin under it (12/17, user: Amharic = "Ge'ez + Latin under it"). gz(text) turns every run of Ethiopic
// words into <ruby>ሰላም<rt>selam</rt></ruby> (CSS .gz rt sits UNDER the script); any other text passes through untouched,
// so gz() is safe on every language's lines, options and questions.
import { Fragment, type ReactNode } from 'react';
import { hasEthiopic, toLatin } from '@/utils/ethiopic';

const RUN = /[ሀ-፿]+(?:[\s፡]+[ሀ-፿]+)*[።፣፧]?/g;

export function gz(text: string | null | undefined): ReactNode {
  if (!text || !hasEthiopic(text)) return text ?? '';
  const out: ReactNode[] = [];
  let last = 0;
  for (const m of text.matchAll(RUN)) {
    const at = m.index ?? 0;
    if (at > last) out.push(text.slice(last, at));
    out.push(<ruby className="gz" key={at}>{m[0]}<rt>{toLatin(m[0]).replace(/[.,]$/, '')}</rt></ruby>);
    last = at + m[0].length;
  }
  if (last < text.length) out.push(text.slice(last));
  return <Fragment>{out}</Fragment>;
}
