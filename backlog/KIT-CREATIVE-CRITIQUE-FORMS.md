id: KIT-CREATIVE-CRITIQUE-FORMS
area: content
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/critique-forms
design: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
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
