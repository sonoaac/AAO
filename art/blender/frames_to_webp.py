# Pack Blender PNG frames into one looping animated WebP (12/16, the loading-screen logo).
#   python art/blender/frames_to_webp.py <frames_dir> <out.webp> [fps=24] [hold_start=8] [hold_end=14] [still.webp]
# hold_* repeat the first / last frame so the loop rests on the empty and the full logo; still = the last frame alone
# (for people who turn motion off).
import sys, glob, os
from PIL import Image
d, out = sys.argv[1], sys.argv[2]
fps = int(sys.argv[3]) if len(sys.argv) > 3 else 24
h0 = int(sys.argv[4]) if len(sys.argv) > 4 else 8
h1 = int(sys.argv[5]) if len(sys.argv) > 5 else 14
fr = [Image.open(f).convert('RGBA') for f in sorted(glob.glob(os.path.join(d, 'f_*.png')))]
seq = [fr[0]] * h0 + fr + [fr[-1]] * h1
seq[0].save(out, save_all=True, append_images=seq[1:], duration=round(1000 / fps), loop=0, quality=80, method=6, lossless=False)
print(out, len(seq), 'frames', os.path.getsize(out) // 1024, 'KB')
if len(sys.argv) > 6:
    fr[-1].save(sys.argv[6], quality=88, method=6)
    print(sys.argv[6], os.path.getsize(sys.argv[6]) // 1024, 'KB')
