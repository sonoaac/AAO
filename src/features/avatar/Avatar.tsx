// The player's character: the pixel layers stacked in order (avatarCatalog.layers).
import type { CSSProperties } from 'react';
import { layers } from './avatarCatalog';
import type { Look } from './avatarState';
import './Avatar.css';

export function Avatar({ look, height = 240, className = '', style }: { look: Look; height?: number; className?: string; style?: CSSProperties }) {
  return (
    <div className={`av ${className}`} style={{ height, width: height * 100 / 120, ...style }} role="img" aria-label="Your character">
      {layers(look).map(src => <img key={src} src={src} alt="" draggable={false} />)}
    </div>
  );
}

/** A cowrie shell, the icon of ego (Igbo "money"): cowries were money here once. */
export function Cowrie({ size = 18 }: { size?: number }) {
  return (
    <svg className="av-cowrie" width={size} height={size} viewBox="0 0 16 16" aria-hidden="true" shapeRendering="crispEdges">
      <ellipse cx="8" cy="8" rx="6.2" ry="7.2" fill="#f3e6c4" stroke="#6b4a2a" strokeWidth="1.2" />
      <ellipse cx="6" cy="5.5" rx="2" ry="2.4" fill="#fffaf0" />
      <path d="M8 2.6 C 6.9 6, 6.9 10, 8 13.4 C 9.1 10, 9.1 6, 8 2.6 Z" fill="#6b4a2a" />
      {[4.4, 6.4, 8.4, 10.4].map(y => <path key={y} d={`M7.2 ${y} h-1.3 M8.8 ${y} h1.3`} stroke="#6b4a2a" strokeWidth="0.9" />)}
    </svg>
  );
}
