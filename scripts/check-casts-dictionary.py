# Look every word of the village-path casts (src/features/game/langCasts.json) up in Wiktionary (CC BY-SA, the open
# fallback in notes/dictionaries.md) under that language's own heading, 12/15.
#   python scripts/check-casts-dictionary.py [lang ...]  -> notes/village-casts-dictionary.md
# "found" = Wiktionary has an entry for the word in that language (spelling attested; the meaning still needs a look).
# "not found" = check it in the language's own dictionary (notes/dictionaries.md), then native review. Inflected
# forms (Bantu prefixes, verb endings) are often missing from Wiktionary as whole words, so "not found" is a to-do,
# not an error. One request per 1.2 s (Wiktionary rate limit).
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEAD = {'yoruba': 'Yoruba', 'hausa': 'Hausa', 'swahili': 'Swahili', 'zulu': 'Zulu', 'twi': 'Akan', 'lingala': 'Lingala',
        'shona': 'Shona', 'chichewa': 'Chichewa'}
OWN = {'yoruba': 'Abraham (1958)', 'hausa': 'Bargery / Newman', 'swahili': 'TUKI', 'zulu': 'Doke & Vilakazi / isiZulu.net',
       'twi': 'Christaller (UGSpace)', 'lingala': 'lingala.be / Kawata', 'shona': 'Duramazwi (ALLEX)', 'chichewa': 'chichewadictionary.org / Paas'}


def look(lang, word):
    url = 'https://en.wiktionary.org/api/rest_v1/page/definition/' + urllib.parse.quote(word)
    for _ in range(4):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'dict-check/1.0'}), timeout=20))
            return any(e.get('language') == HEAD[lang] for v in d.values() for e in v)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return False
            time.sleep(4)
        except Exception:
            time.sleep(4)
    return None


casts = json.loads((ROOT / 'src/features/game/langCasts.json').read_text(encoding='utf-8'))
langs = sys.argv[1:] or list(casts)
out = ['# Village-path casts: dictionary check (scripts/check-casts-dictionary.py)', '',
       'Every word the village-path characters say, and the chest names, looked up in Wiktionary under the language. '
       'Not found = look it up in the language\'s own dictionary (column), then native review.', '']
for lang in langs:
    words = {}
    for key, stops in casts[lang].items():
        for s in stops:
            texts = [s['line']] + ([s['name']] if s['kind'] == 'chest' else [])
            for t in texts:
                for w in re.findall(r"[^\s.,!?…:;\"()]+", t):
                    w = w.strip("'’").lower()
                    if w:
                        words.setdefault(w, set()).add(key)
    found, missing, err = [], [], []
    for w in sorted(words):
        r = look(lang, w)
        (found if r else err if r is None else missing).append(w)
        time.sleep(1.2)
    out += [f'## {HEAD[lang]} ({lang}): {len(found)} of {len(words)} words found', '',
            f'Own dictionary for the rest: {OWN[lang]}.', '',
            '- found: ' + (', '.join(found) or '-'),
            '- not found: ' + (', '.join(missing) or '-')] + (['- lookup failed (retry): ' + ', '.join(err)] if err else []) + ['']
    print(lang, len(found), '/', len(words), 'found', flush=True)
(ROOT / 'notes/village-casts-dictionary.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
