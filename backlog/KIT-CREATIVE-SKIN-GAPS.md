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
scope: optional/comfy/glb_check.py
scope: tests/optional/comfy/test_glb_check.py
scope: content/packs/creative/skills/specialty-rigging/SKILL.md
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

## Design

### Home
A new standard-library tool, `optional/comfy/glb_check.py`, run on the exported `.glb` (the delivered file), so it needs no Blender and no machine lock. Not lines in a Blender script step: those would see the source scene or a re-import, would not see what the exporter embedded, and could not be tested. No glb reader exists to reuse: `optional/` and `kitlib/` (here and in the kit) only load glb through Blender's importer (searched 2026-12-23), so this is the first and only one.

### Contract
`python <kit>/optional/comfy/glb_check.py [--flat MATERIAL]... [--images] A.glb [B.glb ...]`

- Collapsed UVs: a triangle with UV area <= `UV_ZERO` (1e-9 UV units squared, about 1/60 of a texel on a 4096 map) whose 3D area is > `REAL_AREA` (1e-8 times the square of the primitive's largest extent, so unit and size free). Per triangle, so it covers both a collapsed island and a collapsed face, and UVs collapsed to a line. `TEXCOORD_0` only. One line per mesh and material: `file: mesh/material: N of M triangles collapsed`.
- Intended collapse (flat-colour palette texturing): `--flat MATERIAL`, repeatable, skips that material. No automatic exemption for a wholly collapsed material: a bad unwrap can collapse all of it.
- A primitive with no UVs is printed (`no UVs`) and does not fail.
- Embedded images (an image in a bufferView or a `data:` URI): each printed with its name and byte count. A failure by default; `--images` says the asset is meant to carry them (a `to3d` result does), and they are then information only.
- The asset says it is intended by these flags on the check command, which goes into the sheet beside the rebuild command (step 10). No sidecar file.
- Cannot read (exit 2, `REFUSED: file: reason` on stderr, as the sibling tools): not a binary glTF, truncated or bad JSON, `KHR_draco_mesh_compression` or `EXT_meshopt_compression` in `extensionsUsed` (re-export uncompressed), non-float positions or UVs, sparse or bufferView-less accessors, a triangle strip or fan. Lines and points are skipped.
- Exit codes: 0 passed, 1 a check failed (`FAIL` lines), 2 refused. 1 is new beside the siblings' 0 and 2, because this tool is a pass or fail check. With several files all are checked and the worst code wins.

### Skill
Step 9 of specialty-3d-assets names both checks and the command; step 10's sheet keeps the flags used. Step 8 of specialty-rigging gets a short pointer to step 9's check: the observed failure was a skin build, which runs under that skill.

### Deletes
Nothing.

### Tests
`tests/optional/comfy/test_glb_check.py`: a small builder in the test packs a glb with `struct` (no committed binary, no Blender).
1. A triangle with its three UVs on one point fails; the same file with `--flat` on its material passes; a good triangle passes; a zero-area 3D triangle is not counted.
2. An embedded image fails and its bytes are printed; with `--images` it passes and they are still printed.
3. A draco file is refused with exit 2.

### Evidence (read-only scan of the 18 glbs tracked in GriffBall, 2026-12-23)
- The pack tracks no asset and no text of it mentions palette texturing. GriffBall does use it: `floor-detail.glb` and `ball.glb` (material `colormap`) have every triangle collapsed; `sword_anims.glb` has both materials on a single point; the two energy sword blades have 376 of 892 (11 distinct points). The skin and prop glbs have none.
- Every collapsed triangle there has UV area exactly 0, and no other triangle is at or below 1e-7.
- No file uses draco or meshopt, and none embeds an image.
- Not measured: a `to3d` mesh, which may carry a few degenerate UV triangles and would then fail.

## Files

- `optional/comfy/glb_check.py` (new)
- `tests/optional/comfy/test_glb_check.py` (new)
- `content/packs/creative/skills/specialty-3d-assets/SKILL.md`
- `content/packs/creative/skills/specialty-rigging/SKILL.md`
