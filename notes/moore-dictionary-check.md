# Mooré dictionary check (12/17)

Every Mooré word in the new course is checked with `Downloads/Afroslang_tests/moore_dict/modict.py` against:
- **SIL Webonary Mooré-French-English dictionary** (2021 PDF, about 12,000 entries with example sentences), official spelling
- **FSI Moré Basic Course** (old spelling, folded by the checker: ɩ->i, ʋ->u, tone marks dropped)

`HEAD` = a headword, `SEEN` = in an example sentence or as a variant, `MISSING` = not in the dictionary as written.

## Stage 1 (mo1.json: 130 words, 53 phrases)
- Found: 126 of 130 (112 headwords, 14 in examples).
- Not found as written:
  - boatã: boata (found) + the definite ending -ã.
  - noaga, rasmata, tibo: personal names (Noaga appears in the FSI course as a child's name: "Mam yuud la a Noaaga").
- Whole sentences taken from the dictionary as they stand: Widg bugmã tɩ yaa lika · Kiis bugmã · Wa ka · Maneg n togs ·
  Y kabr tɩ m looge · Wẽnd na kõ-d nindaare · Wẽnd na kõ-d bilfu · Wẽnd na gãneg-y bãane · Y yibeoog yaa laafɩ? ·
  Fo yʋʋr la bõe? · Laafɩ bala · Ne y waoongo · Ne y yaamse.
- Built from dictionary patterns (need native review first):
  - "Mam yʋʋr la a …" (FSI "Mam yúud la á Kulga" in the standard spelling).
  - "Kõ-m koom tɩ m yũ" (from "Pʋdg koomã n kõ-m tɩ m yũ").
  - "Ning ballã goeelã zugu / tẽngre / saeegẽ", "boatã pʋgẽ" (postpositions zugu, tẽngre, saeegẽ, pʋgẽ are all headwords).
  - "Gõdg rɩtgo / goabga", "Kẽng susi", "Lebg n kuili", "Raagã bɛɛ?" (from "F biigã bɛɛ?").
  - "Mam yaame", "Mam waame", "Mam na n wa beoogo", "Mam kẽnga raagã zaame", "Fo pʋʋsda sõama", "Fo yaa biig sõngo",
    "Zak rãmbã laafɩ?", "Yibeoog yaa", "Ayo, mam ka gũs sõama ye".
- The greeting answers Naaba (a man) and Ẽyyn (a woman) are dictionary entries ("naaba3", "ẽyyn"); the course teaches both.
- Every line still needs native review (verb endings -me / -a / -da, tones).

## Stage 2 (mo2.json: 87 words, 38 phrases)
- Found: 83 of 87 (73 headwords, 10 in examples).
- Not found as written: gũndgã, lekollã (gũndgu, lekolle + the definite -ã), tar-m (tar "have" + -m "me", from the dictionary's
  "Kom n tar-a" = he is hungry), tudgame (tudgi "make a mistake", found, + -me).
- **Proverbs:** all four are the dictionary's own entries with its meanings: Sõng-taabã yĩng yɩt tɩ vɩɩmã yaa noogo (sõng-taaba),
  Yik pĩnd são kẽn-fãoodem (kẽn-fãoodem), Gãm rũndã são gãm beoogo (gãm), Yol-vɩʋʋg pa tilgd ye (yol-vɩʋʋgo).
- Also from the dictionary as they stand: Yel ka be · Gũus f menga · Yaa bõe? · Yaa sɩda · Ne y tʋʋmde (answer Naaba) ·
  Wa lɩɩs-m · Da maan-y yɩɩr … (shortened to "Da maan yɩɩre": needs native review).
- Kola nut = gʋʋre (plural gʋya). Numbers yembre, yiibu, tãabo, naase, nu are headwords; "ku a yiibu" follows the dictionary's
  "naoor a tãabo" (three times).

## Stage 3 (mo3.json: 95 words, 49 phrases)
- Found: 87 of 95 (77 headwords, 10 in examples).
- Not found as written (all built from found parts): gomd-kãngã / sõd-bil-kãngã ("this word / number": gomde, sõd-bila +
  kãngã "this"), gʋls-moogã / walgã (gʋls-moogo, walga + the definite -ã), karen-bi-sõngo (karen-biiga + sõngo "good",
  made like the stage 1 "biig sõngo"), pẽng-m (penge "lend" + -m), sõdẽ (sõde + -ẽ), sĩnd-y (sĩndi + the plural command -y,
  as in the dictionary's "Yik-y-yã").
- From the dictionary as they stand: "Lak f sebrã" (open your book) · "Maneg n togs" (say it again) · "Fo tara yʋʋm a wãna?"
  (how old are you) · "Wẽn na kõ-f yõ-woko" (may God give you a long life) · "Zĩnd-y …" · "Yik-y-yã" · õhõo · bilf-bilfu.
- Numbers: piig la a ye / tãabo / naase / nu / yoobe are listed; 12 and 17-19 follow the same pattern. pisi = 20 and also
  100 francs CFA (both in the dictionary); pis-yoobe = 60 (pis- = tens).
- Pattern-built, needs native review: "Wa n rɩ" (come and eat), "Rɩɩbã bɩɩme" (food is cooked), "M ka wʋm ye", "M ka tar ye",
  "Vʋʋsg wakat ta" (break time), "Rũndã yaa m daar tẽegre", "Mam zãmsda moore".

## Stage 4 (mo4.json: 86 words, 35 phrases)
- Found: 75 of 86 (64 headwords, 11 in examples).
- Not found as written (definite -ã forms of found words): boabgã, fu-yergã, muiã, neodã, sʋkrã; koosẽ (koose + -ẽ).
  Colour compounds vɛɛr-miuugã / -pɛɛlgã / -sablgã / -kõodrã and neod-paala are made like the dictionary's "fu-pɛɛlga"
  (white garment) and "fu-paale" (new clothes): native review.
- **Money:** the dictionary gives the price meaning of every number used: pisi = 100 F, pis-tã = 150 F, pis-naase = 200 F,
  pis-nu = 250 F, pis-yoobe = 300 F (Mossi count 5-franc pieces). Pay steps use 50-franc coins.
- From the dictionary as they stand: "D data buri" · "Woto yaa ãnda rẽnda?" · "Yãmb tõe n booga … ligdi?" (shortened to
  "Y tõe n booga ligdã?") · "… ka zug … ye" (expensive) / "bee zugu" (cheap) · "Fuugã yaa faaga" · "Fuugã kʋdgame" ·
  "Roogẽ wã yaa tʋʋlg" · "Koomã maasa wʋsgo" · "Tʋʋmdã saa" · "Pagã fida a meng ne fu-paale" · "Yaa kõod wa rõodo".
- Pattern-built, native review: "Mam data …", "M ka tar ligd ye", "A ka be ye", "Burã saa", "Lebg n wa beoogo",
  "Fo yaa lɛɛb sõngo", "Fo bãngame n koosẽ", "Vɛɛr-miuugã, pa vɛɛr-pɛɛlgã ye".

## Stage 5 (mo5.json: 82 words, 33 phrases)
- Found: 77 of 82 (69 headwords, 8 in examples). Not found as written: kaarã, neerã (definite -ã of kaare, neere),
  raag-kãsenga (raaga + kãsenga "big", as in the plan's place name), sõng-f / wilg-a (verb + object pronoun).
- Days tẽne, talaato, arba, lamusa, arzũma, sibri, hato are headwords. Body: zugu (head), nifu, yõore, noore, tʋbre, nugu,
  naoore, pʋga are headwords; commands use "Wilg …" (show …).
- From the dictionary as they stand: "A bẽedame" (he is sick) · "yĩns zabdame" (body aches) · "Wẽnd na kõt laafɩ!" ·
  "Wẽnd na kõ-d nindaare" (goodbye) · "Yaas n gũ-ma" (stop and wait for me) · "Yaas bilfu" · "Luk karg tɩ d paam n ta
  tao-tao" · "Ne y waoongo!" · "naoor a tãabo" (three times) · "M baaba yiime" (went out) · "Bobo … hal yɩɩga" (very far) ·
  "loay yalsgo zĩiga" (bus station) · "logtor yiri" (hospital) · Waogdgo, Kʋdgo (Koudougou) · "raag biiga" (market trader).
- Pattern-built, native review: "M zugã / pʋgã zabdame", "Bõe n zabda fo?", "Wẽnd na kõ-f laafɩ", "Kẽng ne laafɩ",
  "Kẽng ne naoore", "M tadgame", "Paas-m bilfu", "Boog ligdã", "M pa tõe n boog ye", "Yaas ka", "Kaarã yiime".

## Stage 6 (mo6.json: 82 words, 37 phrases)
- Found: 79 of 82 (67 headwords, 12 in examples). Not found as written: kʋlengã, gũndgã (definite -ã of kʋlenga, gũndgu),
  tɩgame (tɩge + -ame, like bẽedame).
- From the dictionary as they stand: "A ninga zẽedã yamsem" (salt in the sauce) · "Pibl rʋkã" (cooking pot) · "A rɩɩme n tɩge" ·
  "Kiis bugmã" (put out the fire) · kosge (light), pake / page (open / close), kʋlenga (door), fɩtla (oil lamp) · "A gũsame n neke" ·
  "A pɩɩgda roogã" · "so koom" (bathe) · "yẽn sẽsdga" (toothbrush) · "ning fuugu" (dress) · "wẽnd na kõ-d yʋ-sõngo" (good night) ·
  no-soaka, "wĩndg rɩɩbo", "soke noore" · sagbo, "zom koom" (welcome drink), samsa, bɛnga, nanguri, alkam · "A kẽe zakã pʋga" ·
  sɩmande, gaosgo, goeele, gũndgu, peem-lɛɛga, pilga · bʋʋga, noaaga, baaga, yũuga, naafo (pl. niisi), soaamba · make (try), reeme (play).
- Pattern-built, native review: "Zaab rɩɩbo" (dinner, by analogy with wĩndg rɩɩbo), "Ko-yũud n tar-m", "Kiis / Kosg fɩtlã",
  "M ka rɩ ye", "M na n gũs", "A bee yɛ?", "A bee taablã zugu / gũndgã pʋgẽ / goeelã tẽngre", "Fo mii dʋgre", "Yi yɩnga n reem".

## Stage 7 (mo7.json: 68 words, 33 phrases)
- Found: 61 of 68 (55 headwords, 6 in examples). Not found as written: solemdã (solemde + -ã), solm-m (solme + m),
  noag-nemdo (noaaga + nemdo, like "noag-" compounds), and the personal names Pegdwende, Wẽndyam, Wẽndkũuni, Talato
  (names are not dictionary entries; each is built from headwords: pẽge "praise" + Wẽnde, yam "wisdom", kũuni "gift",
  talaato "Tuesday").
- From the dictionary as they stand: kibsa, tigri, "Rũndã yaa kibs tɩ nebã sũud taaba", "Kẽ n par n wa yi tɩ d loog kibsã",
  yʋʋm-vẽkre · bendre, warba (Mossi dance), yɩɩlle / yɩɩle, nug-poaka, "A wẽeda bendre", sao (dance) · "Wẽnd na kõ-d vẽer ne
  laafɩ", "Wẽnd na kõ laafɩ. Amina!" (Amina = the answer to a good wish), "Mam pẽgda Wẽnnaam", pẽgre · yʋʋre, "Fo yʋʋr la
  bõe?", yʋya, "A pʋda a biigã yʋʋr" · kinkirga (1 bush spirit, 2 twin), kẽema, yao, bi-pɛɛlga, buudu, zu-lukri, lisgu,
  sãamba · solemde / soalma, solme, "M baaba solemdame tɩ m zĩ n kelgdẽ", katre, soaamba, pʋʋgo, ki, yẽgende / yẽgna, ko,
  bʋde, yã-beedo, yã-beed soaba, katem, yam, yam-soaba, "goamã saame" · moaaga, moore, bãngda (scholar).
- Pattern-built, native review: "Moor bãngda" (the final title), "Solemdã saame", "Solm-m solemde", "Wa tɩ d solme",
  "M na n solme", "Mam data zugu / yẽgna", "Katre yaa yã-beed soaba", "M yʋʋr la", "Wa n sao", "Wa tɩ d yɩɩle".
- The tale (hare and hyena share a field: tops / roots) is a West African trickster tale type, told here in our words.
