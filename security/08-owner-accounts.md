# The developer's own accounts

If someone gets into the developer's accounts, they get every player too: they could change the site, read the database or
publish a fake app update. These accounts need the strongest protection.

## Accounts that matter
| Account | Why it matters | Protect with |
|---|---|---|
| Google / Gmail | password resets for everything else | passkey + authenticator app, backup codes saved, recovery info current |
| Vercel | controls the live site | sign in with Google/GitHub (their 2FA), or its own 2FA |
| GitHub (if used) | the code | passkey / 2FA, never push the home-folder repo |
| Supabase / Firebase | player data | 2FA, a strong unique password, least-privilege team members |
| Google Play / App Store | app updates | 2FA. Keep the Android signing key backed up and offline |
| Domain registrar (if a custom domain) | someone could take over the address | 2FA, registrar lock on |

## Habits
- A **password manager** (Bitwarden or similar) with a unique random password for every account and a long master passphrase.
- **Passkeys first, then an authenticator app, then SMS** (only as the last fallback).
- Keep backup / recovery codes in the password manager **and** on paper.
- Never type a password after clicking a link in an email or DM. Go to the site yourself.
- Every few months, review active sessions, connected apps and access tokens (Vercel: Account → Tokens) and remove old ones.
- **This PC:**
  - Windows Hello / PIN lock and device encryption (BitLocker) turned on.
  - The `vercel login` token is saved on this PC. Log out (`vercel logout`) on any shared machine.
  - The home-folder git repo contains `.ssh/`, `.env.deployment` and other private files: **never push it**.
    If projects go to GitHub, use a separate repo per project.
- Don't install cracked software, "free Robux" tools or random mods. Stolen browser cookies skip passwords and 2FA altogether.

## If an account is compromised
1. Change the password from a clean device and sign out of every session.
2. Check and remove any recovery email/phone, forwarding rule, OAuth app or access token the attacker added.
3. Rotate API keys that account could see (Supabase, Firebase, Vercel tokens).
4. Check recent deployments, database changes and app releases.
