id: KIT-CREATIVE-SKIN-GAPS
area: content
priority: -
priority_by: -
effort: -
state: open
blocked_on: -
scope: content/packs/creative/skills/specialty-3d-assets/SKILL.md
scope: content/packs/creative/skills/specialty-rigging/SKILL.md
scope: content/packs/creative/skills/specialty-tech-art/SKILL.md
summary: Creative pack gaps from the GriffBall Diver skin build: texture recipe, texel/LFS budget, rig proportions, glb embeds

## Owner request

GriffBall Q-2702 (filed into GriffBall:char-body-diver `## Owner answer`): note the gaps found while improving the Diver skin, so the creative pack can be improved. griffball-coordinator-a3 relayed the builder's list on 2026-12-15. More may follow after the build rounds: add them to this record.

## Gaps (Diver skin build, GriffBall)

1. No texture-map recipe for skinned characters. Missing: a UV atlas on a procedural frame; maps that multiply albedo, so colourways can reuse them; Godot .tres texture wiring; the normal-map import flag. (specialty-3d-assets, specialty-tech-art)
2. No guidance on texel density, a PNG budget, or the git cost of binaries without LFS. (specialty-3d-assets)
3. No guidance on fat or stylised proportions on a shared rig: the arm-clearance limit, and per-body size budgets. (specialty-rigging)
4. The concept generator draws chibi proportions that a shared human rig cannot match. Concept prompts should state the rig's proportions. (concept/critique flow)
5. The library has lessons only for critique; it has none for 3d, rigging or techart. (KIT-CREATIVE-LIBRARY's lessons logs)
6. Blender's glb export silently embeds images when material nodes carry textures, and nothing warns about it. (specialty-3d-assets; a check in the export step)

## Gaps (Diver skin round r1, builder and critic; relayed 2026-12-15)

7. No texel-density or island-count budget for a multi-part textured body (r1: 547 islands, 13.6% atlas coverage); no guidance to overlap or mirror repeated small parts. Extends item 2. (specialty-3d-assets)
8. No Nyquist rule for procedural detail: a feature period under 4 texels aliases to moire (a 1.5 cm weave at 158 texels/m). (specialty-tech-art)
9. No review light or sky recipe for judging metals: under the flat preview light, brass read dark and blotchy. (specialty-tech-art, specialty-art-critique)
10. No rule that ragdoll colliders cover packs, tanks and toes: every GriffBall skin's corpse sinks 0.14-0.25 m into the floor. (specialty-rigging)
11. No stylised verdigris or patina reference: patina came out as dirt-like mottle. (specialty-tech-art)
12. Pack margin: Blender pack_islands at 24/1024 collapsed 547 islands to points; nothing checks that a pack did not collapse. (specialty-3d-assets; a check after packing)
13. The critic had no art_score or motion_check numbers, so every axis was capped at 3 by eye. The builder's round report should run art_score as standard. (specialty-3d-assets / rigging round report, specialty-art-critique)

## Gaps (Diver skin round r2; relayed 2026-12-15)

14. No rule for metal value: full metal reads black face-on under a dark preview sky. Judge metal in the game's lit frame; hero brass needs a diffuse share (metallic about 0.5-0.7). Extends item 9. (specialty-tech-art, specialty-art-critique)
15. No texture-compression rule: a polished metal's ORM needs BC7 (BC1 gave 4x4 blocks on the dome). The import files are tool-generated, so pin the setting with a test. (specialty-tech-art)
16. No rule that a shared rig's idle arm caps how wide a fat body can be (the arm hangs into the barrel), and no guidance on trading width against depth. Extends item 3. (specialty-rigging)
17. Blender's unwrap can collapse a chart's UVs to one point: the pack check (item 12) should also fail any face under 0.05 of the median texel density. (specialty-3d-assets)

## Gaps (Diver skin round r3; relayed 2026-12-15)

18. No recipe for where weathering goes on stylised metal: verdigris at joins and cavities, rubbed convex edges, olive undersides. Extends item 11. (specialty-tech-art)
19. No note that a dark metal's rendered hue drifts from its base colour (base hue 82 rendered at 97): judge hue in the engine frame. Extends items 9 and 14. (specialty-tech-art, specialty-art-critique)
20. No edge-wear rule for box-section straps: vertex-based wear lights the whole strap, so edge wear must be per texel. (specialty-tech-art)
21. Tool friction, observed for three rounds: optional/comfy/art_score.py refuses an --out outside a git checkout ("output goes into the worktree the asset is for"). Neither builders nor read-only critics got scores, so every critique was by eye, capped at 3 (see item 13). The pack should say where a round's art_score output goes (e.g. an untracked worktree path, never committed) and how a read-only critic gets scores (e.g. the builder supplies the _score.json). (art_score.py, specialty-art-critique, round report)

## Owner feedback (2026-12-15, now shared rules H-pm-0086, H-pm-0087)

22. Art work starts only from an image the owner handed over or approved (rule art.approved-image-first). The concept/critique flow and the 3d, rigging and tech-art skills need this as their first step.
23. Agents strayed from the concept: dimensions, textures and features were not close, and rounds leaned on colour (the easiest to change) instead of proportions, quality textures, fine detail and the features that make it unique (rule art.fidelity-before-colour). The critique rubric and round reports should score fidelity to the approved image (proportions, silhouette, signature features, texture detail) ahead of colour. Fold the "skills" side into the pack's critique and specialty skills.

## Done when

Each gap has a line or recipe in the skill named beside it, or is closed with a reason; item 6 also has a warning at export; items 12 and 17 a collapsed-pack and collapsed-face check; item 15 a test pinning the compression setting; items 13 and 21: a critic gets art_score numbers in an ordinary round.

## Found

Relayed by griffball-coordinator-a3 from the GriffBall Diver skin build. Not folded: content/packs/creative is frozen, so this waits with the pack's other work (held on KIT-CREATIVE-EXPORT).

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
