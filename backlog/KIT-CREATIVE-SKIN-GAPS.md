id: KIT-CREATIVE-SKIN-GAPS
area: content
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/skin-gaps
design_base: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
design_by: a3b751d74f9841fb6
design_sha: 9382688d977aad0a3affc36b445e06ee7603bdc2eea14549442abf52e24ba44c
blocked_on: -
scope: optional/comfy/glb_check.py
scope: tests/optional/comfy/test_glb_check.py
scope: content/packs/creative/skills/specialty-3d-assets/SKILL.md
scope: content/packs/creative/skills/specialty-rigging/SKILL.md
scope: knowledge/asset-generation/README.md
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
A new standard-library tool, `optional/comfy/glb_check.py`, run on the exported `.glb` (the delivered file), so it needs no Blender and no machine lock. Not lines in a Blender script step: a re-import does show embedded images, but Blender's `import_pack_images` packs external ones too, so the two look alike; and such lines could not be tested. No glb reader exists to reuse: `optional/` and `kitlib/` (here and in the kit) only load glb through Blender's importer (searched 2026-12-23), so this is the first and only one.

### Contract
`python <kit>/optional/comfy/glb_check.py [--flat MATERIAL]... [--images] MODEL.glb ...`

- Collapsed UVs: a triangle whose `TEXCOORD_0` area is <= `UV_ZERO` (1e-8 UV units squared, about 1/6 of a texel on a 4096 map). It covers points and lines. Counted per primitive, in local space.
- One rule: FAIL when the collapsed triangles hold more than 1e-5 of that primitive's 3D surface; below that, print the count only. One line per such mesh and material: `file: mesh/material: N of M triangles collapsed, S of the surface`.
- Intended collapse (flat-colour palette texturing): `--flat MATERIAL`, repeatable, skips that material. No automatic exemption for a wholly collapsed material (a bad pack collapses all of it) and none for untextured materials: the docstring says the exported glbs carry no textures because the engine assigns them, so such a skip would miss the observed failure.
- A primitive with no UVs is printed (`no UVs`) and does not fail.
- Triangles are read through `indices`; non-indexed triangles are read in order. Lines and points are skipped.
- Embedded images (an image in a bufferView or a `data:` URI): each printed with its name and byte count. A failure by default; `--images` says the asset is meant to carry them (a `to3d` result does), and they are then information only.
- Cannot read: one refusal branch for every unreadable file or encoding (`REFUSED: file: reason` on stderr, as the sibling tools): not a binary glTF, truncated or bad JSON, `KHR_draco_mesh_compression` or `EXT_meshopt_compression` in `extensionsUsed` (re-export uncompressed), non-float positions or UVs, a triangle strip or fan, and a sparse or bufferView-less accessor only where the check reads it (`POSITION`, `TEXCOORD_0`, indices; sparse morph targets are fine).
- Exit codes: 0 passed, 1 a check failed (`FAIL` lines), 2 refused. 1 is new beside the siblings' 0 and 2, because this tool is a pass or fail check. With several files all are checked and the worst code wins.

### Wording
- specialty-3d-assets step 9, after "UVs.": "Then the file itself: `python <kit>/optional/comfy/glb_check.py OUT.glb` fails UVs collapsed to a point or line (`pack_islands` margin too large, failed unwrap: repack, rebake) and images embedded in the glb (re-export with `export_image_format='NONE'`). Intended: `--flat MATERIAL` (flat colour from one texel), `--images` (the glb carries its textures)."
- specialty-3d-assets step 10: "rebuild command, `glb_check.py` command with its flags".
- specialty-rigging step 8: "Validate export re-imported from disk vs contract; run `glb_check.py` on it (specialty-3d-assets step 9); sheet; commit (skill builder)."
- knowledge/asset-generation/README.md, "The tool": `python <kit>/optional/comfy/glb_check.py [--flat MATERIAL]... [--images] MODEL.glb ...`. pack/video-check holds this file and lands first.

### Deletes
Nothing.

### Tests
`tests/optional/comfy/test_glb_check.py`: a small builder in the test packs a glb with `struct` (no committed binary, no Blender).
1. A triangle with its UVs on one point fails, and so does a tiny non-zero island (area about 1e-13); `--flat` on its material passes; a good triangle passes; a collapsed sliver under 1e-5 of the surface prints its count and passes.
2. An embedded image fails and its bytes are printed; with `--images` it passes and they are still printed.
3. A draco file is refused with exit 2.

### Evidence (2026-12-23)
- Reproduction in Blender 5.2.2: smart project, then `pack_islands(margin=24/1024)`, exported to glb. With `margin_method='FRACTION'` every island collapses (the Diver's 1180 and 600 cube islands, surface share 1.0); the largest collapsed triangle has UV area 2.1e-13 (Diver: 9.9e-14), mostly not exactly zero. `SCALED` and `ADD` collapse nothing (one stray zero triangle on the Diver, share 1.2e-16). So 1e-8 is well above the failure.
- The 18 glbs tracked in GriffBall (read-only): the smallest healthy triangle is 1.1e-7. Real collapses hold 0.20 to 1.0 of a primitive's surface; strays at most 3.4e-10.
- The pack tracks no asset and no text of it mentions palette texturing. GriffBall does use it: material `colormap` in `floor-detail.glb` and `ball.glb` is wholly collapsed; both materials of `sword_anims.glb` sit on one point; the two energy sword blades have 376 of 892 triangles collapsed (11 distinct points). Skin and prop glbs have no failing collapse.
- No file there uses draco or meshopt, and none embeds an image.
- Not measured: a `to3d` mesh.

## Files

- `optional/comfy/glb_check.py`
- `tests/optional/comfy/test_glb_check.py`
- `content/packs/creative/skills/specialty-3d-assets/SKILL.md`
- `content/packs/creative/skills/specialty-rigging/SKILL.md`
- `knowledge/asset-generation/README.md`
