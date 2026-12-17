# Research 2026-12-14: OpenAI in 54ling + phone/social automation + post-performance memory

Nothing built or installed yet. Spending needs an explicit yes from Mark (OpenAI API is pay-per-use).

## 1. OpenAI in 54ling
Constraint: 54ling is fully local (no backend). An OpenAI key must NEVER ship in the browser bundle.
-> Needs one small server route (e.g. Vercel function `api/ai.ts`, key in Vercel env vars, rate limit per device).
For voice: the server mints a short-lived Realtime client secret (`POST /realtime/client_secrets`, `ek_...`, ~1 min), browser connects over WebRTC.

Where it could help (best first):
| Use | API | Notes |
|---|---|---|
| Explain a wrong answer ("why is 'Kedu' wrong here?") | Responses API, small model, structured output | grounded on OUR lesson data (word cards, acceptedAnswers) so it can't invent Igbo |
| Free-chat practice with a village character (text) | Responses API | strict prompt: only use words from lessons already taught; English gloss always |
| Content drafting for Claude/me (offline, dev only) | any model | draft example sentences -> still native review; never auto-publish |
| Voice tutor | Realtime (gpt-realtime-2.1 / -mini) | NOT now: voices are OFF and Mark said AI voices are bad |
| Pronunciation check | transcribe models | weak for Igbo/Yoruba tones; skip |

Quality warning: benchmarks show GPT-class models far below English on African languages
(NaijaRC: GPT-4 Turbo Hausa 48.9%, Igbo 40.9%, Yoruba 33.0% vs English 82.9%; AfroBench/IrokoBench gap 25+ pts;
Yoruba worst, translation hardest). So: the AI must explain using our verified data, never generate new target-language text for learners.
Cost guide (third-party, verify on openai.com/api/pricing): realtime-2.1 audio $32/$64 per 1M in/out tokens, mini $10/$20. Text explain calls with a mini model ~ fractions of a cent each.

Recommended first step (after a yes): "Why?" button on wrong answers -> Vercel function -> small model with the lesson's word cards in the prompt -> 2-sentence English explanation. Cache answers per (question, wrong pick) so each is paid once.

## 2. Plugins for ADB screen access (TikTok first, then YouTube/others)
Have already: skill social-media-research `phone_research.ps1` (TikTok + Shorts search, frames + log, uiautomator dump).
MCP servers that would let Claude drive the phone directly in chat:
| Server | Install | Why |
|---|---|---|
| **mobile-mcp** (mobile-next) - recommended | `claude mcp add mobile-mcp -- npx -y @mobilenext/mobile-mcp@latest` | accessibility tree first (cheap, no image tokens), screenshots when needed; Android + iOS; popular |
| adb-mcp (Go, iksnerd) | `claude mcp add adb -- adb-mcp` | screenshots, UI tree, tap/swipe, logcat; plain adb |
| android-device-mcp-server (PyPI, uvx) | .mcp.json | one call = screenshot + compact UI tree |
| DroidRun MCP | needs DroidRun Portal accessibility APK on the phone | more setup; skip |
All free/open source. Risk: they can tap anything -> keep house rules (Moto G 5G 2024 ZA22363SP7 only, never like/follow/post, ChatGPT-trap check).

## 3. "Smart recollection" after a post (HyperFrames has NO analytics/memory feature)
Loop to build ourselves:
1. Every rendered post gets an id + a `posts/<id>.json` (hook text, length, cuts, caption, sound, language, render file).
2. 24 h and 72 h after Mark posts: read stats.
   - TikTok: API for Business/Display needs an approved developer app -> start with ADB screenshots of TikTok Studio / the video's analytics screen (views, avg watch time, watched full %, retention graph, shares, saves) via mobile-mcp or a new `-App tiktokstats` branch in phone_research.ps1.
   - YouTube Shorts: YouTube Analytics API is free (OAuth, `yt-analytics.readonly`): views, averageViewDuration, audienceWatchRatio curve (contentType SHORTS).
3. Write the numbers into `posts/<id>.json` + one line in `posts/LEARNINGS.md` ("hook X kept 62% at 3 s").
4. Before each new HyperFrames render: read LEARNINGS.md and reuse the best hook/length/caption style.

## Sources
- https://developers.openai.com/api/docs/pricing , https://www.forasoft.com/article/openai-realtime-api-pricing , https://aireiter.com/blog/openai-realtime-api-pricing
- https://developers.openai.com/api/docs/guides/realtime-webrtc , https://developers.openai.com/api/reference/resources/realtime/subresources/client_secrets/methods/create.md
- https://arxiv.org/html/2308.09768v3 (NaijaRC), https://arxiv.org/html/2311.07978v5 (AfroBench), https://arxiv.org/html/2406.03368v1 (IrokoBench), https://arxiv.org/pdf/2610.27269
- https://github.com/mobile-next/mobile-mcp , https://mcpservers.org/id/servers/iksnerd/adb-mcp , https://pypi.org/project/android-device-mcp-server/0.1.2/ , https://github.com/chukfinley/droidrun-mcp-server
- https://ttcalculator.net/learn/tiktok-analytics-api-creators/ , https://sproutsocial.com/insights/tiktok-metrics/
- https://developers.google.com/youtube/analytics/metrics , https://docs.zernio.com/analytics/get-youtube-video-retention
- https://github.com/heygen-com/hyperframes , https://www.heygen.com/research/html-to-video
