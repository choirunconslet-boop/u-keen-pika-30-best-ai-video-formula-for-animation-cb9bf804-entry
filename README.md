# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/choirunconslet-boop/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804-entry/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/choirunconslet-boop/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804-entry/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video that another creator
could rerun tomorrow and get the same character, the same sound and the same
look in every scene — an entry for the make.fun bounty [Best AI Video Formula
for Animation — Lock Character, Sound & Quality](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

## The formula

`main.py` writes the formula to `/output/entry.txt` (986 characters, inside
the 1–1000 gate). It names:

- **Prompt template** — one fixed template with `[STYLE]`, `[CHARACTER]`,
  `[ACTION]`, `[SETTING]`, `[LIGHT]`, `[CAMERA]`, 9:16, 24fps, seed 42 and
  ref image `IMG_01`; only ACTION and SETTING change per scene.
- **Workflow, step by step** — character sheet, frozen reference image, scene
  by scene prompting, one reused voice clip per character, a stated audio mix
  (rain −18 dB, piano −24 dB, dialogue −12 dB), and a frame-1 vs reference
  drift check that regenerates instead of patching the sheet.
- **Tool chain and exact settings** — Pika/Kling video, ElevenLabs voice,
  CapCut edit; 1080×1920, 24fps, Pixar-style 3D, warm light, motion 0.6,
  seed 42.
- **The three locks** — character (same sheet + seed 42 + `IMG_01` in every
  scene), sound (one voice per character, same rain/piano bed), quality (one
  style, one resolution, one light).
- **Applied scene by scene** to the example story, Milo the Orange Cat and
  the Rain Lantern (S1 rain walk with unlit lantern, S2 lantern glows gold
  and rain turns to sparkles, S3 sharing the light under one umbrella), and
  how consistency carries over: each scene starts from the previous scene's
  last frame plus `IMG_01`, never re-describing Milo or changing seed, voice,
  style or light.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local test
```
