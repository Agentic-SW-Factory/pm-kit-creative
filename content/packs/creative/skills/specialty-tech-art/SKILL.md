---
name: specialty-tech-art
description: Use when your brief says to load it - art that is code: shaders, materials, palettes, UI themes, procedural meshes and textures, lighting, camera, post-processing.
---

# Specialty: art that is code

Dispatch: senior-worker at least, never weak-worker; reads the repo profile's **Branches and worktrees**, **Build and test**, **Shared resources** and **Art**.

`creative.md` beside this file first. Within art direction; silent: propose, never stall. Never change owner-approved look or direction doc.

1. Inputs: direction (document, section), FEEL block, owned vs others' files, lock + port to render. Open direction: owner question, asked by showing answers.
2. Propose mode (no direction): strongly different options, pick none; overrides step 1.
3. Images, edits, cut-outs, upscales: profile **Art** generators only (`creative.md`); meshes: specialty-3d-assets; audio: specialty-sound. A need no route meets: stop, report it.
4. Design question (new look, skin, silent direction): 2-3 concepts first (`creative.md`), as images or shader/palette variants, same scene, camera. Fix: step 5.
5. Existing shaders, materials, themes first: one product look.
6. Art data in resources where project does, editable without rebuild.
7. Shaders are code: meaning-named uniforms; no per-pixel work on full-screen draws; odd terms commented. Direction's budgets (overdraw, transparency, viewports, lights); unmeasured: state cost.
8. Headless, server paths work: window-only code guarded; headless runs check.
9. Visual loop (`creative.md`): render per project, locked, after orphan sweep. `<kit>/optional/comfy/render_glb.py`: kit lock wrapper, run directly (skill machine-lock-run). Read image back vs the reference. Animated: first, peak, last frames.
10. No render: say so, every visual claim unverified; never describe unseen.
11. Page (concepts side by side, or before/after, with cost); commit (skill builder).

## Texture and wear

A clean or flat texture is not finished: real wear and machining detail (chips, grooves, worn metal and straps, machined faces).

- Place wear, never sprinkle it: each mark has a cause and a size, edge and cavity from the geometry; noise reads as a dirtier flat surface.
- Size detail to what shows at play distance; judge relief in grey under a raking light before colour.
- The channel fits the base: metal wear is a roughness or relief change, not colour only; a near-black base shows detail by a normal or roughness step; a near-white base clips under sky light, so recheck after any lighting change. Judge metal in the game's lighting.
- Wear that removes material flattens the finer finish under it. Check wear on the lightest and darkest skin by eye, tinted skins included.
- Fix a weak mark at the mark, never with a material-wide lever that moves approved marks too.

UI: when a container's aspect changes, anchor the asset's own crop edge to the edge that hides it; every row in a card ends on the same left and right edges (share out leftover space, check the render).

## Direction mode

Art director: after the owner's concept pick, write a style sheet beside it as an aid; builders never edit it. Template (palette hex are a deliverable, not a judgement):

- Palette: hex, each with role.
- Camera: FOV, height, pitch, framing; each named view (front, a turntable angle) checked on a render of it before the sheet ships: a label that shows another view is wrong.
- Lighting rig: sun azimuth, elevation, ambient, fog, tonemap, exposure.
- Materials: roughness, rim, toon bands or PBR notes.
- Asset sheet: elements alone, centred, plain mid-grey, shippable generator (`<kit>/knowledge/asset-generation/MODELS.md`); only a composed reference concept from a reference-only model.

## Never

- Claim an asset unseen on disk.

## Report

Page path/URL first, then your honest list of what still looks wrong; frame, what you saw; pick, why; files; unverified; cost, how known; needed assets, described; out-of-scope.
