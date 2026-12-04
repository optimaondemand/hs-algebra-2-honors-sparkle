# hs-algebra-2-honors-sparkle

Sparkle ("student journey" / immersifaction) pages for **Algebra 2 Honors (1200340), Semester 2**, served on GitHub Pages and embedded by `<iframe>` in Canvas.

- Live site, once Pages is on: https://optimaondemand.github.io/hs-algebra-2-honors-sparkle/
- Start page: `index.html` shows the student journey, every page in the order students meet it.
- `journey.json` holds the same order for the Course Kit build: type, title, path, and live URL for each step.

This build follows the Algebra 2 pilot pages (optima-pilot-samples, `hs-algebra-2-honors-w1`) and the Probability and Statistics sparkle build (`hsps-widgets/s2-sparkle`). The older semester 2 pages stay in `optimaondemand/hs-algebra-2-honors`.

## What's here (Module 8)

| Type | Pages | Source |
|---|---|---|
| Sparkle lessons | 8.01a, 8.01b, 8.02, 8.03 | Pilot Week 1 lessons, renamed to the course lesson file names |
| Sparkle lesson (new) | 8.04 Multiplying and Dividing Radical Expressions | Built for this repo from the old 8.04 content |
| Sparkle check | Week 1 Check | Pilot |
| Major project | Module 8 Project: The Twelfth Root of Two | Pilot |
| Wiris pages (Canvas quizzes) | Independent Practice for each lesson, Mid-Module Check, Summative Review, Summative Assessment | Copied unchanged from `hs-algebra-2-honors` |
| Teacher resource | Module 8 Lesson Maps | Copied unchanged |

Lesson pages keep the old file names (for example `lesson-8-02-radical-expressions.html`), so a Canvas iframe can switch from the old repo to this one by changing only the repo name in the URL.

## Narration (Dr. Oswaldo Usborne)

Each lesson has three narrated mini-lessons (`<div class="vo" data-clip="...">`). The script is inside the page. Until a clip has audio, its player steps through the visual at reading pace, so every page works now.

ElevenLabs voice ID: `QvfyEdbHtQOXIIXcAs3K`. Lesson 8.01a already has audio from the pilot. To make the other 13 clips (about 9,400 characters):

```
# Windows PowerShell, from the repo folder
$env:ELEVENLABS_API_KEY = "key from the ElevenLabs account that owns the Usborne voice"
python tools/make_narration.py --dry-run     # see what will be made
python tools/make_narration.py               # make every missing clip
```

The script saves `audio/<page>-<clip>.mp3` next to each page and writes the audio path and word timings into the page, so the visual steps follow his words. To redo a clip after editing its script: `python tools/make_narration.py --only l804_div --force`.

## Canvas 3D placeholders

Each lesson and the project has one dashed **Canvas 3D · placeholder** card describing the planned 3D element. Find them all by searching for `data-canvas3d`. Each slot has an ID like `alg2-m8-l804-area-model`. Replace the card with the Canvas 3D viewer embed when the element is built.

## Adding the next modules (9 to 14)

For each lesson, build a sparkle page in the same template (hero, three narrated tabs with Try It items, glossary, problem set), named with the old lesson file name. Copy that module's Wiris pages unchanged from `hs-algebra-2-honors/s2/module-N/`. Add the steps to `index.html` and `journey.json`. Then run `tools/make_narration.py`.
