# Sessions and tokens (staying logged in)

## How sessions work with a provider
- Supabase / Firebase give a short-lived **access token** (JWT, about 1 hour) and a long-lived **refresh token**.
- By default the web SDKs keep them in **localStorage**, so any script running on our page can read them.
  This makes **XSS the main way an account gets taken over.**

## Defences against XSS (most important)
- **Keep the strict CSP** in `vercel.json`:
  - `script-src 'self'` with no `'unsafe-inline'` and no `'unsafe-eval'`
  - only add a new script host after a real review
  - the ad hosts (Google AdSense) widen the attack surface: remove them if there are no ads
- In React, never use `dangerouslySetInnerHTML` on anything a user typed (display names, chat, notes).
- Keep few dependencies and run `npm audit` before each release.
- Better still: keep tokens in **httpOnly, Secure, SameSite=Lax cookies** set by a server (Supabase SSR helpers or a small
  Vercel function). Scripts can't read httpOnly cookies.

## Rules for sessions
- **Refresh token rotation on**: each refresh token works once. If an old one is used again, end that whole session (it means it was stolen).
- Sessions end after a while: about 30 days of inactivity, and players can always log out.
- **Log out** clears the tokens from the browser **and** revokes the refresh token on the server.
- **"Log out of all devices"** button in settings. It also runs automatically after a password change, a password reset or turning 2FA on.
- A **devices list** in settings: device, rough place, last seen, and a sign-out button for each.
- Shared or school computers: offer a "Don't keep me signed in" option.

## Checks on the server or database
- Every request reads the user id from the **verified token**, never from the body or the URL.
- Check that the JWT signature is valid, that it hasn't expired, that it's meant for us (audience) and that it came from our provider (issuer).
- CORS: allow only our own domains, never `*` together with credentials.
- If we ever use cookies with our own API, add CSRF protection (SameSite plus a CSRF token for forms).

## Native apps (Capacitor)
- Keep tokens in **Keychain (iOS) / Keystore (Android)** via a secure-storage plugin, not plain Preferences.
- Deep-link callbacks for OAuth use App Links / Universal Links, so another app can't grab the redirect.
