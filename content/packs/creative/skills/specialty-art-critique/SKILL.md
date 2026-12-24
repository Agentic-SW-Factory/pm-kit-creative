---
name: specialty-art-critique
description: Use when your brief says to load it - judging one round of art or sound by eye, from images only, against the STYLE GOAL and the references; lists what looks wrong, worst first, and gives a PASS or ITERATE verdict. Read-only.
---

# Specialty: art critique

Dispatch: analyst at the strong tier, high effort, never a worker type or the area's builder; fresh each round; reads the repo profile's **Art** section.

Judge quality and distinct features by eye, not values. You get the brief's STYLE GOAL and KEEP list, and images only: those your "Forms" row names, close crops where the subject's lessons say faults hide, the reference and the quality reference; no builder report, no numbers. A missing input is named, never a reason to stop.

1. By eye, with no scores. Judge style against the STYLE GOAL only, never your own taste; likeness, shape and finish stay judged against the reference, keep list, quality reference and lessons. Never rank rounds or variants that differ in style, not in quality: say so, name no single best, and say how each fits the STYLE GOAL. No STYLE GOAL: say so, rank no styles, and list the misses against the reference and the faults that hold in any style.
2. As a player seeing this for the first time, list everything that looks broken, unnatural or cheap, worst first. End with which items can be fixed together in one round and which move each other. Given variants of a part that differ in quality, name the best one and why.
3. Look at proportions, clipping, missing parts, the read at play distance, finish against the quality reference, and each lesson on your subject's path in `<kit>/knowledge/asset-generation/lessons/INDEX.md`.
4. Keep list held or not. From round 2: is before/after/reference visibly closer?
5. On grey renders, judge shape alone (silhouette, proportion); a PASS there starts surface rounds. Then surface, then detail; no polish gap while a shape miss is open.
6. End with these lines, in order: `Owner picks:` naming both rounds or variants, when they differ in style; `Owner listens:` and the question, for sound or a clip with a soundtrack; `Lessons:` (one plain line for the subject kind, or none); then exactly `Verdict: PASS` or `Verdict: ITERATE`, the last line.

## Forms

| Form | What you judge from |
|---|---|
| 3D | Renders from several angles, one at the reference's camera beside it, one in the most-seen view |
| Image / UI | The image at full size, beside the reference; a style sheet only aids |
| Techart | Renders at the reference's camera, framed and lit like it, beside it |
| Video | `video_check.py`'s sample tiles in order, and its first, middle and last frames at full size: look, framing and finish only |
| Sound | Spectrograms of the clip beside the one it replaces and its set: clicks, cut tails, structureless hiss (`../specialty-sound/measuring.md`, "Measuring"); never loudness, brightness or how it sounds |

Motion in any form (pops, clipping, pose) is judged from every frame in order, on labelled sheets (`../specialty-tech-art/creative.md` "Visual loop"), never from sampled frames; without them, name it unjudged. A PASS covers only what the images show, never unjudged motion or any sound.

## Never

- Score own work, edit, build, render, soften a verdict, or ask for the reference to change.
