"""Yoruba lesson kit (12/11, notes/yoruba-plan.md): the Igbo blueprint (igbo_section_kit.py) for Yoruba.
A stage = a place with 3 sections x 7 lessons: 4 topic lessons, a revision chest, a "day in ..." lesson, a test.
Story steps name ROLES (woman = Bísí, ugo = Túndé, elder = Olóyè Àjàyí, obinna = Kúnlé); the language pack
(src/features/langpack/langPack.tsx) turns them into the Yoruba cast and art.
Lessons are written into src/data/lessons/yoruba.ts between each generator's own markers.
Rules (same pitfalls as Igbo): English options are plain ASCII (the checker treats accented text as Yoruba); every
Yoruba word used in an answer / option must be in src/data/yorubaWords.ts. Every line needs native review."""
import json, random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TS = ROOT / 'src' / 'data' / 'lessons' / 'yoruba.ts'
CASTS = ROOT / 'src' / 'features' / 'game' / 'yorubaCasts.json'
WHO = {'woman': 'Bísí', 'ada': 'Bísí', 'ugo': 'Túndé', 'elder': 'Olóyè Àjàyí', 'obinna': 'Kúnlé'}

TIMES = (['Good morning', 'Good afternoon', 'Good evening', 'Good night'],
         ['Bonjour (matin)', 'Bon après-midi', 'Bonsoir', 'Bonne nuit'])
YO_TIMES = ['Ẹ káàárọ̀', 'Ẹ káàsán', 'Ẹ kúùrọ̀lẹ́', 'Ó dàárọ̀']


# ── exercise builders (same JSON as the Igbo lessons) ─────────────────────────────────────────────────────────────
def m(i, q, qf, ans, opts, optsf=None, ansf=None, ex=None, exf=None, **kw):
    optsf = optsf or opts
    ansf = ansf or optsf[opts.index(ans)]
    d = {'id': i, 'type': 'multiple-choice', 'question': q, 'questionFr': qf, 'correctAnswer': ans, 'options': opts}
    if ansf != ans or optsf != opts:
        d['correctAnswerFr'] = ansf; d['optionsFr'] = optsf
    if ex:
        d['explain'] = ex; d['explainFr'] = exf
    d.update(kw)
    assert ans in opts and ansf in optsf and len(set(opts)) == len(opts), (i, ans, opts)
    return d


def ty(i, q, qf, ans, ex=None, exf=None, accept=None, **kw):
    d = {'id': i, 'type': 'type-answer', 'question': q, 'questionFr': qf, 'correctAnswer': ans}
    if accept: d['acceptedAnswers'] = accept
    if ex: d['explain'] = ex; d['explainFr'] = exf
    d.update(kw)
    return d


def talk(who, line, wave=False, reply=None):
    t = {'who': 'ada' if who == 'woman' else who, 'line': line}
    if wave: t['wave'] = True
    if reply: t['reply'] = reply
    return t


def when(i, q, qf, ans, ex=None, exf=None, **kw):
    """Which time greeting fits? (answers in Yoruba)"""
    return m(i, q, qf, ans, list(YO_TIMES), None, None, ex, exf, **kw)


# ── scene steps ──────────────────────────────────────────────────────────────────────────────────────────────────
DOOR = {'open': ('Close the door', 'Fermer la porte'), 'closed': ('Open the door', 'Ouvrir la porte')}
LAMP = {'on': ('Put out the lantern', 'Éteindre la lanterne'), 'off': ('Light the lantern', 'Allumer la lanterne')}


def room(i, line, thing, door, lamp, ex, exf):
    """Bísí says `line` in her room; the learner taps the door or the lantern (RoomScene)."""
    d, l = DOOR[door], LAMP[lamp]
    ans = d if thing == 'door' else l
    return m(i, 'Bísí asks you to do something. Tap it in her room.', 'Bísí te demande quelque chose. Touche-le dans sa chambre.',
             ans[0], [d[0], l[0]], [d[1], l[1]], ans[1], ex, exf, scene={'start': {'door': door, 'lamp': lamp}, 'line': line})


ROAD = {'straight': ('Go straight on', 'Va tout droit'), 'right': ('Go right', 'Va à droite'),
        'left': ('Go left', 'Va à gauche'), 'back': ('Turn back', 'Fais demi-tour')}


def road(i, line, goal, ex, exf):
    """Bísí gives a direction at the crossroads (market ahead, home left, school right); Túndé walks it (PlaceScene)."""
    keys = ['right', 'left', 'straight', 'back']
    return m(i, 'Show Túndé the way. Tap the road.', 'Montre le chemin à Túndé. Touche la route.', ROAD[goal][0],
             [ROAD[k][0] for k in keys], [ROAD[k][1] for k in keys], ROAD[goal][1], ex, exf, place={'kind': 'road', 'line': line})


BALL = {'elu': ('Put the ball on the chair', 'Mets le ballon sur la chaise'), 'okpuru': ('Put the ball under the chair', 'Mets le ballon sous la chaise'),
        'akuku': ('Put the ball beside the chair', 'Mets le ballon à côté de la chaise'), 'ime': ('Put the ball in the chest', 'Mets le ballon dans le coffre')}


def ball(i, line, goal, ex, exf):
    """Túndé says where to put the ball on the veranda (PlaceScene ball); the spot keys are the scene's own ids."""
    keys = ['elu', 'okpuru', 'akuku', 'ime']
    return m(i, 'Do what Túndé says. Tap where the ball goes.', 'Fais ce que dit Túndé. Touche où va le ballon.', BALL[goal][0],
             [BALL[k][0] for k in keys], [BALL[k][1] for k in keys], BALL[goal][1], ex, exf, place={'kind': 'ball', 'line': line})


ACT = {   # the palace veranda (scene 'obi'): English labels = ActStage OBI_ACTIONS labels
    'sit': ('Sit down', 'Assieds-toi'), 'stand': ('Stand up', 'Lève-toi'), 'come': ('Come here', 'Viens ici'),
    'water': ('Bring water', "Apporte de l'eau"), 'kola': ('Bring the kola', 'Apporte la kola'),
    'yam': ('Take the yam', "Prends l'igname"), 'giveyam': ('Bring the yam', "Apporte l'igname"),
    'basket': ('Pick up the basket', 'Ramasse le panier'), 'dance': ('Dance', 'Danse'),
    'left': ('Go left', 'Va à gauche'), 'right': ('Go right', 'Va à droite'),
}


def act(i, line, goal, npc, others, ex, exf, seated=False, at=None, held=None):
    keys = [goal] + others
    assert len(set(keys)) == 4, i
    keys.sort(key=list(ACT).index)
    a = {'scene': 'obi', 'line': line, 'npc': npc}
    st = {}
    if seated: st['seated'] = True
    if at: st['at'] = at
    if held: st['held'] = held
    if st: a['start'] = st
    who = WHO[npc]
    return m(i, f'Do what {who} says: "{line}"', f'Fais ce que dit {who} : « {line} »', ACT[goal][0],
             [ACT[k][0] for k in keys], [ACT[k][1] for k in keys], ACT[goal][1], ex, exf, act=a)


# ── lesson shapes ────────────────────────────────────────────────────────────────────────────────────────────────
def _short(yo):
    return len(yo.split()) <= 3 and len(yo) <= 24


def topic(prefix, words, story, seed=0):
    """20 exercises: `story` = [(position, exercise)] kept in place; the rest are made from `words`
    = [(yoruba, english, french, explain_en, explain_fr)] (explains may be None)."""
    rng = random.Random(f'{prefix}{seed}')
    ens, yos, frs = [w[1] for w in words], [w[0] for w in words], [w[2] for w in words]
    kinds = []
    dot = lambda t: '' if t[-1:] in '.?!…' else '.'
    for k, (yo, en, fr, ex, exf) in enumerate(words):
        ex = ex or f'"{yo}" = {en}{dot(en)}'
        exf = exf or f'« {yo} » = {fr}{dot(fr)}'
        other = [j for j in range(len(words)) if j != k]
        o3 = rng.sample(other, 3)
        opts, optsf = [en] + [ens[j] for j in o3], [fr] + [frs[j] for j in o3]
        order = sorted(range(4), key=lambda _: rng.random())
        kinds.append(('mean', m(None, f'What does "{yo}" mean?', f'Que veut dire « {yo} » ?', en,
                                [opts[j] for j in order], [optsf[j] for j in order], fr, ex, exf)))
        o3 = rng.sample(other, 3)
        opts = [yo] + [yos[j] for j in o3]
        order = sorted(range(4), key=lambda _: rng.random())
        kinds.append(('say', m(None, f'How do you say "{en}" in Yoruba?', f'Comment dit-on « {fr} » en yoruba ?', yo,
                               [opts[j] for j in order], None, None, ex, exf)))
        if _short(yo):
            kinds.append(('type', ty(None, f'Type "{en}" in Yoruba', f'Écris « {fr} » en yoruba', yo.rstrip('?!.'), ex=ex, exf=exf)))
    need = 20 - len(story)
    pick = [e for kd, e in kinds if kd == 'mean'] + [e for kd, e in kinds if kd == 'say'] + [e for kd, e in kinds if kd == 'type']
    assert len(pick) >= need, (prefix, len(pick), need)
    pick = pick[:need]
    head, tail = pick[:len(words)], pick[len(words):]
    rng.shuffle(tail)
    out = [None] * 20
    for pos, e in story:
        assert out[pos - 1] is None, (prefix, pos)
        out[pos - 1] = e
    it = iter(head + tail)
    out = [e if e is not None else next(it) for e in out]
    for k, e in enumerate(out, 1):
        e['id'] = f'{prefix}q{k}'
    return out


def is_story(e):
    return any(k in e for k in ('talk', 'act', 'scene', 'place'))


def plain_of(L):
    return [e for e in L if not is_story(e) and 'acceptPrefix' not in e]


def story_of(L):
    return [e for e in L if 'act' in e or 'scene' in e or 'place' in e]


def renumber(L, prefix):
    return [dict(e, id=f'{prefix}{k}') for k, e in enumerate(L, 1)]


def day(prefix, story, pool, seed=0):
    rng = random.Random(f'{prefix}{seed}')
    src = sum((plain_of(L) for L in pool), [])
    fill = renumber(rng.sample(src, 20 - len(story)), prefix + 'p')
    out = [None] * 20
    for pos, e in story:
        out[pos - 1] = e
    it = iter(fill)
    out = [e if e is not None else next(it) for e in out]
    return [dict(e, id=f'{prefix}q{k}') for k, e in enumerate(out, 1)]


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
    mix, seen = [], set()
    for L in topics:                                     # 4 from each topic lesson, never the same question twice
        pool = [e for e in plain_of(L) if e['question'] not in seen]
        got = rng.sample(pool, 4); seen.update(e['question'] for e in got); mix += got
    mix += rng.sample(story_of(day_lesson) or [e for e in plain_of(day_lesson) if e['question'] not in seen], 2)
    rng.shuffle(mix)
    out = [opener] + renumber(mix, prefix + 'm') + [closer]
    assert len(out) == 20, (prefix, len(out))
    out[0] = dict(out[0], id=prefix + 'q1'); out[-1] = dict(out[-1], id=prefix + 'q20')
    return out


# ── writing ──────────────────────────────────────────────────────────────────────────────────────────────────────
def lesson_ts(i, stage, section, num, title, titleFr, ex):
    d = {'id': i, 'stageId': f'yoruba-stage-{stage}'}
    if section > 1:
        d.update(stage=stage, section=section)
    d.update(lessonNumber=num, type='vocabulary', title=title, titleFr=titleFr, xpReward=15, exercises=ex)
    body = json.dumps(d, ensure_ascii=False, indent=2)
    return '\n'.join('  ' + l for l in body.split('\n')) + ','


def write(start, end, stage, sections):
    """sections = {section_number: [(id, title, titleFr, exercises) x 7]}. Section 1 lessons are untagged (they fill
    stage `stage` in order), so stage 1's block goes FIRST in the array; later blocks go before the old lessons."""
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
    s = TS.read_text(encoding='utf-8').replace('\r\n', '\n')
    if start in s:
        s = s[:s.index(start)] + block + s[s.index(end) + len(end):]
    else:
        anchor = '  // <<< new course end'
        if anchor not in s:                                    # first run: open the array with the new course block
            k = s.index('[', s.index('export const yorubaLessons')) + 1
            s = s[:k] + '\n  // >>> new course (art/lessons/yoruba_*.py): stage blocks in order\n' + anchor + s[k:]
        k = s.index(anchor)
        s = s[:k] + block + '\n' + s[k:]
    TS.write_text(s, encoding='utf-8')
    print('ok stage', stage, sum(len(v) for v in sections.values()), 'lessons')


SPRITE = {'ugo': 'talk/ugo', 'woman': 'talk/woman', 'elder': 'talk/elder', 'obinna': 'backdrop/dancer_a'}


def casts(stage, section, stops):
    """Who hosts each lesson on the village street. stops = 7 tuples (role, line, gloss_en, gloss_fr, help_en, help_fr);
    slot 5 (index 4) is the chest (role None)."""
    data = json.loads(CASTS.read_text(encoding='utf-8')) if CASTS.exists() else {}
    out = []
    for slot, (role, line, gen, gfr, hen, hfr) in enumerate(stops):
        if role is None:
            out.append({'slot': slot, 'kind': 'chest', 'name': 'Àpótí', 'sprite': 'items/akpati', 'line': line,
                        'gloss': [gen, gfr], 'help': [hen, hfr]})
        else:
            out.append({'slot': slot, 'kind': 'villager', 'friend': role, 'name': WHO[role], 'sprite': SPRITE[role],
                        'poses': role != 'obinna', 'line': line, 'gloss': [gen, gfr], 'help': [hen, hfr]})
    data[f'{stage - 1}-{section - 1}'] = out
    CASTS.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
