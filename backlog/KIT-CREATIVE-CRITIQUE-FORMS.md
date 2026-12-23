id: KIT-CREATIVE-CRITIQUE-FORMS
area: content
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/critique-forms
design_base: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
design_by: ae3e2a97811df5b3c
design_sha: 3dcbd26bdee75fb8165bfd6c61be8ddbce5b6d2ecfd8316efc2daf42eea4a102
blocked_on: -
scope: content/packs/creative/skills/specialty-art-critique/SKILL.md
scope: content/packs/creative/skills/specialty-tech-art/creative.md
summary: Art critic: one table of what to judge from per art form, and judge against the brief's STYLE GOAL

## Owner request

Q-2643: the creative library starts with "Concept/critique"; Q-2696: next, the critique of various art forms. The owner also disagreed twice with the critic ranking styles it cannot weigh (Q-2683, Q-2695).

## Wanted

1. One "Forms" table in `content/packs/creative/skills/specialty-art-critique/SKILL.md`. No new skill or machinery.

| Form | What the critic judges from | Verdict |
|---|---|---|
| 3D | Turntable contact sheet, crops, the reference at the same camera | PASS/ITERATE |
| Image / UI | The image and its crops against the reference or style sheet | PASS/ITERATE |
| Techart | Renders at fixed camera and light, a lit/unlit pair, the palette sheet | PASS/ITERATE |
| Video | Labelled frame strips in order, plus first, middle and last frames at full size; judges motion read, pops and clipping | PASS/ITERATE |
| Sound | Spectrograms and waveforms from `specialty-sound/measuring.md`, not raw numbers | ITERATE, or "PASS on look, owner listens" |

For sound, the critic never passes a clip alone: the builder's report still ends in a question for the owner. The video row's strips come from `optional/comfy/video_check.py` (KIT-VIDEO-CHECK); until it lands, frames are cut by hand.

2. The STYLE GOAL on the pack side (the kit side landed, 1d29947). Use STYLE GOAL everywhere, never TARGET.
- `content/packs/creative/skills/specialty-tech-art/creative.md`, "The brief block": after FEEL, "STYLE GOAL: the style or use the work is judged against, in the owner's words." A missing STYLE GOAL is asked, never proposed or defaulted; the FEEL line stays FEEL-only.
- The critique skill's inputs name the brief's STYLE GOAL.
- One new step: judge against the STYLE GOAL only, by eye, with no scores. Rounds that differ in style, not in quality, are not ranked: say so, name no single best, and say how each fits the STYLE GOAL. No STYLE GOAL: rank no styles, say so, and list only faults that hold in any style.
- Last step: for rounds that differ in style, an `Owner picks:` line naming both rounds, before `Lessons:`. The last line stays exactly `Verdict: PASS` or `Verdict: ITERATE`.

About 15-25 lines in all. The table is a draft from before the pack rewrite (b272caf829): the design checks each row against today's skills and lessons, and today's text wins.

## Done when

- The Forms table is in the critique skill.
- The STYLE GOAL is in the brief block, the critic's inputs and its judging step.

The old item "one logged critique round with its lesson file" is dropped: lessons need no record (owner rule art.lessons-self-file).

## Found

Moved from the kit record of the same name after KIT-CREATIVE-EXPORT landed (5dfe3da82c); its style-goal half came from KIT-CRITIC-STYLE-GOAL. Checked against the pack at a6fd1eb on 2026-12-23: both halves are still missing.

## Design

### Home

The two skill files below; no new skill, file, tool or test. The pack's skills follow the kit's docs/content.md "Specialty skills", unchanged.

### specialty-art-critique/SKILL.md (about +13 net)

A. `description`, replaced:

```
description: Use when your brief says to load it - judging one round of art or sound by eye, from images only, against the STYLE GOAL and the references; lists what looks wrong, worst first, and gives a PASS or ITERATE verdict. Read-only.
```

B. The paragraph after `Dispatch:`, replaced:

```
Judge quality and distinct features by eye, not values. You get the brief's STYLE GOAL and KEEP list, and images only: those your "Forms" row names, close crops where the subject's lessons say faults hide, the reference and the quality reference; no builder report, no numbers. A missing input is named, never a reason to stop.
```

C. New step 1; the old steps become 2-6:

```
1. By eye, with no scores. Judge style against the STYLE GOAL only, never your own taste; likeness, shape and finish stay judged against the reference, keep list, quality reference and lessons. Never rank rounds or variants that differ in style, not in quality: say so, name no single best, and say how each fits the STYLE GOAL. No STYLE GOAL: say so, rank no styles, and list the misses against the reference and the faults that hold in any style.
```

D. Old step 1, last sentence, replaced:

```
Given variants of a part that differ in quality, name the best one and why.
```

E. Old step 5, replaced:

```
6. End with these lines, in order: `Owner picks:` naming both rounds or variants, when they differ in style; `Owner listens:` and the question, for sound or a clip with a soundtrack; `Lessons:` (one plain line for the subject kind, or none); then exactly `Verdict: PASS` or `Verdict: ITERATE`, the last line.
```

F. New section between the steps and `## Never`:

```
## Forms

| Form | What you judge from |
|---|---|
| 3D | Renders from several angles, one at the reference's camera beside it, one in the most-seen view |
| Image / UI | The image at full size, beside the reference; a style sheet only aids |
| Techart | Renders at the reference's camera, framed and lit like it, beside it |
| Video | `video_check.py`'s sample tiles in order, and its first, middle and last frames at full size: look, framing and finish only |
| Sound | Spectrograms of the clip beside the one it replaces and its set: clicks, cut tails, structureless hiss (`../specialty-sound/measuring.md`, "Measuring"); never loudness, brightness or how it sounds |

Motion in any form (pops, clipping, pose) is judged from every frame in order, on labelled sheets (`../specialty-tech-art/creative.md` "Visual loop"), never from sampled frames; without them, name it unjudged. A PASS covers only what the images show, never unjudged motion or any sound.
```

### specialty-tech-art/creative.md (about +4 net)

G. "The brief block", the quoted block, replaced (STYLE GOAL added after FEEL; the rest re-wrapped, same words):

```
> FEEL: one sentence. STYLE GOAL: the style or use the work is judged against, in the owner's words.
> REFERENCES: one to three (a game and what specifically, or an image or clip path, including any
> inspiration the owner sent). KEEP: what must carry over from an owner image; the rest is free.
> QUALITY REFERENCE: what the finish is judged against (a game the owner likes, or the best asset in
> the repo). AVOID: one line. SCOPE OF CHOICE: the agent may propose X, may not change Y.
```

H. The paragraph under it, replaced:

```
A missing FEEL does not stop the work: propose one, mark it a default, say so in your report. A
missing STYLE GOAL does not stop work that has a reference or is at the concepts step: ask for it in
your report, never propose or default one (the owner's pick of a concept sets it).
```

I. "Visual loop" step 3: "gets only the images, with close crops" becomes "gets only the images, the STYLE GOAL and the KEEP list, with close crops".

J. "Visual loop" step 4: "the critic picks." becomes:

```
the critic picks on quality; variants that differ in style go to the owner by its "Owner picks:" line.
```

### Where today's text changed the draft

- No Verdict column: it repeated one value, and "PASS on look, owner listens" would break the exact last line. Limits are in the rows and the closing paragraph; sound gets an `Owner listens:` line.
- Video: sampled tiles cannot show motion, and today's rule is every frame.
- Sound: no waveforms (nothing in the pack makes or reads one).
- Techart: the lit/unlit pair and palette sheet are dropped (no skill or lesson asks for them; grey renders are already old step 4).
- 3D: no turntable named (creative.md "Optional aids": never required). Image / UI: a style sheet only aids; the reference stays the picked concept or the owner's image.
- Lesson files are pointed at, none copied.

### Tests

No new test: instruction text. No size limit on skill files. `python tools/run_tests.py` covers them with the kit's tests.skills.test_skills (front matter, Dispatch line, no repo-relative kit path, host neutral, scrub), tests.content.test_skill_commands and tests.content.test_packs (pack links). `video_check.py` is written bare, so no path test depends on it.

Sequence: land after pack/video-check, or the video row names a tool not yet there.

## Files

- content/packs/creative/skills/specialty-art-critique/SKILL.md
- content/packs/creative/skills/specialty-tech-art/creative.md
