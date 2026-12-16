"""Somali lesson kit (12/16, notes/somali-plan.md): the Yoruba kit (yoruba_kit.py, itself the Igbo blueprint) with the
Somali cast, greetings, file names and question wording patched in. Same exercise builders, lesson shapes and writer.
Roles: woman = Hodan, ugo = Cabdi, elder = Awoowe Nuur, obinna = Xasan (the durbaan drummer). The lessons mirror the IGBO stages lesson for lesson.
A patch = (old, new); a missing old text stops the run, so a change in yoruba_kit.py can't silently break Somali.
Rules: English options plain ASCII and never made only of Somali words; every Somali word used must be in src/data/somaliWords.ts. No colons inside Somali lines. Every line needs native review."""
from pathlib import Path

_SRC = (Path(__file__).resolve().parent / 'yoruba_kit.py').read_text(encoding='utf-8')
PATCHES = [
    ("TS = ROOT / 'src' / 'data' / 'lessons' / 'yoruba.ts'", "TS = ROOT / 'src' / 'data' / 'lessons' / 'somali.ts'"),
    ("CASTS = ROOT / 'src' / 'features' / 'game' / 'yorubaCasts.json'", "CASTS = ROOT / 'src' / 'features' / 'game' / 'somaliCasts.json'"),
    ("WHO = {'woman': 'Bísí', 'ada': 'Bísí', 'ugo': 'Túndé', 'elder': 'Olóyè Àjàyí', 'obinna': 'Kúnlé'}",
     "WHO = {'woman': 'Hodan', 'ada': 'Hodan', 'ugo': 'Cabdi', 'elder': 'Awoowe Nuur', 'obinna': 'Xasan'}"),
    ("YO_TIMES = ['Ẹ káàárọ̀', 'Ẹ káàsán', 'Ẹ kúùrọ̀lẹ́', 'Ó dàárọ̀']", "YO_TIMES = ['Subax wanaagsan', 'Galab wanaagsan', 'Fiid wanaagsan', 'Habeen wanaagsan']"),
    ("return m(i, 'Bísí asks you to do something. Tap it in her room.', 'Bísí te demande quelque chose. Touche-le dans sa chambre.',",
     "return m(i, 'Hodan asks you to do something. Tap it in her room.', 'Hodan te demande quelque chose. Touche-le dans sa chambre.',"),
    ("return m(i, 'Show Túndé the way. Tap the road.', 'Montre le chemin à Túndé. Touche la route.', ROAD[goal][0],",
     "return m(i, 'Show Cabdi the way. Tap the road.', 'Montre le chemin à Cabdi. Touche la route.', ROAD[goal][0],"),
    ("return m(i, 'Do what Túndé says. Tap where the ball goes.', 'Fais ce que dit Túndé. Touche où va le ballon.', BALL[goal][0],",
     "return m(i, 'Do what Cabdi says. Tap where the ball goes.', 'Fais ce que dit Cabdi. Touche où va le ballon.', BALL[goal][0],"),
    ("kinds.append(('say', m(None, f'How do you say \"{en}\" in Yoruba?', f'Comment dit-on « {fr} » en yoruba ?', yo,",
     "kinds.append(('say', m(None, f'How do you say \"{en}\" in Somali?', f'Comment dit-on « {fr} » en somali ?', yo,"),
    ("kinds.append(('type', ty(None, f'Type \"{en}\" in Yoruba', f'Écris « {fr} » en yoruba', yo.rstrip('?!.'), ex=ex, exf=exf)))",
     "kinds.append(('type', ty(None, f'Type \"{en}\" in Somali', f'Écris « {fr} » en somali', yo.rstrip('?!.'), ex=ex, exf=exf)))"),
    ("d = {'id': i, 'stageId': f'yoruba-stage-{stage}'}", "d = {'id': i, 'stageId': f'somali-stage-{stage}'}"),
    ("k = s.index('[', s.index('export const yorubaLessons')) + 1", "k = s.index('= [', s.index('export const somaliLessons')) + 3"),
    ("'\\n  // >>> new course (art/lessons/yoruba_*.py): stage blocks in order\\n'", "'\\n  // >>> new course (art/lessons/somali_*.py): stage blocks in order\\n'"),
    ("out.append({'slot': slot, 'kind': 'chest', 'name': 'Àpótí',", "out.append({'slot': slot, 'kind': 'chest', 'name': 'Sanduuq',"),
]
for _old, _new in PATCHES:
    assert _SRC.count(_old) == 1, ('somali_kit patch not found once', _old[:70])
    _SRC = _SRC.replace(_old, _new)
_SRC = _SRC.replace('__file__', repr(str(Path(__file__).resolve().parent / 'yoruba_kit.py')))
exec(compile(_SRC, 'somali_kit(yoruba_kit.py)', 'exec'), globals())
SO_TIMES = YO_TIMES  # noqa: F821  (Subax / Galab / Fiid / Habeen wanaagsan)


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
