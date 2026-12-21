# Garage Swap (personal content, Dec 2026)

Footage: Google Drive > Content testing (IMG_7559 to IMG_7563, shot in that order).
Silent cut. Song added in Instagram: Larry June, "Who Coppin", starting at the top of the track (spoken intro).

## Cut list (31.3 s, 1080x1920, 30 fps)
| # | Clip | Source in-out | What happens |
|---|---|---|---|
| 1 | IMG_7559 | 0.3-5.3 | Camaro rolls out to the street |
| 2 | IMG_7560 | 0.0-4.0 | Garage door opens, Cadillac reveal |
| 3 | IMG_7561 | 2.2-4.6 | Headlights snap on (2.7 s in source) |
| 4 | IMG_7561 | 11.2-17.6 | Cadillac pulls out, low wheel angle |
| 5 | IMG_7562 | 0.0-4.5 | Low roll-by, exhaust |
| 6 | IMG_7563 | 1.0-6.0 | Camaro backs into garage |
| 7 | IMG_7563 | 11.8-15.8 | Camaro headlights on, hold, 0.6 s fade out |

Cut: 6.5 s of the Cadillac sitting with lights on (source 4.6-11.2).
Look: light contrast and saturation bump, soft vignette. No text.

## Re-render
Put the MOVs next to build.py, `python3 build.py`.

---

# Version 2: Car edit (build_caredit.py)

27.4 s, 1080x1920, 30 fps. Original sound kept (song goes on top in Instagram).
- Speed ramps; slow-mo is frame-interpolated from 30 fps (door reveal, Cadillac wheel)
- White flash + smooth zoom-in on both headlights-on moments (no shake: Dr. Glenn doesn't like it)
- Letterbox bars, moody grade, light grain
- Audio: real speed as recorded; sped-up parts keep pitch. Under slow-mo, the real-speed sound plays
  (pitching it down made the engine inaudible on phone speakers). Cadillac sound runs continuously
  from the roll-out (source 10.08 s) into the match cut and exhaust.
- Cadillac pull-out is one continuous match cut: IMG_7561 14.6-15.8 into IMG_7562 0.8-4.5,
  both real speed, matched on the car's position, 0.17 s blend, sound carried across. Exhaust roll-by at real speed.
