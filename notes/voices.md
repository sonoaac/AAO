# Igbo voices (12/07/2026)

User: "AI vocals are bad". Use real recorded voices.

## Research: is there free real Igbo audio we can ship?
| Source | What it is | Can we use it? |
|---|---|---|
| [Nkọwa okwu / IgboAPI](https://nkowaokwu.com/about) | ~4,500 words recorded by native-speaker volunteers | Code is [Apache-2.0](https://github.com/nkowaokwu/igbo_api), but that doesn't clearly cover the audio; the [terms](https://nkowaokwu.com/terms) read as personal, non-commercial use. **Ask them first.** |
| [Hugging Face igbo-dict](https://huggingface.co/datasets/nkowaokwu/ibo-dict) | ~25,500 word clips | Gated, licence not stated |
| Meta MMS-TTS ibo, [Soro-TTS](https://huggingface.co/Shinzmann/soro-tts-ibo) | Igbo text-to-speech | CC BY-NC 4.0 (non-commercial), synthetic |
| [YarnGPT2](https://huggingface.co/saheedniyi/YarnGPT2) Igbo | TTS | CC BY-NC-SA 4.0, synthetic |
| [IkengaTTS](https://chimezie90.github.io/igbotts/ikengaTTS_paper.pdf) | TTS paper | Licence unknown, page 404 |
| [Speech Accent Archive](https://accent.gmu.edu/language/igbo/) | Igbo speakers reading English | BY-NC-SA, not Igbo words |
| [UCLA phonetics archive](https://archive.phonetics.ucla.edu/Language/IBO/ibo.html) | Scattered Igbo recordings | CC, variant unclear, few words |
| [Lingua Libre](https://meta.wikimedia.org/wiki/Lingua_Libre) / Commons | Word recordings | Very thin Igbo coverage |
| [Common Voice Igbo](https://datacollective.mozillafoundation.org/datasets/cmj8u3p9a00c5nxxb7jwi217j) | Read sentences | Sentences, not our words |

**Conclusion:** record our own. A native Igbo speaker is best, because tone changes meaning (*mmá* goodness, *mmà* knife).

## How to record
1. `npm run record:igbo` in `Downloads/Afroslang`.
2. Open http://localhost:4320 in Chrome or Edge and allow the microphone.
3. **R** = record / stop, **P** = play back, **↓ ↑** = next / previous, ✕ = delete a take. It saves, plays the take back and moves on.
4. Order on the page: the characters' lines lesson by lesson, then answers, praise, phrases, single words (~193 items).

Nothing is uploaded: everything stays on this PC until the app is deployed.

## How it works
- Takes: `art/voice/raw/<slug>.webm` → ffmpeg trims the silence, levels to -16 LUFS, writes mono MP3 → `public/audio/igbo/<slug>.mp3`, listed in `manifest.json` (key = `igboKey(text)`).
- App: `src/utils/igboVoice.ts` `speakIgbo()` tries the whole phrase's recording, then its words one after another, then falls back to the old robot voice. Every 🔊 uses it: talk cards, room / road / ball scenes, word cards, listening questions, the tone drill.
- Tested 12/07 with a generated tone: the app played the MP3 and the robot voice stayed silent. The test take was deleted.

## Status
Nothing recorded yet. New words and lines appear on the recorder page by themselves, because the list is built from the lesson data.
