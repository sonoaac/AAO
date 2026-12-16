# 54ling privacy / tracking legal audit (2026-12-16)

Not legal advice. Audit of the code + live www.54ling.com, and research on the 2026 lawsuit landscape.

## What the live site loads today
| Item | Where | Before consent? | Risk |
|---|---|---|---|
| Google AdSense `adsbygoogle.js` (ca-pub-1375843273090931) | index.html line 31 | YES, every visit, all countries | HIGH |
| unpkg.com dotlottie-wc script | index.html line 36 | YES (CSP blocks it, so it is broken *and* sends the visitor IP to unpkg) | low, but fix |
| localStorage (afroslang_* keys) | app | n/a | fine: strictly necessary, it is the user's own progress |
| Stripe Payment Link (donate) | DonateDrink.tsx | only on click, opens stripe.com | fine, but disclose |
| Cloudflare + Vercel hosting | infra | server logs (IP) | disclose in policy |
No Meta/TikTok pixel, no GA, no session replay, no chat widget found.

Note: the CSP (script-src self + 2 Google hosts, connect-src self) blocks most of what AdSense needs, and there are no `<ins class="adsbygoogle">` slots, so the ad script probably earns nothing while still being the legal risk.

## Why it matters (2026)
1. **US / California (CIPA §631 wiretap + §638.51 pen register)**: the 2026 suits are about *timing*: third-party tags firing before consent or ignoring opt-out. Courts are split on pen register; a reported SB 690 may stop pen-register private suits from 1 Jan 2027 (unconfirmed, check). Small sites get demand letters too.
2. **COPPA (amended rule, compliance deadline 22 Apr 2026 passed)**: a cartoon, gamified language app can look "directed to children". Ad tech on a kid-directed site without verifiable parental consent = FTC risk. AdSense must then be told the site is child-directed.
3. **EEA / UK / Switzerland**: Google requires a Google-certified TCF CMP to serve personalised ads; ePrivacy/GDPR need opt-in before non-essential cookies.
4. **Nigeria NDPA + GAID 2025 (in force 19 Sep 2025)**: applies to foreign sites that target Nigerians (Igbo/Yoruba/Hausa = target audience). Cookie notice on the homepage with real Accept / Reject before non-essential cookies. Kenya DPA, South Africa POPIA, Ghana are similar.
5. **FTC "deceptive practices"**: the privacy page must match reality.

## Privacy page problems (src/components/legal/PrivacyPage.tsx)
- Says "We do not use third-party tracking cookies": false while AdSense loads (it sets/reads Google cookies, IDs, IP).
- "No payments / nothing to buy": there is a Stripe donate link. Say "optional donations handled by Stripe; we never see card details".
- "Last updated June 2025", "com.afroslang.app", "© 2025", support@afroslang.com: check that the address receives mail.
- Missing: hosting logs (Vercel, Cloudflare), children/age wording, a way to change consent, Nigerian/EU rights wording.

## Options
- **A (recommended): remove AdSense + the unpkg script.** Then 54ling sets no tracking at all, needs no cookie banner (localStorage progress is strictly necessary), and the COPPA ad risk goes away. Keep donations. Delete public/ads.txt and the Google hosts in the vercel.json CSP. Update the privacy page.
- **B: keep ads.** Google's own Privacy & messaging CMP (certified, free) for EEA/UK/CH + a US opt-out + honour GPC; load adsbygoogle.js only after Accept (non-personalised otherwise); set the child-directed tag (or an age screen); widen the CSP for AdSense; rewrite the policy to name Google; add ad slots or there is no point.

## Sources
- https://www.loeb.com/en/insights/publications/2026/04/the-millisecond-problem-how-pre-consent-tracking-is-driving-cipa-lawsuits-in-2026
- https://www.jlaplaw.com/blog/2026/7/19/cipa-amp-website-tracking-litigation-a-working-resource-for-ecommerce-businesses
- https://consentpixel.com/blogs/cipa-case-watch-september-2026/
- https://support.google.com/adsense/answer/13554116?hl=en
- https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule
- https://www.davispolk.com/insights/client-update/ftc-prioritizes-coppa-enforcement-new-compliance-obligations-take-effect
- https://iapp.org/news/a/from-principles-to-practice-operationalizing-nigerias-data-protection-act-through-the-gaid
- https://assets.kpmg.com/content/dam/kpmg/ng/pdf/2025/05/Review%20of%20the%20NDPA%20General%20Application%20and%20Implementation%20Directive%20GAID%202025.pdf
