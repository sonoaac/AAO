# Checklist before accounts go live

Tick each line only after it has been tested, not just set up.

## Provider and data
- [ ] One auth provider chosen. The other's keys and code are removed from `.env` and `src/`.
- [ ] Supabase: **RLS on for every table**, policies tested with a second test account (can't read or write the other's rows).
      Firebase: security rules tested in the emulator, no test-mode rules.
- [ ] No service-role or admin key in the app, the bundle (`dist/`), git or any `VITE_` variable. Search `dist/` to check.
- [ ] Old keys that were ever shared or committed have been rotated.

## Sign-up and log-in
- [ ] Email verification is required.
- [ ] Google / Apple / passkey work on the web, on Android and on iOS (system browser, PKCE).
- [ ] Password rules follow [02](02-passwords-and-2fa.md), including the leaked-password check.
- [ ] The same messages for "no account" and "wrong password", and for reset and sign-up.
- [ ] Rate limits on log-in, sign-up and reset are tested (make 20 bad attempts and see them slow down).
- [ ] An email is sent for a new device, a password change, an email change and a 2FA change.

## Sessions
- [ ] Refresh token rotation is on.
- [ ] Logout revokes the session on the server.
- [ ] "Log out everywhere" works and runs after a password reset.
- [ ] CSP has no `unsafe-inline` / `unsafe-eval` for scripts. No `dangerouslySetInnerHTML` on user text.
- [ ] `npm audit` shows nothing high or critical.

## Recovery
- [ ] Reset links work once and expire.
- [ ] 2FA is still asked for after a reset.
- [ ] Changing email notifies the old address.
- [ ] Recovery codes work once each.

## Privacy
- [ ] Age check, and the under-age path works.
- [ ] Privacy policy is published and linked from sign-up.
- [ ] Export and delete account both work.
- [ ] Cookie / analytics consent is in place where needed.

## Last checks
- [ ] Check the site on securityheaders.com and the SSL Labs test.
- [ ] Try the login with the OWASP ASVS level 1 "Authentication" and "Session" sections.
- [ ] Have a second person look over the setup.
