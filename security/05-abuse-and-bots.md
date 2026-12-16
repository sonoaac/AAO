# Abuse and bots

## Credential stuffing
Attackers try email + password pairs leaked from other sites.
- Rate-limit log-in attempts by **IP**, by **account** and overall. Example: 5 failures per account per 15 minutes, then wait longer and longer.
  Use slow-downs rather than permanent lockouts, because attackers can use lockouts to lock real players out.
- Block passwords that appear in leak lists ([02](02-passwords-and-2fa.md)).
- After unusual activity, show a bot check (Cloudflare Turnstile or hCaptcha, both free) **only then**, not to everyone.

## Account enumeration (finding out who has an account)
Give the same message and take the same time for "wrong password" and "no such account":
- on log-in
- on sign-up ("check your email to continue", even if the address is already registered; the email then says "you already have an account")
- on password reset

## Fake sign-ups and spam
- Email verification before anything social or saved to the cloud.
- Rate-limit sign-ups per IP.
- Block throwaway email domains only if it becomes a problem.

## Cheating (it's a game)
- XP, streaks, titles, chests and leaderboards: the server checks them.
  - limits per lesson
  - lessons in the right order
  - time taken that a human could manage
- Never trust the browser's localStorage numbers once there are accounts.

## When there are social features (friends, chat, names)
- Report and block buttons.
- Filter bad words in display names and chat, in English, French, Igbo and Nigerian Pidgin.
- No private messages between adults and children ([06](06-player-data-privacy.md)).

## Logging
- Log sign-ins, failures, resets, 2FA changes and email changes: when, which account, rough IP.
- **Never** log passwords, tokens, codes or full request bodies.
- Keep logs for a set time (for example 90 days) and then delete them.
