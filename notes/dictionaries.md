# Dictionaries for every 54ling language (research 12/11)

User 12/11: "research also about dictionary, most of african languages has their native dictionary too".
Use: every word in a language's word list (`src/data/<lang>Words.ts`) is checked against that language's reference
dictionary for spelling (hooked letters, tones where the dictionary marks them) and meaning, BEFORE native review.
We look words up; we never copy entries or definitions in bulk (most of these are under copyright). Open sources
(Wiktionary, IgboAPI) may be quoted within their licence. Access was checked only through search results unless
"checked" is written; verify a link before relying on it.

| Language | Native / monolingual | Main bilingual reference | Online (free?) |
|---|---|---|---|
| Hausa | Ƙamusun Hausa (CNHN / Centre for the Study of Nigerian Languages, Bayero University, 2006) | Bargery, Hausa-English Dictionary (1934); Paul Newman, Hausa-English Dictionary (Yale 2007); R. M. Newman, English-Hausa (1990) | Bargery online (bargeryhausa.gotdns.com) was DOWN 12/11 (connection refused); Newman 2007 on archive.org is lending-only |
| Yoruba | (Yoruba Names Project for names) | R. C. Abraham, Dictionary of Modern Yoruba (1958); Agoke, Yorùbá Dictionary for Foreign and Second Language Learners (2024) | Abraham listed online by Lexilogos (host unverified); YorubaName.com free |
| Igbo | - | Echeruo, Igbo-English Dictionary (1998) | IgboAPI / Nkọwa okwu: open-source, multi-dialect (Emezue et al., LREC 2024); Echeruo listed as open access by Cambridge LANGUAGES |
| Swahili | Kamusi ya Kiswahili Sanifu (TUKI, now TATAKI, 3rd ed. 2013) | TUKI Kiswahili-English / English-Kiswahili | TUKI bilingual databases online (per a UDSM paper) |
| Zulu | - | Doke & Vilakazi, Zulu-English Dictionary (1948); Doke et al., English-isiZulu / isiZulu-English (Wits, 4th ed. 2019) | isiZulu.net (free, unverified); Vienna CIEID (free, web-sourced) |
| Shona | Duramazwi reChiShona (ALLEX / ALRI 1996); Duramazwi Guru reChiShona (2001) | Hannan, Standard Shona Dictionary (1959, rev. 1984) | Duramazwi reChiShona searchable at the Univ. of Oslo ALLEX site (free) |
| Chichewa | Mtanthauziramawu wa Chinyanja (Centre for Language Studies, Malawi, 2000) | Steven Paas, Chichewa / Chinyanja Dictionary (43,000+ entries) | chichewadictionary.org: 10 free searches a day |
| Twi | - | Christaller, Dictionary of the Asante and Fante Language called Tshi (Twi) (2nd ed. 1933); Kotey, Twi-English concise | Christaller scanned, free, at the University of Ghana repository (UGSpace) |
| Lingala | - | Kawata Ashem Tem, French-Lingala (~9,000 words) | lingala.be; FreeLang; Glosbe (quality varies) |
| Wolof | - | Diouf, Dictionnaire wolof-français et français-wolof (Karthala 2003, ~9,000 entries); Fal, Santos & Doneux (1990) | Diouf extracts via Lexilogos |
| Somali | Qaamuuska Af-Soomaaliga (Puglielli & Cabdalla Cumar Mansuur, 2012) | Zorc & Osman, Somali-English Dictionary (3rd ed. 1993) | KU English-Somali dictionary (kasc.ku.edu); FreeLang |
| Mooré | Nikièma & Kinda, Dictionnaire orthographique du mooré (1997, one secondary citation) | Alexandre, La langue möré (IFAN 1953, 2 vols) | Webonary Mooré-French-English (SIL, 2021, free, searchable) |
| Amharic | (monolingual not confirmed) | Kane, Amharic-English Dictionary (1990, 2 vols); Leslau, Concise Amharic Dictionary | none free found |
| Arabic | Lisān al-ʿArab (Ibn Manẓūr, 1290); almaany.com | Hans Wehr, Dictionary of Modern Written Arabic | Ejtaal Arabic Almanac (Hans Wehr, Lane, Lisān); 1960 Wehr PDF on archive.org |
| Berber | IRCAM lexicons (Rabat); Amawal (HCA Algeria) | Dallet, Dictionnaire kabyle-français (1982); Taïfi (1991); Haddadou | HCA Amawal PDF free; no IRCAM portal found |

Open fallback for every language: Wiktionary (CC BY-SA; its Hausa, Yoruba, Swahili, Zulu entries often cite the
dictionaries above). Arabic and Berber still need the user's choice (variety / script) before a dictionary is picked.

## Per-language step (added to the build order in notes/languages-rollout.md)
After the word list is written: look up every word (spelling + meaning) in the language's dictionary above and mark
anything that disagrees, then native review. Record the source in the word list's header.

## Sources
Lexilogos dictionary pages (Hausa, Yoruba, Wolof, Somali, Lingala, Mooré, Kabyle, Arabic); Cambridge Language Centre
resource records (Igbo, Twi, Wolof, Somali, Chichewa, Amharic); Bunkyo Univ. paper on the Bargery e-edition; Lexikos
reviews (Swahili TATAKI, Hausa CNHN 2006); ACL Anthology / arXiv 2405.00997 (IgboAPI); UGSpace (Christaller); Univ. of
Oslo ALLEX (Duramazwi); chichewadictionary.org; UCT archive (Doke); OEAW CIEID; Glottolog (Alexandre); Webonary Mooré;
Wikipedia (Hans Wehr, Lisān al-ʿArab); UCLA NELC (Ejtaal); HCA Algeria (Amawal); temehu.com (Tamazight dictionaries).
