# Mooré research (12/17)

Eleventh language at Igbo depth. Mooré (Moore, Mossi) is spoken by about 8 million people, mostly in central Burkina Faso
(Ouagadougou, Koudougou, Ouahigouya, Kaya). It is tonal (high / low), but everyday spelling does not mark tones.

## Sources (downloaded, checked with `Downloads/Afroslang_tests/moore_dict/modict.py`)
- **SIL Webonary Mooré-French-English dictionary**, 2021 PDF, 826 pages, about 12,000 entries, with example sentences
  (`moore_dict.pdf` / `.txt`). This is the main source, in the official spelling (ɛ ɩ ʋ, nasal vowels ã ẽ ĩ õ ũ).
- **FSI Moré Basic Course** (Foreign Service Institute, 381 pages, `fsi_more.pdf` / `.txt`). Old spelling (i for ɩ, u for ʋ,
  tone marks), but full dialogues: greetings by time of day, names, family, travel.
- **Wikivoyage Mooré phrasebook**: numbers, money, "Ya wana?" (how much?).
- How to run the checker: `python -I modict.py word…` gives HEAD (a headword) / SEEN (in an example) / MISSING, plus an FSI count
  (FSI spelling folded). `python -I modict.py --en english…` lists the entries whose English gloss matches.

## Spelling and sounds
- Letters ɛ (open e), ɩ (open i, between i and e), ʋ (open u, between u and o). Nasal vowels have a tilde: ã ẽ ĩ õ ũ.
- Long vowels are written double: koom (water), yʋʋre (name).
- The definite ending is -ã (or -wã): koom -> koomã (the water), kʋɩlenga -> kʋɩlengã (the door), bugum -> bugmã (the light).
- "Not" = ka … ye around the verb: m ka wʋmd ye = I do not understand.
- Commands are the bare verb: zĩnd (sit), yik (stand up), wa ka (come here), pak (open), pag (close), widg (switch on), kiis (put out).

## Greetings (dictionary + FSI)
- Ne y yibeoogo (good morning, to dawn until about 11), Ne y wĩndga (at midday), Ne y zaabre (afternoon to evening), Ne y yʋngo (at night).
  "Ne y …" = with you (and) the morning; y is the polite / plural "you", so it fits anyone.
- The answer to a greeting depends on WHO answers: a man says **Naaba** (or naa), a woman says **Ẽyyn**. The game teaches both.
- Laafɩ bee? (is there health / peace?) -> Laafɩ bala (only peace: fine). Y yibeoog laafɩ? = how was your morning?
- Fo yʋʋr la bõe? = what is your name? -> Mam yʋʋr la a … = my name is … (FSI "Mam yúud la á Kulga"). yʋʋre also = water jar.
- Barka / Y barka = thank you. Ne y waoongo = welcome. Wẽnd na kõ-d nindaare = goodbye (may God give us another day);
  Wẽnd na kõ-d bilfu = see you soon. Wẽnd na gãneg-y bãane = good night (may God lay you down in peace).
- Y kabr / Maan-m sugri = excuse me, forgive me (your own fault). Yaafa = sorry, pardon. N-ye = yes, Ayo = no.

## Respect
- Elders are greeted first by the younger person, often crouching a little (rõbende = squat, bow down) and with both hands.
- Kinship words used as titles: Yaaba (grandparent), Ba (father), Ma (mother), Ba-bila / Pʋgdba (uncle / aunt), Naaba (chief).
- The **Mogho Naaba** (king of the Mossi) holds court at his palace in Ouagadougou; every Friday morning the "faux départ"
  ceremony is held at the palace. The game's stage 2 is a chief's courtyard (na-yiri = palace, chief's house).

## Culture for the stages
- Food: sagbo (tô, millet porridge eaten with sauce), zoom-kom (millet and ginger drink), riz gras, babenda (bean leaves and
  millet flour), benga (beans), kaam (shea butter), sũmbala / kal-koonde sauce.
- Music: bendre (calabash drum), gãngãoogo (big drum), warba dance; griots (yʋʋma) sing praise names.
- Cloth: Faso Dan Fani (woven cotton cloth, the national cloth), fuugu (garment), fu-woko (dress), fagla (cap).
- Tales: soaamba the hare (the trickster) and katre / soaasa the hyena; a tale is solemde.
- Market: raaga (market); Ouagadougou's big market Rood Woko. Money: franc CFA (FCFA); bargaining = barse.
- Days: tẽne (Mon), talaato, arba, alkamisa, arzũma (Fri), sibri, hato / rimaasa (Sun). Mossi markets run on a 3-day cycle.
- Flag of Burkina Faso: red over green with a yellow star.

Every line in the course needs native review.
