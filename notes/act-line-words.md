# Act-scene lines in the word check (12/14)

`check:language` used to break down only talk / scene / place lines, so words said in ACT scenes
(shop, kitchen, school, obi ...) never had to be in the word list. Languages whose letters can't mark
their own text (Swahili, Zulu, Lingala) could then miss many words, and their word cards stayed empty.

- 12/14: act lines are checked for the languages in `ACT_LINE_LANGS` (scripts/check-language.ts): **lingala**.
- Turning it on for every language showed about 100 missing words: igbo 43, yoruba 26, swahili 15, twi 7,
  hausa 4, zulu 3 (some are names, some come from lines with a colon). TODO after the rollout: add those words,
  then add each language to `ACT_LINE_LANGS`.
- Lingala also had ~125 topic words missing (the topic words themselves were never checked, because Lingala text
  is only recognised through the word list). Filled 12/14 from the generators' topic tuples.
