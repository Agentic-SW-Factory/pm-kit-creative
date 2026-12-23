id: KIT-CREATIVE-SKIN-GAPS
area: content
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/skin-gaps
design: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
blocked_on: -
scope: content/packs/creative/skills/specialty-3d-assets/SKILL.md
summary: Catch collapsed UV islands and images embedded in a glb before a 3D asset is delivered

## Observed

From the owner's request in GriffBall Q-2702 (note the gaps found while building the Diver skin). Two of the 23 noted gaps are defects no pack check catches:

- Blender's `pack_islands` at a 24/1024 margin collapsed 547 UV islands to points, and an unwrap collapsed one chart's UVs to a single point. Nothing failed; the texture was simply wrong.
- Blender's glb export silently embeds images when the material nodes carry textures, so the file grows and the repo's own textures are ignored. Nothing warns.

Step 9 of `content/packs/creative/skills/specialty-3d-assets/SKILL.md` validates names, budget and UVs, but neither of these. No file under `optional/` or `kitlib/` checks UVs (searched 2026-12-23 at a6fd1eb).

## Done when

- Step 9 names both checks: no UV island or face collapsed to zero area, and no image bytes embedded in the glb unless the asset is meant to carry them.
- The design decides whether a small tool under `optional/comfy/` does it. If so: a fixture with a zero-area island fails, and embedded image bytes are printed, both under `tests/optional/comfy/`.

## Left out, with the reason (2026-12-23)

The other gaps are not carried over. Owner, 2026-12-23: "make sure the old art lessons dont override the new lessons. some of the old lessons may be out of date or the wrong direction."

- Already in the pack, by eye: approved image first, fidelity before colour, metal judged in game light, wear and patina placement, body proportions checked at the reference camera.
- Out of date: art_score numbers for the critic (the pack judges by eye; scores are never required).
- Lessons, which need no record: texture recipe, concept prompt wording, Nyquist and texel numbers, strap edge wear, hue drift, metallic values. A session that meets one again writes it into the lessons tree itself.
- The game repo's own: texel and PNG budgets, BC7 import settings, ragdoll colliders.

The full old list is in this record's history before 2026-12-23.

## Found

Relayed by griffball-coordinator-a3 from the GriffBall Diver skin build, 2026-12-15; moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c).
