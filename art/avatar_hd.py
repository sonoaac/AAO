"""Player character layers at full resolution (12/11, user: "remove pixel entirely ... clearest resolution").

    python art/avatar_hd.py      # art/avatar_raw/**.png (400 x 480 Blender layers) -> public/world/avatar/**.webp (+ kit.json)

Every layer keeps the Blender render's own size and soft alpha; the app stacks them in the same box, so they line up.
"""
import shutil
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'art' / 'avatar_raw'
DST = ROOT / 'public' / 'world' / 'avatar'

def main():
    pngs = sorted(SRC.rglob('*.png'))
    for p in pngs:
        out = DST / p.relative_to(SRC).with_suffix('.webp')
        out.parent.mkdir(parents=True, exist_ok=True)
        Image.open(p).convert('RGBA').save(out, 'WEBP', quality=88, alpha_quality=100, method=6)
    if (SRC / 'kit.json').exists():
        shutil.copy(SRC / 'kit.json', DST / 'kit.json')
    total = sum(f.stat().st_size for f in DST.rglob('*.webp'))
    print(f'{len(pngs)} layers, {total // 1024} KB')

if __name__ == '__main__':
    main()
