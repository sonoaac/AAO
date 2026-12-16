# Ndụ Obodo: the game layer for Igbo stage 1 (12/07/2026)

User: "I want to come back to addicting gaming language learning, fully functioning, at least stage 1 of Igbo, all including the path interactive. Research Lagos Life and our Roblox game 9ja beta." Main page (landing map) left as it is.

## Research
**Lagos Life** (lagoslife.app, a browser life-sim launched 1 Oct 2026 that went viral in Nigeria; [Condia](https://thecondia.com/lagos-life-game/), [WithinNigeria](https://www.withinnigeria.com/2026/10/09/lagos-life-game-how-to-play-nigerias-viral-life-simulator-and-build-your-virtual-life/), [aiidelist](https://aiidelist.com/blog/lagos-life-game-guide-2026)):
- **Loop:** make a character, get a job, pay rent, eat, sleep, meet people. Sims-style, in the browser, no download, shared by link.
- **Needs:** hunger, energy, hygiene, bladder, fun, social. Low needs hurt mood and work.
- **Progression:** 23 careers × 5 levels at real Lagos places (CcHub, Ikoyi Golf Club, UNILAG, Balogun, Amala Shitta…).
- **Hooks:**
  - The start lottery (Nepo Baby / LAPO Baby / UNILAG Fresher, no reroll).
  - Weekly rent and a 6 pm daily payout.
  - A weekly governor election.
  - Real places and in-jokes everyone recognises (the "nightclub on day two" trap).

**My 9ja Life / BETA+ (our Roblox game):**
- Day/night with NEPA cuts and a generator hum.
- A phone with apps.
- NPC lines that depend on who you are (honorifics, time of day, owner or stranger).
- EduService courses that award titles shown before your name ("H.E.").
- Jobs with shifts, owambe parties, Sims-style needs and houses.

## What carries over to language learning
| Life-sim hook | Ndụ Obodo version |
|---|---|
| Real clock, day/night | **Greeting of the moment** on the path (Ụtụtụ ọma / Ehihie ọma / Mgbede ọma / Ka chi foo), tap to hear it. The real time teaches the greeting. |
| Places + people you visit | **Interactive village path**: each stage-1 lesson is a villager standing in Ama Obodo. The next one has a "!" over their head. Tap them and they talk in Igbo, then you help them (the lesson). |
| NPC lines depend on you | Villagers greet you by name and change their line as your **friendship** with them grows (♥ to ♥♥♥). |
| Small daily things to do | **Encounters**: a goat, a pot of water and a yam lie around the square. Tap one, answer one question, and the word goes into your album. 3 a day. |
| Daily payout / rent | **Daily quests** (3 a day), a chest to open, a streak flame |
| Titles (EduService "H.E.") | **Titles**: Ọbịa (visitor) → Nwa Obodo (child of the village) after the village head's test, shown under your name |
| Collect / own things | **Akwụkwọ Okwu (word album)**: every Igbo word you get right becomes a card, with 1–3 stars for mastery |
| Juice | **Combo** in lessons (🔥 x5 = bonus XP), sounds (WebAudio, no files), confetti and count-ups on the finish screen |

No money, shop, hearts or accounts. Those were removed on purpose (12/07). Everything is saved locally.

## Stage 1 lessons (all hand-made now)
1. Ndewo! Meet Ugo and Adaeze (talk)
2. In Adaeze's room: everyday words (room scene + typing)
3. Ụda Igbo: the sounds
4. Ebee ka ahịa dị? Finding the way (road + veranda)
5. Revision (the chest)
6. **NEW** Ụtụtụ ọma! A day in Ama Obodo: greetings through the day, sorry / please, meeting Ichie Nnamdi the elder
7. **NEW** Ule Ichie: the village head's test (boss, mixed). Pass it to earn the title Nwa Obodo.

Every new Igbo word or phrase needs a native-speaker check (see the review list in the language-check skill).

## Built 12/07

- Village path (VillageStreet) for stage 1 in both the Path and World views, talk sheets with 🔊, "!" quest-giver, hearts, chest, daily encounters, time-of-day greeting with the learner's name.
- Daily quests sheet, word album, combo counter + sounds, the new lesson-complete screen (villager thanks you, title ceremony after the boss lesson).
- Two new stage-1 lessons (a day in the village, the village head's test) and the elder Ichie Nnamdi (Blender, pixelized).
- Need native review: Ụtụtụ / Ehihie / Mgbede ọma, Ka chi foo, Ndo, Nnọọ nwa m, Biko nye m mmiri, Ị bụ nwa obodo, Gee ntị, Meghee akpati, ewu / ọkụkọ / ji / ite / nkịta.

## 12/08

- Voices switched off (`VOICE_ON` in `src/utils/voiceSwitch.ts`) until real recordings exist.
- Stage 2 "At the Obi" built: 7 lessons, same village path, new title Ezigbo Nwa.
- Needs native review: Nnọọ n'Obi, Biko nọdụ ala, Nna anyị / Nne anyị, Daalụ maka ịbịa, Bịa ebe a, Ka emesịa, Daalụ nke ukwuu, Were ya, Ị chọrọ ji?, mmiri ọzọ, Achọrọ m, Biko gbaghara m, Ọ nweghị nsogbu, Nyere m aka, Ị bụ ezigbo enyi, Bilie, Lee (anya), Gbaa egwu, Ị ma egwu, Onye wetara ọjị wetara ndụ, Chukwu gọzie gị, Ise, Rie ọjị, Ndụ dị mma, Ezigbo nwa, Ọgbakọ.

## 12/09 research for the Sims-style rooms ("free world movement, Sims similar, e.g. create a meal for me")

**Lagos Life (re-checked 12/09):** the web sources (Condia, WithinNigeria, aiidelist, Arise) confirm a free browser life-sim, open world in third person, 6 needs (hunger, energy, hygiene, bladder, fun, social), jobs, rent, real players. No source describes how cooking works. 18+ under its terms, has paid extras. Nothing new beyond the 12/07 notes.

**My 9ja Life / BETA+ (the user's Roblox game, `RobloxGames/LivingIn9ja/src`):**
- `LiveView.client.luau` = Sims "live mode": inside a house the camera goes to an angled overhead view, walls cut down, roof off. Tap the floor = walk there (pathfinding, a marker shows where); tap furniture = walk up and use it. Keys / joystick still work and cancel a tap-walk. A drag turns the camera. A top card says whose place it is; the bottom bar has Together, Dance, Wave, Message.
- `NeedsService.server.luau`: 4 needs on an always-visible chip (⚡ energy, 🍲 food, 🧼 hygiene, 🎮 fun), dropping per minute, with a warning line in Naija talk when low. Every piece of furniture = a USES row (gain, seconds busy, message): fridge +25 food, cook +60 (5 s busy), shower, TV, read, etc. "+25 🍲" floaters and a "busy" line while you do it.
- Cooking: market ingredients bought at stalls go into a pantry; cooking with pantry food fills more ("fresh market food: egusi soup and pounded yam").
- NPC lines change with who you are, the time of day and whose house it is.

**What Afroslang takes (no money, earned only):**
- Overhead room, tap the floor to walk, tap a thing to walk up and get an Igbo action menu (the verb is the lesson).
- A small needs chip (Agụụ hunger / Ike energy / Ọṅụ fun) that Igbo actions fill. Low needs = a villager comments in Igbo.
- Cooking as a chain with a pantry: buy at the market stall in Igbo -> carry home -> cook -> serve. Wrong ingredient = the cook reacts.
- "Busy" bar + floaters while an action runs, and the person who asked reacts in Igbo.
