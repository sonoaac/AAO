# Amharic: built to the Igbo blueprint (plan, 12/17)

Twelfth language. Every stage mirrors the IGBO stage lesson for lesson; only the language and the culture change.
Setting: an Ethiopian highland town (Gondar / Bahir Dar country): green hills, eucalyptus, round tukul houses with
conical thatch, rectangular mud-and-straw houses with tin roofs, a church on the hill, the ETHIOPIAN flag (green /
yellow / red with the blue disc + star) at the school. Research: art/AMHARIC_RESEARCH.md.

**Script (user 12/17): Ge'ez + Latin under it.** Lessons are written in Ge'ez; `gz()` (src/components/ui/Geez.tsx)
shows every Ethiopic run as ruby with the Latin under it; typed answers accept Latin (answerCheck compares consonant
skeletons); name answers "ስሜ … ነው" accept "sime Mark new". Transliteration = src/utils/ethiopic.ts (popular
spelling: selam, injera, timhirt, amesegnalehu). Every word is checked with `amharic_dict/amdict.py`; results in
notes/amharic-dictionary-check.md.

**"You":** lines spoken TO the learner use the polite እርስዎ forms (ይዝጉ, ስምዎ, እንደምን አደሩ?), which fit anyone.

| # | Place | Section 1 (Igbo s1) | Section 2 | Section 3 |
|---|---|---|---|---|
| 1 | Adebabay (the town square) | ሰላም! meet Dawit + Meron / Meron's room / the fidel / finding the way | through the day: እንደምን አደሩ / ዋሉ / አመሹ, ደህና እደሩ | respect: ጤና ይስጥልኝ, ጋሽ / እትዬ, a group, the family |
| 2 | Gash Tesfaye's house + the coffee ceremony | እንኳን ደህና መጡ, the buna ceremony (abol / tona / bereka), Yonas's kebero | questions: ማን, ምን, የት, መቼ, ስንት + counting | proverbs (ምሳሌ) |
| 3 | School + Meron's stall | school, the stall, Emama's kitchen, counting 1-10, family | classroom | 11-20, age |
| 4 | Almaz's shop (ሱቅ) | shop, colours, prices in birr, on / in / under | I want, I have | describing |
| 5 | The market (ገበያ) | habesha kemis + netela, days ሰኞ..እሁድ, bargaining, the body | health | getting around: bajaj, minibus, horse cart |
| 6 | Emama's kitchen (ማድቤት) | cooking (injera on the mitad), hungry / full, food (shiro, wat, kitfo), meals | routine | the house + animals |
| 7 | Meskel (መስቀል) | the Demera bonfire, kebero + eskista, እንኳን አደረሳችሁ, the feast | names (Tesfaye, Meron, Selamawit…), twins, naming | tales: ተረት ተረት -> የመሠረት |

Cast: Meron = woman role (girl), Dawit = ugo (boy), Gash Tesfaye = elder (grandfather), Yonas + kebero = obinna,
Emama (kitchen), Weyzero Almaz (shop). Ids am-lesson-N, am-s1b-, am-s1c-, then am-kNa- / am-kNb- / am-kNc- (the two
old am-vocab fillers are dropped). Money 'ብር ' (birr). Every line flagged for native review.

Clothes: Meron = a white habesha kemis with a green-yellow-red tibeb border + a netela; Dawit = a green football
shirt, shorts; Gash Tesfaye = a white gabi shawl over a shirt, a stick, a cap; Yonas = a white shirt with tibeb +
the kebero drum on a strap; Emama = a long white dress, a netela over the head.
