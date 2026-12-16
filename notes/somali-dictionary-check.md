# Somali dictionary check (12/16)

Every Somali word in the new course is checked with `sodict.py` (scratchpad) against full texts on archive.org:
- **Larajasse 1897**, Somali-English and English-Somali dictionary (cu31924026888820), old spelling
- **Kirk 1905**, A grammar of the Somali language (grammarofsomalil00kirkuoft) + Notes on the Somali language
- **Sampson**, Practical grammar (practicalgramma00sampgoog)
- **ERIC ED036423**, a Peace Corps / FSI Somali course
- **Modern Somali spelling**: a Somali phrasebook (SomaliPhrasebook) and the 2016 novel *Ilmada Ilmaha*

The checker folds old spellings to the modern Latin script (kh->h, x->h, dh->d, c dropped, w->u, y->i, doubles collapsed), so
Larajasse's "dhawow", "bidih" and "korrah" count as hits. It also reports which words appear in the modern texts.

## Stage 1 (so1.json: 156 words, 54 phrases)
- Found: 147 of 156 (131 also in the modern texts).
- Changed after the check:
  - basket "dambiil" -> **kolay**: Larajasse has "kolai = basket", and the phrasebook has "kubbadda kolayga" (basketball).
  - ball "kubad" -> **kubbad**: the phrasebook spelling.
- Not found as written. Each one is an inflected form, or a loan from Arabic:
  - assalaamu / calaykum / wacalaykum: Arabic greeting; Kirk writes "Salam aleikum".
  - alxamdulillaah: Arabic; the novel has "Alxamdu…".
  - suuqu, qorraxdu, reerku: subject forms of suuq, qorrax, reer, which are all found.
  - shaahan: shaah (found) + "-an" = this.
- Found in old spelling only (the modern sources are short): salaam, dhawoow, shid, dami, leexo, agtiisa, tagay, taqaannaa,
  eedo, tagayaa, hodan.
- Every line still needs native review (especially the focus words baa / ayaa / waa and the verb endings).

## Stage 2 (so2.json: 129 words, 48 phrases)
- Found: 103 of 129 (91 also in the modern texts).
- **Proverbs:** the downloaded sources hold none, and Kapchits' proverb dictionaries on archive.org are lending-only. So the four proverbs
  were taken from the Somali Wikipedia page **Maahmaah** (so.wikipedia.org/wiki/Maahmaah), a list written by Somali speakers:
  - Far keliya fool ma dhaqdo
  - Nimaan dhul marin dhaayo la'
  - Qunyar socde qodaxi ma mudo
  - Aqoon la'aan waa iftiin la'aan
  - Kor waayeel waa wada indho (used in a tip)

  The English meanings are word-by-word from Larajasse: far, fool, dhaq, dhul, dhaayo, qunyar, mud, aqoon, iftiin, and "hodah" = thorn.
  The Times of Israel essays by Mohamed Osman give the same reading of "Far keliya…" (one finger cannot wash a face).
- Not found as written. All of these are inflected forms whose roots are found:
  - qaldamay (qalad), dhaawacmay (dhaawac), welwelin (welwel), gaajaysanahay (gaajo), harraadsanahay (harraad),
    lumtay (lum), ooynaysaa (ooy), dhaqdo (dhaq)
  - maahmaahda / -dan / -yada (maahmaah = "mahmah" in Larajasse), koobkan (koob), murtidii (murti), weydiisay (weydii),
    shaqayno (shaqo; the modern texts have shaqaysto, shaqeeyaan)
  - wadajir (wada + jir)
- Martisoor (hospitality) and Bismillaah are not in the old dictionaries. Martisoor = marti (guest) + soor (food); native check needed.

## Stage 3 (so3.json: 100 words, 40 phrases)
- Found: 83 of 100 (69 also in the modern texts).
- Changed after the check:
  - firewood = **xaabo**: Larajasse "habo = fuel, firewood". Wood is "hori, pl. -yo" = qori / qoryo.
  - point at the board: "farta ku fiiq" -> **tilmaan** (point out); tilmaan is in the modern texts.
  - wipe the board: "masax" -> **tirtir** (wipe off, erase); the phrasebook has "tirtire".
  - birthday wish: "Cimri dheer" -> **Cimrigaagu ha raago**, from Larajasse's "'emrigagu ha rago, may your life be prolonged".
    The novel has "Cimrigaygu".
  - bless = barakee: Larajasse "bless, v.tr., barakadai".
- Not found as written. These are inflected forms of found roots:
  - boorsadaada, sabuuradda, buugaagtiinna, saxamada, qalinkaaga, nasashada, dhalashadayda, tirinta / tirodan (tiri),
    dhammaanteen (dhammaan), bislaatay (Larajasse "bisishahai" = ripe)
- macallimad (woman teacher) = macallin + -ad, the usual feminine ending; native check needed.

## Stage 4 (so4.json: 113 words, 30 phrases)
- Found: 93 of 113 (82 also in the modern texts). Every word not found is an inflected form of a root that was found:
  - rootiga, ukunta, koobka, shaatiga, boorsadayda, maraqu and similar
  - caawisay (caawi), iibsanayaa / iibisaa (iibso / iibi), sharxi (sharax, in the novel)
- Changed after the check:
  - seller "iibiye" (not found) -> **baayacmushtar**. Larajasse has "Merchant, n., baya mushtari".
- Colours: cas, cad, madow, jaalle, cagaar, buluug.
- Cloth stall: maro, shaati, koofiyad, kabo, masar. All found.
- Change (money back) = haraa: Larajasse "hara", old spelling.

## Stage 5 (so5.json: 123 words, 32 phrases)
- Found: 109 of 123 (86 also in the modern texts).
- Not found as written. These are inflected forms of found roots, or place names:
  - shaatigan, ishaada, sankaaga, dhegtaada, gacantaada, lugtaada
  - xanuunaya / xanuunayaa (xanuun); dawadan (dawo); boosteejada (boosteejo); lumtay (lun)
  - isbitaal: the texts have **isbitaalka** (the hospital)
  - Baydhabo (a town)
- Changed before writing, because these words were not found:
  - customer "macmiil" -> **mushtari** (Larajasse "baya mushtari")
  - "Allaha ku caafiyo" -> **Ilaahay caafimaad ha ku siiyo** (caafimaad = health, in Larajasse as "afimad")
  - "dhaqso" -> **degdeg**
  - "booqo" -> **i soo arag**
- Days: Isniin, Talaado, Arbaca (Larajasse "arbaha"), Khamiis, Jimce, Sabti, Axad.
- Sick = buka (Larajasse "ill, a., ... (sick) buka").

## Stage 6 (so6.json: 107 words, 22 phrases)
- Found: 82 of 107 (63 also in the modern texts).
- Roots and Larajasse spellings for the words not found as written:
  - hungry **gaajaysan**: Larajasse "gajaisan, a., hungry"; the modern texts have gaajaysan.
  - thirsty: harraad (phrasebook "harraadantahay").
  - full: dhereg (Larajasse); stir **walaaq** (Larajasse "stir, v.tr., ... walah"); hare **bakayle** (Larajasse "bakatla").
  - Inflected forms of found roots: karinno / karinaynaa (karis), cusbada (cusbo), qadadu, cashadu, deyrka, bisaddu, xaaqayaa, qubeysanayaa.
- Changed after the check:
  - "a cook" = "karise" (not found) -> **Cunto karinta waad taqaannaa** ("you know cooking"), from Larajasse "cook, n., deriya karis, sor karis".
- Dish names, not in the dictionaries: canjeero, sambuusi, bariis iskukaris. Source them from the food references in notes/somali-dishes.md, then native review.

## Stage 7 (so7.json: 102 words, 23 phrases)
- Found: 87 of 102 (68 also in the modern texts).
- Not found as written. These are inflected forms of found roots:
  - xorriyadda, durbaanka, heesno, garaacday, bislaaday, buluugga, magacyadayada, qaraabadayda, sheekadaadu, dhegaysta, ugaarsi (ugaar)
- Larajasse spellings for the roots:
  - fox **dawaco** = Larajasse "dawa'o"
  - divide **qaybi** = Larajasse "haibi"
  - prayer **duco** = Larajasse "du'o"
- xalwo is the name of a sweet; native review.
- Tale sources:
  - Opening "Sheeko sheeko!" / "Sheeko xariir!": USAID 2030 "The Next Generation of Storytellers" (Mogadishu Book Fair). The novel text has "Sheeko xariireed".
  - The tale of the lion, the hyena and the fox sharing the camel: "The Lion, King of the Animals", ethiopianfolktales.com (Somalia, narrated by Osman Abdulahi Ahmed), and the "parable of predation" in Somali animal tales (Lilius 2006).
  - The closing "Sheekadii waa dhammaatay" is plain Somali, not a sourced formula; native review.
- Names: SBS Cultural Atlas, Somali naming. A person's name is followed by the father's and the grandfather's names; male twins are often Xasan + Xuseen. No seventh-day naming detail was found, so the lessons say only "magac bixin".
