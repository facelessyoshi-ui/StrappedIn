# Strapped In — production backup

Backup of the Strapped In channel's episode files ("What It Was Like Inside …").

## Episode 12: Skylab 2 (`ep12-skylab2/`)

| Folder | What's in it |
| --- | --- |
| `deliverables/` | Final video (Git LFS), subtitles, YouTube upload kit, ready-to-paste description, credits, script v3 |
| `deliverables/thumbnails/` | Three 1280×720 thumbnails (A is the main one) and the script that builds them |
| `deliverables/shorts/` | The three Shorts, their 1080×1920 covers, titles, descriptions and hashtags |
| `script/` | Script parts, speech-ready text (`tts/`), the Fish Audio requests, sentence timing |
| `shotlist/` | Shot list source and generated tables |
| `render/` | Edit list and the render pipeline (overlays, shots, final assembly, subtitles) |
| `intro/` | The 4.8-second channel intro, its animation script and sound |
| `shorts/` | Word timings and the Shorts renderers |
| `voiceover/v4/` | Narration parts (Fish Audio s3-pro, Ethan) and the re-recorded lines |
| `photos/` | The 43 NASA photos used |
| `music/` | The channel theme the music bed is built from |
| `tools/` | Speech-alignment helpers the timing scripts load |
| `versions-notes.txt` | What changed in each version |

### Not included

- **NASA source films** (`first40days.mp4`, `spacestation1.mp4`, 136–165 MB each). They are public domain, from the Internet Archive: "Skylab – The First 40 Days" (1973) and "Skylab – Space Station I" (1973).
- **Regenerable render files**: rendered shots, overlay frames, intermediate mixes and the 125 MB music bed. The bed is the theme played four times with 6-second crossfades.
- **Superseded drafts** of the episode video.

The scripts use absolute paths from the production machine (`/home/user/skylab2_video/…`). Adjust them to rebuild elsewhere.

## Channel plans (`channel-plans/`)

| File | What it is |
| --- | --- |
| `Strapped In - Channel Strategy and 90-Day Plan (Dec 2026) v4.pdf` | Current strategy report: channel audit, competitor comparison, positioning, 90-day plan and the §10 plan to compete and reach broader audiences (NexLev data, Dec 15, 2026) |
| `Strapped In — Channel Brief.pdf`, `Strapped In — Launch Checklist.pdf` | Exports of the two channel docs as of Dec 14, 2026 |
| `previous-versions/` | Strategy report v1–v3 (what changed is listed in v4's Appendix A) |
| `source/` | HTML source, chart and build scripts, and the data notes for the strategy report |

