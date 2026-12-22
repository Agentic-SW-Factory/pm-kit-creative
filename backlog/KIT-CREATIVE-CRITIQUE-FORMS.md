id: KIT-CREATIVE-CRITIQUE-FORMS
area: content
priority: -
priority_by: -
effort: -
state: open
blocked_on: -
scope: content/packs/creative/skills/specialty-art-critique/SKILL.md
summary: Extend the art critic to 3D, image, techart, video and sound with one Forms table, plus one logged round

Extend the art critic from concept art to the other forms, as one "Forms" table in `content/packs/creative/skills/specialty-art-critique/SKILL.md`. No new skill or machinery. Steps 1-5, the `Lessons:` line and branch-review 3a stay as they are.

| Form | What the critic judges from | Verdict |
|---|---|---|
| 3D | Turntable contact sheet, crops from the lessons' `Crop:` lines, the reference at the same camera | PASS/ITERATE |
| Image / UI | The image and its crops against the reference or style sheet | PASS/ITERATE |
| Techart | Renders at fixed camera and light, a lit/unlit pair, the palette sheet | PASS/ITERATE |
| Video | Labelled frame strips in order, plus first, middle and last frames at full size; judges motion read, pops and clipping | PASS/ITERATE |
| Sound | Spectrograms and waveforms from `specialty-sound/measuring.md`, not raw numbers | ITERATE, or "PASS on look, owner listens" |

- For sound, the critic never passes a clip alone. The builder's report still ends in a question for the owner.
- `lessons/sound/` and `lessons/video/` are made by the first round that teaches one, not in advance.
- Net size: about 15-25 lines in the one skill file.
- Overlaps: KIT-CRITIC-STYLE-GOAL (kit store) edits the same skill and creative.md, so sequence after it or fold its style-goal input in. ART-LESSON-CRITIQUE-EVIDENCE (this store) is on the same skill and can fold in.

## Done when
- The Forms table is in specialty-art-critique/SKILL.md.
- One logged critique round on a non-concept form (3D or sound first), with its lesson file, which the owner has seen.

## Found
Moved from kit record KIT-CREATIVE-CRITIQUE-FORMS after KIT-CREATIVE-EXPORT landed (5dfe3da82c). Its design (kit/creative-critique-forms) found the work is pack-side. The kit side needs at most 0-4 lines in coordinator-dispatch/creative.md, and only if a sound gate can't name a reference image after this lands.

Found on no branch (or on a branch since landed); not folded: pack content; moved from the kit store (design on kit branch kit/creative-critique-forms) after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
