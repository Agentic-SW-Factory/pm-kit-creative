id: PACK-REWRITE
area: content
priority: 3
priority_by: agent
effort: m
state: pulled
pulled_at: 2026-12-18
pulled_by: pack/rewrite
pulled_session: kit-coordinator-a2
design_base: b09dcf5951b211611a16b584f626d8c594cf5623
design_by: a99089baf3390aa49
design_sha: 08823b282e7d1586e6c86a4128efbd9f93a451b3f9bcfa48ebd537c4d60cdcf6
blocked_on: -
scope: content/packs/creative/skills/specialty-art-critique/SKILL.md
scope: content/packs/creative/skills/specialty-tech-art/creative.md
scope: content/packs/creative/skills/specialty-tech-art/SKILL.md
scope: content/packs/creative/skills/specialty-3d-assets/SKILL.md
scope: content/packs/creative/skills/specialty-rigging/SKILL.md
scope: content/packs/creative/skills/specialty-sound/SKILL.md
scope: knowledge/asset-generation/README.md
scope: knowledge/asset-generation/LIBRARY.md
preempt: kit/art-lessons-griffball (1ae7530) is never landing: GriffBall's coordinator ruled it source-only (number-shaped lessons). PACK-REWRITE supersedes it; its lessons are mapped in the approved design. The branch is removed after this rewrite lands.
preempt_by: pack/rewrite
preempt_at: 2026-12-18
displaced: -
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

Revision 2 (coordinator review). Match target: the picked concept, or an image the owner names as the standard; the quality reference judges finish only; the inspiration image is neither. Sizes are honest targets for the six edited files; measuring.md (54) is unchanged.

- specialty-art-critique/SKILL.md (29 -> about 16), rewritten. Dispatch line keeps "analyst" and "profile", names the "strong tier", never the builder, fresh each round (R1; no model name). Inputs: images only (full renders plus close crops of hands, face, joints, joins; several angles and frames; the reference at its camera), with the keep list and quality reference; no builder report, no numbers. A missing input never stops the critic: it judges what it has and says what it could not see. Prompt shape: "a player seeing this for the first time: list everything that looks broken, unnatural or cheap, worst first". Look-at list: hands and grip, joints and bends, proportions, clipping, missing parts, the read at play distance, accidental readings in the most-seen view, finish against the quality reference. Output: the worst-first list, keep list held or not, visibly closer or not (before/after/reference, R7), `Verdict: PASS` or `ITERATE`, one Lessons line. Dropped: 0-4 table, bands, the one-band move, ceilings, number gaps, lowest band first, three-gap cap, pass mean (Drop). Never edit, never soften (R2).
- specialty-tech-art/creative.md (105 -> about 72), rewritten in parts.
  - Brief block: keep line added, quality-reference line added (a game the owner likes, or the best asset in the repo), "references inspire; a brief may name one as the standard"; two images, said once here (R8): the loop matches the picked concept, or an image the owner names as the standard (H-pm-0099), rendering beside it, framing it at its camera and lighting it like it (H-pm-0106); the quality reference judges finish only and is never matched.
  - Options: Step 0 and its 5-10 designs replaced by 2-3 concepts (a Step 0 sheet is now just that set, laid out on one page) in the game's style, the OWNER picks (or a mix) and the pick is matched closely; no consultant narrowing, no art_score numbers (R8, Drop). Takes and polish-only-the-pick are folded into this.
  - Generation and Limits kept (R4). The Limits bullet "hand-sculpted mesh ... stop and report" is cut to what still has no route (a recorded performance, a hand-painted texture); sculpting is allowed.
  - Delivering kept; the report leads with the page, then the agent's honest list of what still looks wrong (R5).
  - Visual loop: precondition is "a picked concept exists" (not a style sheet). Render at the reference's camera beside the reference, the check frame lit like the reference (H-pm-0106 plain); a fresh critic before the owner sees anything (R1); biggest difference first (R6); a before/after/reference each round, a round not visibly closer stops the loop, two flat rounds in a row go to the coordinator with the blocker named (R7); never edit the reference (R2). One line after the critic passes: the director's final look check (Art rule art.fable-directs, H-pm-0089), kept; it reads the same images and ends `Look: ACCEPT` or lists what is wrong. Live Blender kept short.
  - Route order, one consistent statement (postmortem): the repo's own scripted route is the default for hard-surface; generated meshes and images are an optional aid, not a first step; organic forms may be sculpted. The "Generated first" paragraph is cut here and in tech-art and 3d-assets.
  - Optional aids, one home (new short list): art_score.py, motion_check, width rows, turnarounds, Step 0 sheets, the generated route (with its bake and LOD steps), the Blender bridge; none required, never the critic's score.
  - Critique-before-you-report cut (replaced by R5). Lessons into the skills: about 5 lines. Dropped: "render from the style sheet's camera", "loop until PASS", grid and screen-numbers target, sheet numbers, "Art rules first".
- specialty-tech-art/SKILL.md (40 -> about 33): step 4 ("Step 0 as images or shader/palette variants") points at the 2-3 concepts step; step 3 "No hand modelling" replaced by the generator limits only; step 11's critique pointer removed (loop is step 9); Direction mode keeps the style sheet as an aid, its palette hex a deliverable and not a judgement, camera line with each named view checked on a render, and Step 0 / consultant-narrows replaced by 2-3 concepts the owner picks; the final look check is the one line in creative.md. Report leads with the still-wrong list; "critique's three weaknesses" removed. New "Texture and wear" (about 9 lines, no thresholds) and two UI lines.
- specialty-3d-assets/SKILL.md (39 -> about 35): step 3 is 2-3 concepts, the owner picks; step 4 script by default with named constants, organic forms may be sculpted (the script holds what it can); step 5 generated mesh is an optional aid; step 10's critique pointer removed; "Generated first" section and "Hand sculpt: report need" cut; one first route, the same as creative.md; validation stays an aid that never proves shape. Report leads with the still-wrong list; the critique line removed.
- specialty-rigging/SKILL.md (42 -> about 37): the "Steps: rules; Advice: expectations" line becomes "The steps are advice; the shared rig is the rule"; step 5 weights by script by default, paint or edit where an organic form needs it; step 8 and Never: skins share one skeleton and rest pose (R3), except a per-skin proportion lever the owner approved, asked before round 1 when the concept is out of reach; step 10 critique pointer removed; Character route "no hand sculpting" and "Generated" ordering follow creative.md (generated is optional); a new Poses advice line. Report leads with the still-wrong list; "worst gap per pose, validator table" becomes an optional aid; motion_check optional.
- knowledge/asset-generation/README.md line 99 and LIBRARY.md lines 34 and 52-54 (stale readers): README line 93 ("bands them 0-4 per art-critique axis") becomes "bands each number; an optional builder aid" and README's line 99 "the critic's rules for the bands" becomes "the critic judges by eye, not by these bands" (art_score.py stays an optional builder aid); LIBRARY's `scores` entry becomes the critic's verdict (`PASS` or `ITERATE`) and, optionally, the builder's art_score `axes` block; the Lessons paragraph on how often critics moved the measured band is dropped (about -4 lines). Needs add-scope from the coordinator.
- specialty-sound/SKILL.md (35 -> about 36): P7 (Suno prompt method, "judged after the cut"); step 3 Step 0 of 5-10 directions becomes 2-3 concepts, the owner picks; step 5 ("Takes") points at that concepts step; step 8's "Critique from numbers, spectrograms (creative.md)" removed; Report leads with what the measurements and spectrograms still show wrong (it cannot hear), "critique's three weaknesses" removed. measuring.md unchanged.

Net: 344 -> about 285 lines (six files about 231, measuring.md 54), 7 files.

### Kit follow-up (not this branch; for the coordinator's kit record)

- content/roles/analyst.md lines 30-31 ("An art critique": "the style sheet and concept; the builder's side-by-side sheet and art_score numbers (a character: turnaround, filmstrips and motion numbers too); the round and last round's gaps"; and the hard rule that a missing input says so and stops): change to "An art critique: the images only (renders and close crops from several angles and frames, the reference at its camera), the keep list and the quality reference; no builder report, no numbers." and make the stop rule skip the art critique: a missing image is named in the critique, never a stop.
- content/skills/coordinator-dispatch/creative.md: line 10 "none hand-sculpts" (sculpting is allowed for organic forms); lines 23-26 Step 0 sheet of 5-10 designs narrowed by the consultant (becomes 2-3 concepts, the owner picks); lines 34-36 "the critic scores each round ... builder with the critic's top 3 gaps until PASS" (becomes: the critic lists what looks wrong, worst first; biggest difference first; two flat rounds stop); lines 38-39 director's final look check kept; line 40 "Round cap: 4 rounds ... best round, with its scores and open gaps" (scores dropped, flat-round stop added); line 47 category improvement by the same flow. Dispatch also gives the brief block's keep line and quality reference, and names a fresh strong-tier critic that gets images only.
- content/skills/coordinator-dispatch/roster.md line 36 ("options-first Step 0 sheets and takes", "a Step 0 under specialty-3d-assets"): both become "the 2-3 concepts dispatch" (the owner picks); the 3d-assets exception then reads the same.
- content/skills/coordinator-dispatch/creative.md lines 9-10 ("via the local generators ... for the consultant to pick"): the generated route is optional and the owner picks; line 31 "consultant-picked concept" becomes "owner-picked concept".
- Ledger Art rules to retire: see "Ledger Art rules dropped" below.

### Ledger Art rules dropped (H-pm-0090..0123)

- Dropped entirely: H-pm-0090, 0091, 0092, 0100, 0104, 0110, 0112, 0115, 0116, 0117, 0119, 0121, 0123.
- Restated as plain advice with the numbers or measuring removed (retire the old text): H-pm-0097 ("check the render"), 0102 (no mm), 0103, 0105 (its plain half, judge an accessory in the view players see, is in Poses), 0106 (light like the reference, no scoring frame), 0107, 0108 (plain "judge metal in game lighting"), 0111, 0113, 0114 (the same-crop pair is the R7 before/after/reference), 0118, 0122.
- Kept as plain advice, unchanged in sense: H-pm-0086 (approved image first; the owner-picked concept), 0087 (fidelity before colour, R6), 0093, 0094, 0095, 0096, 0098, 0099, 0101, 0109, 0120.
- H-pm-0124, 0125, 0126 (lessons file into the skills) stand; H-pm-0088 and 0089 stand (0089: the director's final look check).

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
| P5 camera: each named view checked on a render of it; the director's final look check | both kept (tech-art Direction mode; creative.md Visual loop, one line after the critic passes) |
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
| H-pm-0105 accessory measured in the scoring view | restated: measuring dropped (R1); its plain half (judge an accessory in the view players see) is in the Poses line |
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
- knowledge/asset-generation/README.md
- knowledge/asset-generation/LIBRARY.md
