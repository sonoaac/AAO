# Sign-up and log-in

## Which provider
Use **Supabase Auth** or **Firebase Auth**. There are keys for both already. Both:
- store passwords properly hashed, so we never see them
- handle email verification, password reset, OAuth (Google / Apple) and rate limits
- work on the web and inside the Capacitor Android / iOS apps

Pick one and remove the other's keys and code. Supabase pairs well with a Postgres table for progress.

**The public key is not a secret.** The Supabase "anon" key and the Firebase web config are public by design and end up in
the browser. What protects the data is the **rules**:
- **Supabase:** turn on Row Level Security (RLS) on **every** table, with policies such as `auth.uid() = user_id`.
  A table without RLS can be read and written by anyone who has the public key.
- **Firebase:** Firestore / Storage security rules with `request.auth.uid == userId`. Never ship "test mode" rules.
- The **service-role / admin key** never goes in the app, in `.env` with a `VITE_` prefix, or in git.
  `VITE_` variables are built into the public bundle.

## Ways to sign in, best first
1. **Continue with Google / Apple.**
   - We store no password, and Google and Apple handle 2FA.
   - Apple's App Store requires Sign in with Apple if the iOS app offers other social logins.
2. **Passkey** (fingerprint, face or PIN on the device).
   - Can't be phished and there's no password to leak. Supabase and Firebase support it, or use a WebAuthn library.
3. **Email magic link / one-time code.**
   - No password, and the email inbox becomes the key.
   - Codes expire in about 10 minutes, work once, and are compared in constant time.
4. **Email + password.** Offer it only alongside the options above. Rules are in [02](02-passwords-and-2fa.md).

## Sign-up flow
1. Ask only for an email (or use Google / Apple). Ask for a display name later. **Don't ask for a real name, phone number or birthday**
   unless they're needed (an age check is in [06](06-player-data-privacy.md)).
2. **Verify the email** before the account can do anything that matters: saving to the cloud, friends, public profile.
3. Display names:
   - filter them for slurs and impersonation ("admin", "Afroslang", "support")
   - limit the length and characters
   - normalise Unicode lookalikes so names can't impersonate others
4. Bring over the browser progress already saved under that browser (`afroslang_game_<lang>`) **once**, on the server. Check that
   it's sensible: XP within limits, lessons in order. Don't trust it blindly.

## Log-in flow
- **Same error for everything:** "Email or password is wrong". Never say "no account with that email" (more in [05](05-abuse-and-bots.md)).
- Rate-limit by account **and** by IP address. Slow down after failures rather than locking the account forever.
- Send an email on a **new-device login**: "New sign-in from Chrome on Android, Lagos. Wasn't you? Secure your account."
- Always use HTTPS. Vercel does this, and `upgrade-insecure-requests` is already in the CSP.
- **Native apps:** use the system browser or the native Google / Apple sheet for OAuth, never an embedded WebView login page.
  Use PKCE.

## Things the server must decide, not the browser
- who the player is (take the id from the verified session token, never from a field in the request)
- XP, streaks, titles, chests, leaderboards. Anything that can be bragged about can be cheated, so check it on the server.
