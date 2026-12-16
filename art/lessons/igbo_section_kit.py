"""Shared kit for the Igbo stage sections (12/09, user: "ok now sections for the other stages").
A stage = a place with 3 sections; section 1 = the stage's original 7 lessons, sections 2-3 come from
igbo_stage<N>_sections.py, written with this kit:
  topic(prefix, words, story)   4 topic lessons: the story steps (talk / act / scene / place) stay where they are, the plain
                                questions are made from `words` (what does X mean / say it in Igbo / type it)
  day(prefix, story, pool)      "a day in ..." lesson: hand-written story steps + plain questions from the section
  revision / boss               sampled from the topic lessons (4 plain + 1 story each), the boss opens + closes with a talk
  write(...)                    writes the lessons between the file's markers in igbo.ts (tagged {stage, section})
  casts(...)                    villagers for each section street -> src/features/game/sectionCasts.json
Every Igbo line still needs a native speaker's review."""
import importlib.util, json, random
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
spec = importlib.util.spec_from_file_location('s1x', HERE / 'igbo_stage1_sections.py')
s1x = importlib.util.module_from_spec(spec); spec.loader.exec_module(s1x)
s7 = s1x.s7
s6, s5, s4, s3, s2 = s7.s6, s7.s5, s7.s4, s7.s3, s7.s2
m, ty, talk, TS, renumber = s2.m, s2.ty, s2.talk, s2.TS, s2.renumber
obi, room, when = s2.act, s1x.room, s1x.when
school, sell, cook, count = s3.act, s3.sell, s3.cook, s3.count
shop, put, pay = s4.shop, s4.put, s4.pay
cloth, body = s5.cloth, s5.body
kput, plates = s6.kput, s6.plates
CASTS = ROOT / 'src' / 'features' / 'game' / 'sectionCasts.json'

ROAD = {'straight': ('Go straight on', 'Va tout droit'), 'right': ('Go right', 'Va à droite'),
        'left': ('Go left', 'Va à gauche'), 'back': ('Turn back', 'Fais demi-tour')}


def road(i, line, goal, ex, exf):
    """Adaeze gives a direction at the crossroads (market ahead, home left, school right); Ugo walks it (PlaceScene)."""
    keys = ['right', 'left', 'straight', 'back']
    return m(i, 'Show Ugo the way. Tap the road.', 'Montre le chemin à Ugo. Touche la route.', ROAD[goal][0],
             [ROAD[k][0] for k in keys], [ROAD[k][1] for k in keys], ROAD[goal][1], ex, exf, place={'kind': 'road', 'line': line})


def _short(ig):
    return len(ig.split()) <= 3 and len(ig) <= 22


def topic(prefix, words, story, seed=0):
    """20 exercises: `story` = list of (position, exercise) kept at that 1-based position; the rest made from `words`.
    words = [(igbo, english, french, explain_en, explain_fr) ...]  (explains may be None)."""
    rng = random.Random(f'{prefix}{seed}')
    plain = []
    ens = [w[1] for w in words]
    igs = [w[0] for w in words]
    frs = [w[2] for w in words]
    kinds = []
    for k, (ig, en, fr, ex, exf) in enumerate(words):
        dot = lambda t: '' if t[-1:] in '.?!…' else '.'
        ex = ex or f'"{ig}" = {en}{dot(en)}'
        exf = exf or f'« {ig} » = {fr}{dot(fr)}'
        other = [j for j in range(len(words)) if j != k]
        o3 = rng.sample(other, 3)
        opts = [en] + [ens[j] for j in o3]; optsf = [fr] + [frs[j] for j in o3]
        order = sorted(range(4), key=lambda _: rng.random())
        kinds.append(('mean', m(None, f'What does "{ig}" mean?', f'Que veut dire « {ig} » ?', en,
                                [opts[j] for j in order], [optsf[j] for j in order], fr, ex, exf)))
        o3 = rng.sample(other, 3)
        opts = [ig] + [igs[j] for j in o3]
        order = sorted(range(4), key=lambda _: rng.random())
        kinds.append(('say', m(None, f'How do you say "{en}" in Igbo?', f'Comment dit-on « {fr} » en igbo ?', ig,
                               [opts[j] for j in order], None, None, ex, exf)))
        if _short(ig):
            kinds.append(('type', ty(None, f'Type "{en}" in Igbo', f'Écris « {fr} » en igbo', ig.rstrip('?!.'), ex=ex, exf=exf)))
    need = 20 - len(story)
    # every word's meaning first, then say-it, then type-it, until the lesson is full
    pick = [e for kd, e in kinds if kd == 'mean'] + [e for kd, e in kinds if kd == 'say'] + [e for kd, e in kinds if kd == 'type']
    assert len(pick) >= need, (prefix, len(pick), need)
    pick = pick[:need]
    # spread: meaning of a word comes before its say-it; mix lightly
    head, tail = pick[:len(words)], pick[len(words):]
    rng.shuffle(tail)
    plain = head + tail
    out = [None] * 20
    for pos, e in story:
        assert out[pos - 1] is None, (prefix, pos)
        out[pos - 1] = e
    it = iter(plain)
    out = [e if e is not None else next(it) for e in out]
    for k, e in enumerate(out, 1):
        e['id'] = f'{prefix}q{k}'
    return out


def is_story(e):
    return any(k in e for k in ('talk', 'act', 'scene', 'place'))


def plain_of(L):
    return [e for e in L if not is_story(e)]


def story_of(L):
    return [e for e in L if 'act' in e or 'scene' in e or 'place' in e]


def day(prefix, story, pool, seed=0):
    """`story` = list of (position, exercise); the rest are plain questions sampled from the topic lessons in `pool`."""
    rng = random.Random(f'{prefix}{seed}')
    need = 20 - len(story)
    src = sum((plain_of(L) for L in pool), [])
    fill = renumber(rng.sample(src, need), prefix + 'p')
    out = [None] * 20
    for pos, e in story:
        out[pos - 1] = e
    it = iter(fill)
    out = [e if e is not None else next(it) for e in out]
    for k, e in enumerate(out, 1):
        e['id'] = f'{prefix}q{k}'
    return out


def revision(prefix, topics, seed=0):
    rng = random.Random(f'{prefix}{seed}')
    picked = []
    for L in topics:
        st = story_of(L)
        picked += rng.sample(plain_of(L), 5 - min(1, len(st))) + (rng.sample(st, 1) if st else [])
    rng.shuffle(picked)
    return renumber(picked, prefix + 'q')


def boss(prefix, opener, closer, topics, day_lesson, seed=0):
    rng = random.Random(f'{prefix}{seed}')
    mix = sum((rng.sample(plain_of(L), 4) for L in topics), []) + rng.sample(story_of(day_lesson) or plain_of(day_lesson), 2)
    rng.shuffle(mix)
    out = [opener] + renumber(mix, prefix + 'm') + [closer]
    assert len(out) == 20, (prefix, len(out))
    out[0] = dict(out[0], id=prefix + 'q1'); out[-1] = dict(out[-1], id=prefix + 'q20')
    return out


def lesson_ts(i, stage, section, num, title, titleFr, ex):
    body_ = json.dumps({'id': i, 'stageId': f'igbo-stage-{stage}', 'stage': stage, 'section': section, 'lessonNumber': num,
                        'type': 'vocabulary', 'title': title, 'titleFr': titleFr, 'xpReward': 15, 'exercises': ex},
                       ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l for l in body_.split('\n')) + ','


def write(start, end, after, stage, sections):
    """sections = {section_number: [(id, title, titleFr, exercises) x 7]}"""
    parts = [start]
    for sec, lessons in sections.items():
        assert len(lessons) == 7, (stage, sec)
        for num, (i, t, tf, L) in enumerate(lessons, 1):
            assert len(L) == 20, (i, len(L))
            ids = [e['id'] for e in L]
            assert len(set(ids)) == 20, (i, [x for x in ids if ids.count(x) > 1])
            parts.append(lesson_ts(i, stage, sec, num, t, tf, L))
    parts.append(end)
    block = '\n'.join(parts)
    s = open(TS, encoding='utf-8', newline='').read()
    crlf = '\r\n' in s
    s = s.replace('\r\n', '\n')
    if start in s:
        s = s[:s.index(start)] + block + s[s.index(end) + len(end):]
    else:
        k = s.index(after) + len(after)
        s = s[:k] + '\n' + block + s[k:]
    if crlf: s = s.replace('\n', '\r\n')
    open(TS, 'w', encoding='utf-8', newline='').write(s)
    print('ok stage', stage, sum(len(v) for v in sections.values()), 'lessons')


SPRITE = {'ugo': 'talk/ugo', 'ada': 'talk/woman', 'ichie': 'talk/elder', 'obinna': 'backdrop/dancer_a'}
NAME = {'ugo': 'Ugo', 'ada': 'Adaeze', 'ichie': 'Ichie Nnamdi', 'obinna': 'Obinna'}


def casts(stage, section, stops):
    """stops = 7 tuples: (friend, line, gloss_en, gloss_fr, help_en, help_fr); slot 5 (index 4) is the chest (friend None)."""
    data = json.loads(CASTS.read_text(encoding='utf-8')) if CASTS.exists() else {}
    out = []
    for slot, (friend, line, gen, gfr, hen, hfr) in enumerate(stops):
        if friend is None:
            out.append({'slot': slot, 'kind': 'chest', 'name': 'Akpati', 'sprite': 'items/akpati', 'line': line,
                        'gloss': [gen, gfr], 'help': [hen, hfr]})
        else:
            out.append({'slot': slot, 'kind': 'villager', 'friend': friend, 'name': NAME[friend], 'sprite': SPRITE[friend],
                        'poses': friend != 'obinna', 'line': line, 'gloss': [gen, gfr], 'help': [hen, hfr]})
    data[f'{stage - 1}-{section - 1}'] = out
    CASTS.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
