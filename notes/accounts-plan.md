# Accounts plan (decided 12/09/2026, NOT built yet)

User: "set it so users can access without signing in, but to save progress an account is required, so we will set up security later".

## Decision
- **Playing is open to everyone, with no sign-in.** Every page (landing map, world, lessons, profile) works for a guest. Keep it that way.
- **Saving progress will need an account.** Only signed-in learners get progress kept across devices and visits.
- **Security comes first, accounts after.** Accounts, sign-in and the server-side save are built only after a security pass: auth provider choice, password / social sign-in, data rules, rate limits, privacy page, deleting an account.

## Today (12/09)
- No accounts exist. A guest's progress lives only in this browser's localStorage:
  - `afroslang_progress`, `afroslang_game_<lang>`, `afroslang_avatar`
  - plus settings keys (`afroslang_interface`, `_view`, `_art`, `_sound`, `_world_place_<lang>`)
- Guests' progress is still saved locally for now, so testing keeps working.

## When we build it
1. **Security pass first.** Pick the provider (the old Supabase / Firebase code was removed 12/07, so this is a fresh decision). Never commit keys or `.env`.
2. **Guest mode.** The full game, plus a gentle "Create an account to save your progress" prompt after a lesson and on the profile. Never block play.
3. **On sign-up,** merge the guest's local progress into the account once. Never wipe it.
4. **Decide what a guest keeps locally** after accounts exist: nothing, or this-browser only.
5. **No real money, still.** Ego is earned only.
6. **Update the docs.** CLAUDE.md "no accounts" lines and the privacy page change at the same time.

## Added 12/09: rename + one sign-in for two products
User: "open world separate but shared db, centralizing auth sys" and "CAS centralize auth sys is between .com .app, i am changing the name from afroslang to 54ling".
- **New name: 54ling** (was Afroslang). Visible rename DONE 12/09 ("yes rename it to 54ling keep the logo for now"): tab title + social tags, landing wordmark 54LING, onboarding, learn header + tab title, news, privacy, package name, Capacitor/Android app name. KEPT: the logo file `/Afroslang.png`, localStorage keys `afroslang_*`, app id `com.afroslang.app` (changing it makes a new store app), email addresses (afroslang@gmail.com, support@afroslang.com) until new ones exist, the `AfroslangMascot` component name, the repo folder.
- **Two products:**
  - the lessons app
  - a separate open-world game

  They share one database and one central sign-in (a CAS-style single sign-on) across the **.com** and **.app** domains.
- **What this means for the build:**
  - One account works on both domains: sign in once, and the session is valid on both.
  - Progress, ego, avatar and needs live in the shared database and are keyed by that account.
  - Keep game data serialisable, as `gameState` / `needs` / `avatarState` already are, so it can move server-side.
- **Security pass items to add:**
  - cross-domain session handling (cookies can't be shared across .com / .app, so tokens or a redirect-based ticket flow, CAS style)
  - CORS
  - who may write which data (the game must not be able to grant lesson XP the server didn't check)
- **Rename checklist (when the user says go):**
  - visible name: title, header, logo text, privacy page, news
  - package name
  - app ids (Capacitor android/ios)
  - Do NOT rename localStorage keys (`afroslang_*`) without a migration, or every guest loses their progress.
