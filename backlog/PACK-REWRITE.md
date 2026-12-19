id: PACK-REWRITE
area: content
priority: 3
priority_by: agent
effort: m
state: pulled
pulled_at: 2026-12-18
pulled_by: pack/rewrite
pulled_session: kit-coordinator-a2
design: b09dcf5951b211611a16b584f626d8c594cf5623
blocked_on: -
scope: content/packs/creative/skills
session: kit-coordinator-a2
ref: Z:\AgentTemp\GriffBall-coordinator\creative-pack-postmortem.md
summary: Rewrite the creative pack's art skills per the owner's postmortem: judge on quality and distinct features, not numbers

## What

The owner's direction, relayed by griffball-coordinator-a2 on 2026-12-18: rewrite the creative pack's skills by the postmortem at Z:\AgentTemp\GriffBall-coordinator\creative-pack-postmortem.md (rules 1-8 and its drop list). Critique and art guidance must judge quality and distinct features, not numbers ("judgement based on quality and distinct features rather than values").

Text only, under content/packs/creative/skills. It should land promptly (owner: pack self-edits are fast; no full suite for .md-only changes).

Sources:
- The postmortem: rules 1-8 and the drop list.
- Branch kit/art-lessons-griffball (tip 1ae7530, 4 commits). GriffBall says not to land it as is: its rules are number-shaped (a luminance ratio, a separation number, a spacing statistic, a gap order). Keep any lesson that survives as plain advice and drop the rest. Once this lands, remove that branch.
- Kit record KIT-ART-GUIDANCE-PACK (project-manager store): pack text P1 and P4-P7 and the kit's Art rules H-pm-0090 to H-pm-0110. The rewrite decides each one: kept as plain advice, or dropped by the postmortem.

## Done when

- [ ] The pack skills follow postmortem rules 1-8, and nothing on its drop list remains.
- [ ] Each lesson on kit/art-lessons-griffball and each rule in KIT-ART-GUIDANCE-PACK is named as kept (where) or dropped (which postmortem rule).
- [ ] kit/art-lessons-griffball is removed after the landing.

## Found

Found on no branch (or on a branch since landed); not folded: Owner direction relayed by GriffBall (2026-12-18); no branch carries it

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

Postmortem rules are cited as R1..R8 in the order of its "Lighter pack: keep" list (R1 judge by eye, fresh strong critic with images only; R2 never edit the reference or soften; R3 shared bones, per-skin lever is an owner decision; R4 asset policy; R5 report leads with a page and an honest still-wrong list; R6 biggest difference first; R7 prove the round helped, two flat rounds stop; R8 inspiration is not the target: keep list, 2-3 concepts, owner picks, separate quality reference). "Drop" is its drop list. Base is main (no griffball lessons); they are only mapped.

### Per file

- specialty-art-critique/SKILL.md (29 -> about 16 lines), rewritten. Description and dispatch: strong tier, never Haiku, never the builder, fresh each round (R1). Inputs: only images (full renders, close crops of hands, face, joints, where parts meet, several angles and animation frames; the reference at its camera; the keep list and the quality reference); no builder report, no numbers (R1). Prompt shape: "a player seeing this for the first time: list everything that looks broken, unnatural or cheap, worst first". A look-at list (hands and grip, joints and bends, proportions, clipping, missing parts, the read at play distance, accidental readings in the most-seen view, finish against the quality reference), not a table. Output: the worst-first list; keep list held or not; before/after/reference closer or not (R7); `Verdict: PASS` or `ITERATE`; one Lessons line. Dropped: the 0-4 axis table, rubric bands, the one-band move, ceilings, step 7 number gaps, lowest band first, three-gap cap, pass-mean (Drop). Never: edit, soften a verdict (R2).
- specialty-tech-art/creative.md (105 -> about 78), rewritten in parts. Kept: brief block (plus the keep line, R8, and "references inspire; a brief may name one as the standard"), Generation, Limits (R4), Delivering (R5: page first, then your honest list of what still looks wrong). Options first: Step 0 and takes kept as the options route; becomes 2-3 concepts in the game's style, owner picks, the pick is matched closely (R8); Step 0 `art_score.py --sheet` numbers dropped. Visual loop rewritten: render at the reference's camera beside the reference; a fresh critic before the owner sees anything (R1); biggest difference first, silhouette and proportion before surface before detail, no polish while a shape miss is open (R6); each round ends with before/after/reference, a round the critic cannot call closer stops the loop, two flat rounds in a row go to the coordinator with the blocker named (R7); never edit the reference to pass (R2); live Blender paragraph kept short. "Critique before you report" replaced by the R5 list. "Lessons into the skills" cut to about 5 lines (owner's standing self-improvement direction): write the plain lesson into the skill it governs, no record. Dropped: "render from the style sheet's camera" (no sheet exists; the reference's camera replaces it), "loop until PASS", the grid and screen-numbers target, the measurement ritual (Drop), "Art rules first".
- specialty-tech-art/SKILL.md (40 -> about 34): steps trimmed to advice in places; step 9 points at the new loop; Direction mode keeps the style sheet as an aid (palette, camera, lighting, materials) and the camera line's "each named view checked on a render of it"; the separate final look check is replaced by the R1 critic. New short "Texture and wear" section (about 9 lines, plain advice): real wear and machining detail; wear placed with a cause, never sprinkled; detail sized to what shows at play distance, judged in grey under raking light first; the channel fits the base (metal wear is relief or roughness, not colour only); layers interact; judge metal in the game's lighting; check on the lightest and darkest skin by eye; fix at the mark. Plus the two UI lines. No thresholds.
- specialty-3d-assets/SKILL.md (39 -> about 36): "Script, not mesh" becomes the default route with named constants, and organic forms (claws, boots, cloth, faces) may be sculpted or generated, the script then holding what it can (Drop: "no hand sculpting" as absolute); "Hand sculpt: report need" dropped from Never; validation (step 9) stays as a builder aid that never proves the shape; pointer to "Texture and wear". The report line adds the honest still-wrong list (R5).
- specialty-rigging/SKILL.md (42 -> about 38): the step list stays but is labelled advice, "Weights by script, never painted" becomes "by script by default; paint or edit where an organic form needs it" (Drop); "no hand sculpting" in the Character route dropped. Skins share one rig kept (R3), plus: if the concept is out of reach of the shared rig, name a per-skin proportion lever as an owner decision, asked before round 1 (R3). New "Poses" advice from the lessons (reference first; can the rig's bones and limits reach it, else name the lever; hand accessories judged edge-on and in the hold frame, thickness the lever). Motion loop step points at the new loop; `motion_check.py` is an optional aid.
- specialty-sound/SKILL.md (35 -> 37): only P7 (the Suno prompt method, one step; the check step's "judged after the cut"). The postmortem is about visual work; sound is otherwise unchanged. specialty-sound/measuring.md unchanged.

Net: 344 -> about 270 lines, 7 files.

### Mapping: griffball lessons (branch kit/art-lessons-griffball)

| Lesson | Result |
|---|---|
| Critic inputs: the command behind each number; same-crop last/this pair per closed gap | same-crop pair kept as the before/after/reference of R7 (creative.md Visual loop, critique); command-behind-number dropped, R1 (no numbers to the critic) |
| Brief names the slice; parts outside it never gaps | dropped, measurement ritual in briefs (Drop); biggest-first order of R6 stands in creative.md |
| A dark part is shown only by its own lit view | kept as a close crop that is readably lit (critique inputs) |
| Within a band fidelity before palette | kept as R6 (creative.md, critique), no bands |
| Critique emits a Lessons line | kept, one line (critique) |
| Checks: rerun the builder's metric, same mask | dropped, R1 |
| Checks: first-round screen share, uncapped axis must reach 4 | dropped, R1 and Drop (band scoring) |
| Checks: most-seen view for accidental readings; clipped pixels after a lighting change | reading kept in the look-at list (critique); clipped-pixel count dropped, R1 |
| Checks: marks and bases against Texture and wear (changed pixels, every wear setting) | dropped, R1; its plain half is in Texture and wear |
| Checks: metal scored only with a reflection environment; chips on up and down faces | kept as plain "judge metal in the game's lighting" (tech-art) |
| Checks: nearest-neighbour CV, random control | dropped, R1 (Drop: numbers) |
| Checks: normal relief per material | kept as "relief, not colour only" (tech-art) |
| Checks: silhouette frame, widths, runs, thin parts, crotch height | dropped, R1 and Drop (measurement ritual); thin parts and proportions are in the look-at list |
| Texture and wear: place wear, cause and mm | kept without mm (tech-art) |
| Texture and wear: texel size, blur sigma, raking angle, 10 px | kept as "size to what shows at play distance, grey under raking light first"; numbers dropped, R1 |
| Texture and wear: channel per base (roughness 0.55, step 0.3, albedo 0.85) | kept as the channel idea; values dropped, R1 |
| Texture and wear: layers interact; feather polish | kept, one line, no 10% |
| Texture and wear: clusters, CV 0.5 | dropped, R1 |
| Texture and wear: changed pixels per setting per skin | dropped, R1; kept as "check the lightest and darkest skin by eye" |
| Texture and wear: separation ratio, tinted skins | dropped, R1 (a ratio); tinted-skin check kept by eye |
| Texture and wear: fix at the mark | kept |
| UI: crop edge anchor; card rows share edges | kept (tech-art, two lines; "measure the render" becomes "check the render") |
| 3d-assets pointer to Texture and wear | kept |
| Report: lessons written (line, file) | kept once, in creative.md's self-improvement paragraph, not in each report |
| creative.md: references inspire; model and pose start from an image | kept; extended by R8 |
| creative.md Each round: fidelity first | kept as R6 |
| creative.md Each round: grid the reference, screen numbers, acceptance list | dropped, R1 and Drop (measurement ritual) |
| creative.md Each round: check the levers first | kept as plain advice, with R3's per-skin lever (creative.md, rigging) |
| creative.md Each round: slices by screen share | kept as R6 order; the named-slice brief dropped |
| creative.md Each round: sheet numbers with commands | dropped, R1 |
| creative.md Lessons into the skills | kept, shortened |
| rigging Poses | kept as plain advice (R3 for the lever) |

### Mapping: KIT-ART-GUIDANCE-PACK (P1, P4-P7) and the Art rules

| Item | Result |
|---|---|
| P1 read the ledger's Art rules first | dropped: the rules are retired into the skills (H-pm-0125) and most are number-shaped (R1, Drop: measurement ritual); the kept ones live in the skills |
| P4 gaps in the fidelity-before-colour order | kept as R6 (creative.md Visual loop) |
| P5 camera: each named view checked on a render of it | kept (tech-art Direction mode); the separate final look check replaced by the R1 critic |
| P6 Art rule lines, unmet rules first, no-unmet pass, Lessons line | rule lines, ordering and pass-mean dropped (R1, Drop: axis table, lowest band first); Lessons line kept |
| P7 Suno prompt method | kept (sound) |
| H-pm-0090 square-stance frame | dropped, R1 |
| H-pm-0091 filled widths beside IoU | dropped, R1 |
| H-pm-0092 clean scoring crop | dropped as a scoring rule (R1); the critic's full renders plus crops cover it |
| H-pm-0093 most-seen view accidental readings | kept (critique look-at list) |
| H-pm-0094 real wear and machining detail | kept (tech-art Texture and wear) |
| H-pm-0095 pose starts from a reference image | kept (creative.md, rigging Poses) |
| H-pm-0096 crop edge anchor | kept (tech-art UI) |
| H-pm-0097 card rows share edges | kept (tech-art UI) |
| H-pm-0098, 0099 references inspire unless named the standard | kept (creative.md), with R8 |
| H-pm-0100 grid the reference, screen numbers | dropped, R1 and Drop |
| H-pm-0101 check the levers first | kept (creative.md, rigging) |
| H-pm-0102 place wear, cause and mm | kept without mm (tech-art) |
| H-pm-0103 detail sized to pixels, grey under raking light | kept without numbers (tech-art) |
| H-pm-0104 width rows in runs | dropped, R1 |
| H-pm-0105 accessory measured in the scoring view | dropped, R1; its plain half (judge an accessory in the view players see) is in the Poses line |
| H-pm-0106 light the scoring frame to the concept's key | kept as plain "light the check render like the reference" (creative.md Visual loop) |
| H-pm-0107 normal relief per material | kept as "relief, not colour only" (tech-art) |
| H-pm-0108 metal needs a reflection environment | kept as plain advice (tech-art) |
| H-pm-0109 hand accessories edge-on, thickness the lever | kept (rigging Poses) |
| H-pm-0110 thin parts and crotch height as fractions | dropped, R1 and Drop; thin parts are in the look-at list |
| "80% framing" (record's done-when) | not in the pack at base nor on the griffball branch; not added, R1 (a number) |
| "Concept-matched light" (H-pm-0106) | kept as above |

## Files

- content/packs/creative/skills/specialty-art-critique/SKILL.md
- content/packs/creative/skills/specialty-tech-art/creative.md
- content/packs/creative/skills/specialty-tech-art/SKILL.md
- content/packs/creative/skills/specialty-3d-assets/SKILL.md
- content/packs/creative/skills/specialty-rigging/SKILL.md
- content/packs/creative/skills/specialty-sound/SKILL.md
