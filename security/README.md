# Afroslang security notes

These notes are about keeping **players' accounts** safe: signing up, logging in, sessions, recovery and their data.
They are kept apart from the game notes in `notes/`.

## Where things stand now (12/08)
- **There are no accounts, no sign-in and no backend.** Progress is saved in each player's own browser (localStorage).
  There is no player data on a server to steal, which is the safest place to be.
- Accounts were removed on purpose. **Don't add them back unless the owner asks.** These notes are the plan for when they do.
- `.env` still holds Firebase, Supabase and RevenueCat keys from the old app. The code doesn't read any of them
  (only `import.meta.env.DEV`), so they are not in the build. Never commit `.env`. Rotate any key that has been shared.
- `vercel.json` already sends security headers: a strict CSP, nosniff, DENY framing, a referrer policy and a permissions policy.
  - The permissions policy blocks the microphone (`microphone=()`). Change it if voice recording in the browser comes back.
  - Remove the leftover `/api` rewrite once there's no API.

## Files
| File | What it covers |
|---|---|
| [01-signup-login.md](01-signup-login.md) | How players sign up and log in, which provider to use, the flows |
| [02-passwords-and-2fa.md](02-passwords-and-2fa.md) | Password rules (NIST), hashing, passkeys, 2FA |
| [03-sessions-tokens.md](03-sessions-tokens.md) | Staying logged in safely: cookies, tokens, logout, XSS |
| [04-account-recovery.md](04-account-recovery.md) | Forgotten passwords, lost 2FA, email change, takeover |
| [05-abuse-and-bots.md](05-abuse-and-bots.md) | Rate limits, credential stuffing, fake signups, enumeration |
| [06-player-data-privacy.md](06-player-data-privacy.md) | Collecting little data, children, NDPA/GDPR, deleting data |
| [07-launch-checklist.md](07-launch-checklist.md) | Check every item before accounts go live |
| [08-owner-accounts.md](08-owner-accounts.md) | Protecting the developer's own accounts (Vercel, GitHub, Google, stores) |

## Ground rules
1. **Don't build our own login system.** Use a managed provider (Supabase Auth or Firebase Auth) and lock it down properly.
2. **Collect as little as possible.** We can't leak data we never stored.
3. **The server decides.** Anything the browser sends can be faked: XP, titles, unlocks and who the player is.
4. **Have each change checked by someone else** before anything touching login goes live.
