# Passwords and 2FA

## Password rules (NIST SP 800-63B, the current standard)
**Do:**
- Require at least **8 characters**, and recommend 15 or more. Allow at least **64**.
- Allow **any characters**: spaces, emoji, Igbo letters (ị ọ ụ ṅ). Normalise Unicode (NFKC) before hashing.
- **Check new passwords against leaked lists.** Have I Been Pwned's "Pwned Passwords" k-anonymity API only sends the
  first 5 characters of the hash. Supabase has a "leaked password protection" setting.
- Block obvious ones: "password", "afroslang", "12345678", or the player's own email.
- Show a strength meter (zxcvbn) and a **show password** button. Allow pasting, so password managers work.

**Don't:**
- force mixed case, numbers or symbols (people write `Password1!`)
- force password changes on a timer. Only force a change when there's evidence of a leak.
- use password hints or "security questions" (a mother's maiden name is public)
- limit the length to something short, or quietly cut passwords short

## Storing passwords
- The provider does this. If we ever have to do it ourselves, use **Argon2id** (or bcrypt cost 12 or more), with a unique salt per user.
- Never log passwords, never email them, never keep them in plain text, not even briefly.

## 2FA for players
Offer it in this order, and make it **optional but encouraged** (a badge or a small reward when it's turned on is fine):
1. **Passkeys.** They are already two factors in one (the device plus a fingerprint or PIN).
2. **Authenticator app (TOTP).**
   - Show a QR code with a 6-digit code that changes every 30 s.
   - Allow ±1 time step, and refuse a code that has already been used.
3. **Email code.** Fine as a fallback.
4. **SMS.**
   - Avoid it if possible: it costs money per message, and SIM-swap attacks are common.
   - If used, it's a fallback only.

## When 2FA is turned on
- Give **10 one-time recovery codes** and ask the player to save them. Store them hashed.
- Ask for 2FA again ("step-up") before **sensitive actions**:
  - changing email or password
  - turning 2FA off
  - deleting the account
  - linking a new login method
- Email the player every time 2FA is turned on or off.

## Messages to players (in-app tips)
- "Use a password you don't use anywhere else."
- "Afroslang will never ask for your password or code in a message."
