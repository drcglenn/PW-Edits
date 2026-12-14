# PW Edits

Video editing workspace for Peak Wellness Sports Chiropractic.

## Folders

- `scripts/` - Video scripts, hooks, and shot lists
- `captions/` - Instagram and TikTok captions, hashtags, on-screen text
- `edit-notes/` - Edit instructions per video (cuts, b-roll, music, timing)
- `templates/` - Reusable formats (testimonial, rehab demo, athlete spotlight, Peak Player of the Week)
- `brand/` - Fonts, colors, logo usage, caption style rules

## Raw footage

Video files (.mp4, .mov, etc.) are not stored here. Git is not built for large media.
Keep footage in Google Drive and link to it from the edit notes.

## Installed skills

These load automatically whenever Claude Code opens this repo (cloud or on your computer).
Copied from the original GitHub repos on 2026-12-14. Licenses are kept with each one.

| Skill(s) | Source | What it does | Runs where |
|---|---|---|---|
| ffmpeg-skill | kajisho5/ffmpeg-skill | Cut, join, reframe to 9:16, captions, silence removal, loudness, platform exports. Checks its own output | Anywhere (needs FFmpeg + Python) |
| ghost-editor | kurbaitaev/ghost-editor | Raw talking-head recording in, finished vertical reel out: best takes, pause trimming, word-timed captions, SFX, 19 styles | Your Mac (Apple Silicon). Needs a Gemini API key; ElevenLabs optional |
| hyperframes, hyperframes-cli, hyperframes-registry, media-use, slideshow, style-sampling, reverse-any-video, figma, remotion-to-hyperframes | heygen-com/hyperframes | Build motion graphics and videos from HTML; recreate the style of a reference video | Anywhere (needs Node; installs the `hyperframes` npm package) |
| talking-head-b-roll, lower-thirds, explainer-video, animated-infographic, chart-animation, motion-art-direction, animation-principles, javascript-animation, remotion-video, repo-launch-video | iart-ai/motion-skills | B-roll for talking-head videos, lower thirds (name/title bars), explainers, animated stats | Anywhere (needs Node) |
| threejs-* (13) | CloudAI-X/threejs-skills | 3D graphics (e.g. a 3D spine or skeleton animation) | Anywhere |

Source commits: hyperframes 173a698, ffmpeg-skill 041d3f3, ghost-editor cfb2be6,
motion-skills eaa7341, threejs-skills 0e18186.

## Tools (not skills)

These are programs, not instruction files, so they get installed rather than copied:

- Whisper (openai/whisper): speech-to-text for captions and transcripts. `pip install openai-whisper`. On a Mac, ghost-editor uses the faster mlx-whisper version and sets that up itself.
- yt-dlp (yt-dlp/yt-dlp): downloads video from links (your own posts, reference clips). `pip install yt-dlp`. Only for content you own or have rights to use.

## Reference

- awesome-claude-video-skills (zhuyansen): a ranked list of about 680 video skills. It's a directory, not a tool, so it isn't copied here. Browse it at github.com/zhuyansen/awesome-claude-video-skills
