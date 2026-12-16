"""Swahili lesson kit (12/13, notes/swahili-plan.md): the Yoruba kit (yoruba_kit.py, itself the Igbo blueprint) with the
Swahili cast, greetings, file names and question wording patched in. Same exercise builders, lesson shapes and writer.
Roles: woman = Zawadi, ugo = Juma, elder = Mzee Bakari, obinna = Hamisi (the ngoma drummer).
A patch = (old, new); a missing old text stops the run, so a change in yoruba_kit.py can't silently break Swahili.
Rules: English options plain ASCII and never made only of Swahili words; every Swahili word used must be in src/data/swahiliWords.ts. Every line needs native review."""
from pathlib import Path

_SRC = (Path(__file__).resolve().parent / 'yoruba_kit.py').read_text(encoding='utf-8')
PATCHES = [
    ("TS = ROOT / 'src' / 'data' / 'lessons' / 'yoruba.ts'", "TS = ROOT / 'src' / 'data' / 'lessons' / 'swahili.ts'"),
    ("CASTS = ROOT / 'src' / 'features' / 'game' / 'yorubaCasts.json'", "CASTS = ROOT / 'src' / 'features' / 'game' / 'swahiliCasts.json'"),
    ("WHO = {'woman': 'Bísí', 'ada': 'Bísí', 'ugo': 'Túndé', 'elder': 'Olóyè Àjàyí', 'obinna': 'Kúnlé'}",
     "WHO = {'woman': 'Zawadi', 'ada': 'Zawadi', 'ugo': 'Juma', 'elder': 'Mzee Bakari', 'obinna': 'Hamisi'}"),
    ("YO_TIMES = ['Ẹ káàárọ̀', 'Ẹ káàsán', 'Ẹ kúùrọ̀lẹ́', 'Ó dàárọ̀']", "YO_TIMES = ['Habari za asubuhi', 'Habari za mchana', 'Habari za jioni', 'Usiku mwema']"),
    ("return m(i, 'Bísí asks you to do something. Tap it in her room.', 'Bísí te demande quelque chose. Touche-le dans sa chambre.',",
     "return m(i, 'Zawadi asks you to do something. Tap it in her room.', 'Zawadi te demande quelque chose. Touche-le dans sa chambre.',"),
    ("return m(i, 'Show Túndé the way. Tap the road.', 'Montre le chemin à Túndé. Touche la route.', ROAD[goal][0],",
     "return m(i, 'Show Juma the way. Tap the road.', 'Montre le chemin à Juma. Touche la route.', ROAD[goal][0],"),
    ("return m(i, 'Do what Túndé says. Tap where the ball goes.', 'Fais ce que dit Túndé. Touche où va le ballon.', BALL[goal][0],",
     "return m(i, 'Do what Juma says. Tap where the ball goes.', 'Fais ce que dit Juma. Touche où va le ballon.', BALL[goal][0],"),
    ("kinds.append(('say', m(None, f'How do you say \"{en}\" in Yoruba?', f'Comment dit-on « {fr} » en yoruba ?', yo,",
     "kinds.append(('say', m(None, f'How do you say \"{en}\" in Swahili?', f'Comment dit-on « {fr} » en swahili ?', yo,"),
    ("kinds.append(('type', ty(None, f'Type \"{en}\" in Yoruba', f'Écris « {fr} » en yoruba', yo.rstrip('?!.'), ex=ex, exf=exf)))",
     "kinds.append(('type', ty(None, f'Type \"{en}\" in Swahili', f'Écris « {fr} » en swahili', yo.rstrip('?!.'), ex=ex, exf=exf)))"),
    ("d = {'id': i, 'stageId': f'yoruba-stage-{stage}'}", "d = {'id': i, 'stageId': f'swahili-stage-{stage}'}"),
    ("k = s.index('[', s.index('export const yorubaLessons')) + 1", "k = s.index('= [', s.index('export const swahiliLessons')) + 3"),
    ("'\\n  // >>> new course (art/lessons/yoruba_*.py): stage blocks in order\\n'", "'\\n  // >>> new course (art/lessons/swahili_*.py): stage blocks in order\\n'"),
    ("out.append({'slot': slot, 'kind': 'chest', 'name': 'Àpótí',", "out.append({'slot': slot, 'kind': 'chest', 'name': 'Sanduku',"),
]
for _old, _new in PATCHES:
    assert _SRC.count(_old) == 1, ('swahili_kit patch not found once', _old[:70])
    _SRC = _SRC.replace(_old, _new)
_SRC = _SRC.replace('__file__', repr(str(Path(__file__).resolve().parent / 'yoruba_kit.py')))
exec(compile(_SRC, 'swahili_kit(yoruba_kit.py)', 'exec'), globals())
SW_TIMES = YO_TIMES  # noqa: F821  (Habari za asubuhi / mchana / jioni, Usiku mwema)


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
