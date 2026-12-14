# Mr. Butch Hype Reel (Dec 2026)

Session: 12/8/26 workout, trap bar deadlift PR at 205 lb.
Footage: Google Drive > Mr. Butch (IMG_7508 to IMG_7511). IMG_7506 unused (1 s, camera swing).

## Output
- 1080x1920, 30 fps, 18 s
- MrButch_Hype_Reel.mp4: with a 100 BPM beat (synthesized here, no licensing issues) + CC0 SFX
- MrButch_Hype_Reel_NoMusic.mp4: no audio, for adding trending audio in Instagram

## Cut list
| # | Clip | Source in | Length | On-screen text |
|---|---|---|---|---|
| 1 | IMG_7509 trap bar deadlift | 0.0 s | 3.6 s | 70 YEARS OLD. / TWO NEW KNEES. |
| 2 | IMG_7511 squatted jammer-arm rows | 1.6 s | 3.0 s | JAMMER ROWS |
| 3 | IMG_7508 half-kneeling banded rotation | 5.4 s | 3.0 s | BANDED ROTATIONS |
| 4 | IMG_7510 elliptical sprints | 3.6 s | 3.0 s | ELLIPTICAL SPRINTS |
| 5 | IMG_7509 fist bump | 6.9 s | 2.4 s | NEW PR. / 205 LB TRAP BAR |
| 6 | End card | - | 3.0 s | PW logo / STAFFORD, TX / PUT IN THE WORK. |

## Look
- iPhone HDR (HLG) tone-mapped to SDR so it doesn't look washed out on IG
- Center-cropped from 3:4 to 9:16, light contrast/saturation bump
- Inter Black, white + PW green (#2FBF5A), upper third to stay off the subject and clear of IG UI

## Re-render
Put the MOVs and `logo.png` (Drive: PW Logo.png) next to build.py, then `python3 build.py`.
Edit the SEGS list to change clips, timing or text.

## Before posting
- Patient's written marketing authorization on file (shows age and knee replacements)

---

# Version 2: Cinematic cut (build_cine.py)

Modeled on a reference reel's structure (fast intro, text on black, quick-cut montage, moody grade).
Their audio and branding are not used.

- 15 s, 1080x1920, 24 fps
- 0 to 1.9 s: 4 quick shots
- 1.9 to 4.9 s: black screen text: SEVENTY... / two new knees / and still setting / PRs.
- 4.9 to 12.8 s: 15 cuts at 0.42 s (144 BPM), ends on the fist bump. All elliptical shots are from the sprint interval (10 to 13 s of IMG_7510) at real speed, no slow-mo.
  Small letter-spaced "205 LB. NEW PR." held in the center
- 12.8 to 15 s: logo + STAFFORD, TX
- Grade: crushed blacks, muted color, cool shadows, warm highlights, vignette, light grain
- Audio: synthesized half-time beat that drops to a low drone under the black-screen text, boom on "PRs."
- Voiceover idea: record "Seventy. Two new knees. And still setting PRs." timed to the black-screen text (1.9 to 4.9 s)
