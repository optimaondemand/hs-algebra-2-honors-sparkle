# hs-algebra-2-honors-sparkle

Sparkle ("student journey" / immersifaction) pages for **Algebra 2 Honors (1200340), Semester 2, Modules 8–14**, served on GitHub Pages and embedded by `<iframe>` in Canvas.

- Live site: https://optimaondemand.github.io/hs-algebra-2-honors-sparkle/
- `index.html`: the student journey, all 102 steps in the order students meet them, grouped by module and week.
- `journey.json`: the same order for the Course Kit build (type, title, honors flag, path, and live URL for each step).

The build follows the approved Algebra 2 pilot (optima-pilot-samples, `hs-algebra-2-honors-w1`) and the Probability and Statistics sparkle build (`hsps-widgets/s2-sparkle`). The older semester 2 pages stay in `optimaondemand/hs-algebra-2-honors`.

## What's here

| Module | Sparkle lessons | Project | Wiris pages (copied unchanged) |
|---|---|---|---|
| 8 Rational Exponents and Radicals | 8.01a, 8.01b, 8.02, 8.03 (pilot), 8.04 (new) + Week 1 Check | The Twelfth Root of Two (pilot) | IP ×5, mid-module check, summative review and assessment |
| 9 Logarithmic Expressions and Equations | 9.01–9.05 | Loud and Clear (decibels) | IP ×5, check, review, assessment |
| 10 Exponential and Logarithmic Functions | 10.01–10.06 | The Perfect Cup (cooling) | IP ×6, check, review, assessment |
| 11 Properties of Functions | 11.01, 11.02 (Honors), 11.03–11.06 | Function Field Guide | IP ×4, check, review, assessment + Honors assessment |
| 12 Operations, Composition, and Inverses | 12.01–12.04 | Secret Codes | IP ×4, check, review, assessment |
| 13 Absolute Value and Piecewise Functions | 13.01–13.05, 13.06 (Honors) | Quality Control | IP ×5, check, review, assessment |
| 14 Systems of Equations and Inequalities | 14.01–14.05 | Festival Planner | IP ×5, two checks, review, assessment |

Every sparkle lesson has three narrated mini-lessons with Dr. Usborne, worked examples, Try It checks with instant feedback, a glossary, a problem set with a PDF download, page-specific "Ask Dr. Usborne" notes, and one Canvas 3D placeholder. Graphs and number lines are drawn from the actual functions as inline SVG.

Lesson pages keep the old file names (for example `lesson-9-02-properties-of-logarithms.html`), so a Canvas iframe can switch from the old repo to this one by changing only the repo name in the URL.

**Honors-only lessons 11.01, 11.02, and 13.06** were empty shells in the old repo. Their sparkle content (arithmetic sequences, geometric sequences, piecewise functions) is new and should get a content review.

## Narration (Dr. Oswaldo Usborne)

ElevenLabs voice ID `QvfyEdbHtQOXIIXcAs3K`. Each narration script lives inside its page (`<div class="vo" data-clip="...">`). Until a clip has audio, its player steps through the visuals at reading pace, so every page works now. Lesson 8.01a already has audio from the pilot. The other 115 clips total about 58,000 characters.

```
# Windows PowerShell, from the repo folder
$env:ELEVENLABS_API_KEY = "key from the ElevenLabs account that owns the Usborne voice"
python tools/make_narration.py --dry-run     # see what will be made
python tools/make_narration.py               # make every missing clip
```

The script saves `audio/<page>-<clip>.mp3` next to each page and writes the audio path and word timings into the page, so the visuals follow his words. To redo one clip after editing its script: `python tools/make_narration.py --only l1002_horiz --force`.

## Canvas 3D placeholders

Each lesson and project has one dashed **Canvas 3D · placeholder** card describing the planned 3D element. Find them all by searching for `data-canvas3d`; each has a slot ID like `alg2-m10-l1004-mirror`. Replace the card with the Canvas 3D viewer embed when the element is built.

## Notes for content review

- Old 8.04 Example 4 gave 24x√(xy); the correct answer, 24x√(2xy), is used here.
- Old 9.01 Example 4 wrote "log 2 = 100"; the sparkle lesson uses the correct log 100 = 2.
- Decimal answers in the problem sets are computed in code from the exact expressions, and every typed answer and wrong-answer hint was tested in a browser.
