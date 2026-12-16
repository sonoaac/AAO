# Account recovery

Recovery is the side door. Most account takeovers come in through it, not through the login page.

## Forgot password
- Always answer "If that email has an account, we've sent a link". The answer is the same whether the account exists or not.
- Reset links and codes:
  - random, single-use, expire in **15-60 minutes**
  - stored hashed
  - only the newest one works
- The reset page must not leak the token to third parties: no outside scripts or images on it, and the `Referrer-Policy` header (already set).
- After a reset:
  - **sign out everywhere**
  - email "Your password was changed"
  - include a "wasn't you?" link that locks the account and starts recovery
- If 2FA is on, the reset **still asks for the second factor** (or a recovery code). Otherwise the email alone takes over the account.

## Lost 2FA device
- Recovery codes first.
- No codes: use a slow, manual process (wait period plus an email to the old address, like "your 2FA will be removed in 7 days
  unless you cancel"). **Never** remove 2FA because someone asked nicely in support chat.

## Changing email
- Ask for the password or 2FA again first.
- Confirm the **new** email with a link.
- Also email the **old** address: "Your email is being changed to j***@…. Not you? Cancel here." Allow cancelling for a few days.

## Support desk rules (when there's a support channel)
- Staff never ask for passwords or codes.
- Staff can't change emails or remove 2FA without the checks above.
- Write down every manual recovery: who, when, why.

## Signs of a hijacked account (reacting to them)
Things to watch for:
- logins from a new country
- many failed attempts, then a success
- a password change followed by an email change

What to do when they happen:
- ask for step-up verification
- notify the player
- let them lock the account in one tap
