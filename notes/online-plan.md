# One Africa world: the online plan (12/10/2026, PLAN ONLY, nothing online built)

The user chose "plan it first". Nothing on this page gets built until the user approves it. The security pass in `accounts-plan.md` still comes first.

## What the user asked for (12/10)
- The open world is mostly about learning the language, but culture is a big part too. The idea is **Africa as one**.
- **One big world.** Every language is its own area. You appear in the area of the language you are learning; by default that is the one with your best streak. Switching to Mooré puts you in the Mooré area, but it is still the same world.
- **Servers = countries.** A server is an option inside the world, one per country (Nigeria, Burkina Faso, Kenya…). Different servers can't see each other; inside a server, people interact like on social media.
- **Graphics:** in servers, a 2D or 3D view, whichever looks better, at the best resolution, with **no pixel art**. The current approach fits that: an orthographic Blender render shown sharp at 2x as a 2D scene.
- **Seeing other players:**
  - Anyone can tap anyone's character and interact.
  - If you are not learning their language, the text above them shows as "…": you see that they talk, but not what they say.
  - If you both learn the same language, a **green glow** shows "learning the same" and you can talk in that language.
- **Friends:** add friends and see their streaks.
- **Tourneys.**
- **Jobs:** a job unlocks only after you pass a **timed** test, and it pays that language's money ("get rich"). The timer is what stops cheating (looking answers up takes too long).
- **Money per language:** ego is the Igbo money, so a Mooré learner sees Mooré money (ligdi). No real money anywhere.

## Built offline already (12/10)
- `src/features/live/oneWorld.ts` holds the 15 language areas, with the money word for each (`moneyOf`) and the area you appear in (`homeArea`: the language you're learning, else your best streak). The Live button opens your area: Igbo is playable (Ama Obodo), and the other areas show as "coming soon" inside the same world.
- The wallet is one wallet for the whole of Africa, and its NAME follows the language you are learning (ego for Igbo, ligdi for Mooré…). **Decided 12/10 by the user: keep one wallet with local names.**

## Proposed design (for approval)

### 1. Accounts (prerequisite, see accounts-plan.md)
- Guest play stays open. An account is needed for anything social: friends, servers, tourneys, jobs, cloud save.
- One sign-in for .com and .app (CAS-style ticket redirect).
- Provider choice is still open. Options: Supabase (Postgres + Auth + Realtime in one, free tier), or Firebase (Auth + Firestore + RTDB). My recommendation is Supabase, because the realtime channels give us presence and chat, and Postgres rules suit friends and tourneys. **Any paid tier needs the user's explicit yes.**
- **Age (decided 12/10): players are 16+.**
  - Sign-up asks for the date of birth. Under 16 can still play the lessons as a guest, but gets no account, servers or chat.
  - Chat: the Sims-style language menus stay the main way to talk. 16+ players may also type free text, with a word filter, report, block and mute.
  - Moderation queue for reports. A tighter 18+-only setting is possible later.

### 2. Servers (country rooms)
- A server is a country instance of an area. Example: Igbo area → Nigeria server 1, 2… Each server is capped at about 30 players, and a new one opens when it is full.
- Server list inside the world: country flag, players online, and friends there.
- Realtime: one channel per server. Positions are sent about 5 times a second and smoothed on the screen. Presence shows who is there.
- What the server trusts: positions and emotes only. XP, money and job pay are never sent by the client (see 5).

### 3. Seeing and talking to other players
- Other players appear with their own avatar, name and the languages they learn as small flags.
- **Talk = the same Sims menus as the villagers.** You pick an Igbo line (greeting, Kedụ?, Kedụ aha gị?…). This keeps it safe, because there is no free text, and it is also learning.
- If the other player doesn't share the language, they see your bubble as "…". With 💡 on, they see only that it was "a greeting".
- Shared language → green glow plus "learning the same" chip, and the full menu in that language. A pair who complete an exchange get a small bonus ("you spoke Igbo with Amina").

### 4. Friends + streaks
- Add a friend from their character menu, or by a friend code. Friend requests must be accepted.
- The friends list shows each friend's avatar, languages, current streak, best streak, and whether they are online (and in which server). Tap a friend to join their server.
- Streak nudges: "Amina's streak is 40 days" and similar. No push notifications without asking first.

### 5. Jobs (timed tests → pay)
- Jobs are places in the world: market trader, school helper, guide at the festival, translator at the post office, and more.
- To unlock a job you pass its **timed test**: 10 questions with about 8 seconds each, drawn from that stage's words. Pass at 80% or better. You can retry after a cooldown.
- **Anti-cheat:** the server picks the questions and keeps the answers. The client only sends the answer and the time it took. The server checks the time limit and scores the test itself, and the pay is written by the server. The same timed check runs for each job shift (a short quiz plus a scene task).
- Pay comes in that area's money. Higher jobs pay more and need higher titles, so "getting rich" means learning more.

### 6. Tourneys
- Weekly per-language tourneys: timed rounds against other learners at your level, with a server-held question set.
- There's a bracket, or a leaderboard for the week. Prizes are money, titles and avatar items. **Never real money or prizes.**
- Fairness: everyone is matched by stage, and the same question set goes to every player in a round.

### 7. Data (shared by the lessons app and the open world)
`profiles` (avatar, name, languages, wallet), `progress` (per language: xp, streak, lessons), `friends`, `servers` (country, area, count), `jobs` + `job_passes`, `tourneys` + `entries`, `reports`. Row rules: you can only write your own profile, and money, XP, passes and tourney results are written by server functions only.

### 8. Build order (after approval)
1. Security pass + accounts, with the guest progress merge.
2. Cloud save of progress, wallet and avatar.
3. Friends + streaks. This is useful even before realtime.
4. Jobs with server-checked timed tests.
5. Servers + realtime presence + menu talk, with the "…" and green-glow rules.
6. Tourneys.

## Questions for the user
- Is Supabase OK as the provider, staying on the free tier until you say otherwise? (still open)
- Does "16+ 17+ 18+" mean anything beyond a 16+ minimum, such as different features at 18+? (assumed: 16+ minimum)
