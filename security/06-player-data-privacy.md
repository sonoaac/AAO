# Player data and privacy

## Collect as little as possible
| Need | Store | Don't store |
|---|---|---|
| Logging in | provider user id, email | real name, phone, address |
| Progress | lessons, XP, words, titles, settings | voice recordings unless the player chooses to save them |
| Profile | display name, avatar choice | birthday (store "13+ yes/no" if age matters) |

## Children
A language-learning game will attract children, so plan for it before accounts go live.
- **Under 13:**
  - The US **COPPA** law needs verified parental consent before collecting their personal data.
  - **GDPR** sets the age between 13 and 16, depending on the EU country.
- **Nigeria's NDPA 2023** (Data Protection Act) needs a parent's consent for anyone under 18.
- The simplest safe design:
  - **an age check at sign-up** (a neutral "what year were you born?", not "are you 13?")
  - under the age: **play without an account** (browser save, as now) or have a parent create the account
  - no public profile, no chat and no ads personalised for children
- AdSense must be set to treat the site as **child-directed** if children are the audience.

## Players' rights (NDPA, GDPR, CCPA)
- A clear **privacy policy** saying what we collect, why, where it's stored and for how long.
- **Export my data** (a JSON download) and **Delete my account**. Deletion really removes the data, including in the
  provider, after an optional grace period of a few days.
- Get consent before analytics or ad cookies (a cookie banner where it's required). Turning them down must be as easy as accepting.

## Where data lives
- Pick the provider's region on purpose. Data on Nigerian users stored outside Nigeria needs NDPA transfer safeguards.
- Encryption in transit (HTTPS) and at rest (the provider does it).
- Backups follow the same deletion and access rules.

## If something leaks
1. Contain it: rotate keys, end sessions, fix the hole.
2. Work out who and what was affected.
3. Report it to the regulator if required. Under the NDPA and GDPR that's **72 hours** (the NDPC in Nigeria).
4. Tell affected players in plain words what happened and what they should do.
