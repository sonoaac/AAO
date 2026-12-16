// 3D UI icons rendered in Blender (art/blender/ui_icons.py -> public/ui/icons/<name>.webp), 12/14.
// They replace the emoji in the UI chrome so the buttons and chips match the village art.
export type IcoName = 'star' | 'flame' | 'book' | 'lock' | 'target' | 'chest' | 'hut' | 'person' | 'coin' | 'heart' | 'africa' | 'bissap';

export function Ico({ name, size = '1.25em', className = '' }: { name: IcoName; size?: string; className?: string }) {
  return (
    <img src={`/ui/icons/${name}.webp`} alt="" aria-hidden="true" draggable={false} className={`ico3d ${className}`}
      style={{ width: size, height: size, display: 'inline-block', verticalAlign: '-0.28em', objectFit: 'contain', flexShrink: 0 }} />
  );
}
