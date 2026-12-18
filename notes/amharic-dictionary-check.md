# Amharic dictionary check (12/17)

Every Amharic word the course uses is checked before native review (rule: target words come from dictionaries /
courses, never from AI alone). Checker: `python -X utf8 -I Downloads/Afroslang_tests/amharic_dict/amdict.py <words>`.

Sources (all free):
- **Wiktionary** Amharic entries (kaikki.org dump, 2,477 entries, CC BY-SA): HEAD = a headword, FORM = a listed inflection.
- **Wikivoyage Amharic phrasebook** (CC BY-SA): PHRASE = the Ge'ez appears in it.
- **FSI Amharic Basic Course** (Obolensky et al., 1964, 2 vols, public domain; archive.org OCR) and the **DLIFLC Amharic
  Cultural Orientation** (US government): their Amharic is in Latin transcription, so a word is matched through its
  consonants (`ethiopic.py` skeleton: ሰላም -> slm). FSI~ = 3+ consonants match; FSI~2 = only 2 consonants (weak: the
  meaning was checked by hand in the source).
- Bilingual references to use next (not free online): Kane, *Amharic-English Dictionary* (1990); Leslau, *Concise
  Amharic Dictionary* (1976); Baeteman, *Dictionnaire amarigna-français* (1929).

## Stage 1 (Adebabay): 128 words, 109 found directly
- FSI~2, checked by meaning in FSI / DLI: ቀስ (slow), ወደ (to), ዋሉ / አመሹ / እደሩ (DLI "indemen walk / aameshaKh",
  "dehinaa ider"), ጋሽ (sir), ማታ (evening), መጡ (you came), እትዬ (madam).
- Not found as such, root found: መብራቱን (መብራት + the object ending -ን), ደክሞኛል (ደከመ "be tired", HEAD),
  እርስዎም (እርስዎ HEAD + -ም "too"), ቅርጫቱን / ይውሰዱ (ወሰደ "take", HEAD; FSI wessede), ሁላችሁም (ሁሉ "all", HEAD),
  ይሻልዎታል (ሻለ "get better"), የሰፈር (ሰፈር "neighbourhood", FSI sefer).
- Not found anywhere free: ቅርጫት (basket), ዳዊት (the name Dawit). Kane / native review.

## Stage 2 (12/17): Gash Tesfaye's house, questions, proverbs

80 new words checked with `amdict.py`: 35 HEAD, 2 FORM, 1 PHRASE, 27 FSI~ (3+ consonants in the FSI course), 5 FSI~2 (2 consonants, a weak match: መጣ, ሲኒ, እዚህ, እድፍ, ጨዋ; each was checked by its meaning in the FSI context), 10 not found as written.
- Not found as written, but the root is found: these are polite command or 1st-person forms of verbs that are in the sources: እፈልጋለሁ (ፈለገ HEAD), ያዳምጡ (አዳመጠ FSI), ይርዱኝ (ረዳ HEAD), ይጠንቀቁ (ተጠነቀቀ HEAD), ይጨፍሩ (ጨፈረ FSI), ተሳሳትኩ (ተሳሳተ FSI), አይዞሽ (አይዞህ FSI). ለእንግዳው = ለ + እንግዳ (HEAD) + -ው. ቅርጫቱ = ቅርጫት + -ው; ቅርጫት itself is in the ProverbEval corpus.
- Dropped: መስተንግዶ (hospitality) was in none of the sources, so it was replaced by ጀበና (FSI).
- **Proverbs** come from ProverbEval (Hugging Face `israel/ProverbEval`, `amh_meaining_generation_english.csv` + `amh_all.csv`, arXiv 2411.05049), which pairs Amharic proverbs with English meanings: ቀስ በቀስ እንቁላል በእግሩ ይሄዳል (approach a goal slowly and steadily), አንድ እጅ እድፍ አያወጣም (amh_all), የአባይ ልጅ ውሃ ጠማው (losing what is abundant), ጅብ ከሄደ ውሻ ጮኸ (complaining after the problem has passed). The word-for-word English is my own; a native speaker should confirm it.
- Native review: በርቱ as the greeting to someone at work, ጨዋ ልጅ / ጥበበኛ as titles, and ምሳሌ የአባቶች ቃል ነው.

## Stage 3 (12/17): school, Meron's stall, Emama's kitchen, classroom, 11-20 + age

101 words checked: 40 HEAD, 2 FORM, 2 PHRASE, 42 FSI~, 7 FSI~2 (weak: ሸጠ-type short words, checked by meaning), 8 not found as written.
- The 8 not found are suffixed forms of words that are found: መጽሐፍ-ዎን (your book), ሰሌዳ-ውን / በ-ሰሌዳ-ው (the board / on the board), ሳህን → ሳህኖቹን (the plates), ቦርሳ-ዎን (your bag), ዕድሜ-ዎ / ዕድሜ-ዬ (your age / my age), ይክፈቱ-ና (open and).
- Not used because no source has them: እስክርቢቶ (pen; እርሳስ pencil instead), ኑ (come, plural).
- The age question ዕድሜዎ ስንት ነው? / ዕድሜዬ … ነው is built from ዕድሜ + ስንት + ነው; the answer pattern "ዕድሜዬ ___ ነው" is in the Preply Amharic introduction guide. Native review.
- Polite singular (ይቀመጡ) vs plural (ተቀመጡ) commands: the teacher uses the plural to the class.

## Stage 4 (12/18): Weyzero Almaz's shop, I want / I have, describing

About 90 new words checked with `amdict.py` before writing: shop goods, colours, numbers 30-50, ብር, on / in / under, want / have / buy / sell, describing words. Almost all are HEAD (Wiktionary) or FSI~ (FSI course); ሰላሳ, ጋቢ, ግን, አዎ / አይ are in the Wikivoyage phrasebook (PHRASE).
- FSI~2 (2 consonants, checked by meaning in FSI): ሸጠ, አለቀ, የእኔ, ይሄ, አለኝ, ወጡ (the wat), ቀስ.
- Not found as written, root found: ያስቀምጡ (አስቀመጠ FSI), ይመልከቱ (ተመልከት FSI), ይቀንሱ (ቀንሱ FSI, ቀነሰ HEAD), ይጨምሩ (ጨመረ HEAD, ጨምሩ FSI), ሳሙናውን / ዳቦውን (ሳሙና / ዳቦ HEAD + -ውን), በቅርጫቱ / ከወንበሩ (ቅርጫት, ወንበር + በ- / ከ- … -ው), ቦርሳዬ / ጫማዬ (+ -ዬ "my").
- Changed after the check: headscarf ሻሽ (no source) -> ነጠላ netela shawl (FSI); flag ባንዲራ (no source) -> ሰንደቅ ዓላማ (FSI); "bargain" is taught as ትንሽ ይቀንሱ (lower it a little) because መደራደር has no source.
- Native review: the polite ይሸጣሉ for an older woman, ረዳኸኝ, ዛሬ ብዙ ሸጥኩ, ሁሉንም መግለጽ ያውቃሉ, ጎበዝ ነጋዴ as the stage title.

## Stage 5 (12/18): Merkato, health, getting around

About 90 new words checked: days ሰኞ..እሁድ (HEAD; እሁድ PHRASE), body parts (all HEAD), health (ሆስፒታል, ሐኪም, ወባ, ሕመም HEAD; መድኃኒት, ጉንፋን, አሞኛል, ያመኛል, ተሻለኝ FSI), transport (መኪና, ጋሪ, መንገድ, ጉዞ, ከተማ HEAD; አውቶቡስ, ሹፌር, ወራጅ, ሂሳብ FSI; ታክሲ PHRASE; ባጃጅ FSI~2, checked by meaning).
- Not found as written, root found: ዓይንዎን / አፍንጫዎን / ጆሮዎን / ሆድዎን (+ -ዎን "your"), ያምዎታል (ያመኛል FSI), ይጠብቁኝ (ጠበቀ HEAD, ይጠብቁ FSI), ይፍጠኑ (ፍጠን FSI), ጨምሩልኝ (ጨምሩ FSI + -ልኝ), አልቀንስም (ቀነሰ HEAD), እረዳዎታለሁ (ረዳ HEAD), ጤናዎን (ጤና HEAD), ቆንጆውን / ቦርሳውን (+ -ውን).
- Changed after the check: "I am sick" ታምሜአለሁ (no source) -> አሞኛል (FSI); fever ትኩሳት (no source) -> ሙቀት "heat" (HEAD); bicycle ብስክሌት (no source) -> ጋሪ horse cart (HEAD); bus station መናኸሪያ (no source) left out; ኑ (no source) left out.
- Native review: ወራጅ አለ as the minibus call, ጤናዎን በደንብ ይጠብቃሉ, የገበያ ልጅ as the stage title, ይማርሽ / ይማርዎ.

## Stage 6 (12/18): Emama's kitchen, daily routine, around the house

About 75 new words checked: kitchen and food (እሳት, ድስት, ጨው, በርበሬ, ጤፍ, ዶሮ, ቆሎ, ጉርሻ, ቁርስ HEAD; ምጣድ, ማብሰል, ያማስሉ, ርቦኛል, ጠምቶኛል, ጠግቤአለሁ, እንብላ FSI; ምሳ PHRASE; ሽሮ, እራት FSI~2 checked by meaning), routine (ጥርስ, ሕልም, ሌሊት, አልጋ HEAD; ተነሺ, ይታጠቡ, ይልበሱ, በላህ, በላሁ, አልበላሁም, እተኛለሁ, እንቅልፍ FSI), house + animals (ግቢ, ውጭ, ክፍል, መስኮት, ፍየል, ውሻ, ድመት, ላም, ጥንቸል HEAD; ሳሎን, ምንጣፍ, መደብ, በረንዳ FSI).
- Not found as written, root found: እንጨቱን / እሳቱ / ግቢውን / ፊትዎን (+ -ኑን / -ዎን), ይጥረጉ / እጠርጋለሁ (ጠረገ HEAD), ይሞክሩ (ሞከረ FSI), እናብስል / እናበስላለን (ማብሰል FSI), እማማ (እናት HEAD; used as the cook's name, "mother").
- "Have you eaten?" is taught to a boy (በላህ?, FSI) because the polite በልተዋል? has no source.
- Native review: ጉርሻ / እንብላ culture notes, ሁሉንም በደንብ ይሠራሉ, ማብሰል as the stage title, እንደምን አደርሽ / እደሪ (Wikivoyage forms).

## Stage 7 (12/18): Meskel, Ethiopian names, ተረት folk tales

About 78 new words checked: the feast (መስቀል, ከበሮ, እስክስታ, ዘፈን, ዘፈነ, ቄስ HEAD; ደመራ, እንኳን አደረሳችሁ / አደረሰዎ / አደረሰን, ጨፈረ, ሰዎች FSI; በዓል, አደይ, ችቦ, አብሮ FSI~2 checked by meaning), names (ፍቅር, ብርሃን, አበበ, መሠረት, ቤተሰብ, ክርስትና, ሕፃን, ወንድም HEAD; ተስፋዬ, መንታ, ኢትዮጵያዊ, ዮናስ FSI; አባቴ, እናቴ, ሊቅ FSI~2), tales (ጅብ, ቀበሮ, እርሻ, ገብስ, ዘራ, ቅጠል, ታሪክ, ጥበበኛ, ነገር HEAD; ተረት, ኦቾሎኒ, ብልጥ, ሆዳም, ይስሙ, ይንገሩኝ FSI; ተረቴን መልሱ፣ አፌን በዳቦ አብሱ: መልሱ FSI, አፌን / አብሱ FSI~2).
- Not found as written, root found: ስሞቻችንን (ስም HEAD), እንዝፈን (ዘፈነ HEAD), ጥበበኛው (ጥበበኛ HEAD), ተረቱን / ተረቴን (ተረት FSI), ሁላችንም (ሁሉ HEAD).
- Changed after the check: greedy ስግብግብ (no source) -> ሆዳም (FSI); "clap" (ማጨብጨብ, no source) left out.
- The fox-and-hyena field tale is the shared African tale type (the Mooré course tells it with the hare); the call "ተረት ተረት" -> "የመሠረት" and the ending "ተረቴን መልሱ፣ አፌን በዳቦ አብሱ" need native review, as does የአማርኛ ሊቅ as the final title.
