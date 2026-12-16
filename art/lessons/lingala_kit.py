"""Lingala lesson kit (12/14, notes/lingala-plan.md): the Yoruba kit (yoruba_kit.py, itself the Igbo blueprint) with the
Lingala cast, greetings, file names and question wording patched in. Same exercise builders, lesson shapes and writer.
Roles: woman = Esengo, ugo = Kiese, elder = Koko Ndombe, obinna = Fiston (the mbonda drummer). The lessons mirror the IGBO stages lesson for lesson (user 12/14).
A patch = (old, new); a missing old text stops the run, so a change in yoruba_kit.py can't silently break Lingala.
Rules: English options plain ASCII and never made only of Lingala words; every Lingala word used must be in src/data/lingalaWords.ts. No colons inside Lingala lines. Every line needs native review."""
from pathlib import Path

_SRC = (Path(__file__).resolve().parent / 'yoruba_kit.py').read_text(encoding='utf-8')
PATCHES = [
    ("TS = ROOT / 'src' / 'data' / 'lessons' / 'yoruba.ts'", "TS = ROOT / 'src' / 'data' / 'lessons' / 'lingala.ts'"),
    ("CASTS = ROOT / 'src' / 'features' / 'game' / 'yorubaCasts.json'", "CASTS = ROOT / 'src' / 'features' / 'game' / 'lingalaCasts.json'"),
    ("WHO = {'woman': 'Bísí', 'ada': 'Bísí', 'ugo': 'Túndé', 'elder': 'Olóyè Àjàyí', 'obinna': 'Kúnlé'}",
     "WHO = {'woman': 'Esengo', 'ada': 'Esengo', 'ugo': 'Kiese', 'elder': 'Koko Ndombe', 'obinna': 'Fiston'}"),
    ("YO_TIMES = ['Ẹ káàárọ̀', 'Ẹ káàsán', 'Ẹ kúùrọ̀lẹ́', 'Ó dàárọ̀']", "YO_TIMES = ['Ntongo malamu', 'Moi malamu', 'Mpokwa malamu', 'Butu malamu']"),
    ("return m(i, 'Bísí asks you to do something. Tap it in her room.', 'Bísí te demande quelque chose. Touche-le dans sa chambre.',",
     "return m(i, 'Esengo asks you to do something. Tap it in her room.', 'Esengo te demande quelque chose. Touche-le dans sa chambre.',"),
    ("return m(i, 'Show Túndé the way. Tap the road.', 'Montre le chemin à Túndé. Touche la route.', ROAD[goal][0],",
     "return m(i, 'Show Kiese the way. Tap the road.', 'Montre le chemin à Kiese. Touche la route.', ROAD[goal][0],"),
    ("return m(i, 'Do what Túndé says. Tap where the ball goes.', 'Fais ce que dit Túndé. Touche où va le ballon.', BALL[goal][0],",
     "return m(i, 'Do what Kiese says. Tap where the ball goes.', 'Fais ce que dit Kiese. Touche où va le ballon.', BALL[goal][0],"),
    ("kinds.append(('say', m(None, f'How do you say \"{en}\" in Yoruba?', f'Comment dit-on « {fr} » en yoruba ?', yo,",
     "kinds.append(('say', m(None, f'How do you say \"{en}\" in Lingala?', f'Comment dit-on « {fr} » en lingala ?', yo,"),
    ("kinds.append(('type', ty(None, f'Type \"{en}\" in Yoruba', f'Écris « {fr} » en yoruba', yo.rstrip('?!.'), ex=ex, exf=exf)))",
     "kinds.append(('type', ty(None, f'Type \"{en}\" in Lingala', f'Écris « {fr} » en lingala', yo.rstrip('?!.'), ex=ex, exf=exf)))"),
    ("d = {'id': i, 'stageId': f'yoruba-stage-{stage}'}", "d = {'id': i, 'stageId': f'lingala-stage-{stage}'}"),
    ("k = s.index('[', s.index('export const yorubaLessons')) + 1", "k = s.index('= [', s.index('export const lingalaLessons')) + 3"),
    ("'\\n  // >>> new course (art/lessons/yoruba_*.py): stage blocks in order\\n'", "'\\n  // >>> new course (art/lessons/lingala_*.py): stage blocks in order\\n'"),
    ("out.append({'slot': slot, 'kind': 'chest', 'name': 'Àpótí',", "out.append({'slot': slot, 'kind': 'chest', 'name': 'Sanduku',"),
]
for _old, _new in PATCHES:
    assert _SRC.count(_old) == 1, ('lingala_kit patch not found once', _old[:70])
    _SRC = _SRC.replace(_old, _new)
_SRC = _SRC.replace('__file__', repr(str(Path(__file__).resolve().parent / 'yoruba_kit.py')))
exec(compile(_SRC, 'lingala_kit(yoruba_kit.py)', 'exec'), globals())
LN_TIMES = YO_TIMES  # noqa: F821  (Ntongo / Moi / Mpokwa / Butu malamu)


def drop_old(ids):
    """Remove old filler lessons (by id) that the new course replaces."""
    s = TS.read_text(encoding='utf-8').replace('\r\n', '\n')  # noqa: F821
    for i in ids:
        k = s.find(f"\n  {{\n    id: '{i}',")
        if k < 0:
            continue
        e = s.index('\n  }', k) + len('\n  }')
        if s[e:e + 1] == ',':
            e += 1
        s = s[:k] + s[e:]
    TS.write_text(s, encoding='utf-8')  # noqa: F821
