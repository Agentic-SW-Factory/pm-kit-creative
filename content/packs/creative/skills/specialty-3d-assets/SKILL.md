---
name: specialty-3d-assets
description: Use when your brief says to load it - building a game-ready 3D prop as a Blender Python script, cleaning generated meshes, validating budgets and delivering a contact sheet.
---

# Specialty: scripted 3D assets

Dispatch: senior-worker at least, never weak-worker; reads the repo profile's **Branches and worktrees**, **Build and test**, **Shared resources** and **Art**.

`creative.md` (`../specialty-tech-art/creative.md` from this folder) first. Props: yours; characters, rigs, skins: skill `specialty-rigging`. The steps are advice. Sheet reader names object, user, feel, untold.

1. Inputs: what, art direction, FEEL block, real size in project units, neighbours, asset path, using scene/material. No size: ask. No **Art** direction: stop, say so.
2. First report names category once: parametric hard-surface (housings, panels, blocky weapons, architecture) scripts well; faces, cloth, creatures, hand-painted detail badly. Then best possible.
3. Creative choice: 2-3 concepts first (`creative.md`), as images or blockouts; the owner picks.
4. Script by default: named constants on top; load-bearing numbers commented; primitives, explicit vertices, modifiers. Shape change = number change.
5. Generated mesh (`to3d`, optional): raw material; scripted cleanup to scale, pivot, triangle budget, separate glow/tint materials. Over-budget detail: a normal-map bake onto a decimated mesh, LODs.
6. Split by material: separately tinted, lit, swapped part = own object, material.
7. Engine export conventions (up/forward axis, scale, origin): no scene correction. Deterministic: no seeds, timestamps, interactive state.
8. Render after first run: several angles, one proving relied-on feature (profile, bevel, cutout); read every image back, say what you see. `<kit>/optional/comfy/render_glb.py`: kit lock wrapper, run directly (skill machine-lock-run); engine-side render (profile's lock) ships. Before a round's plan is fixed, try each planned change in a scratch build with every budget and fit check; the plan keeps what passed.
9. Validate re-imported export, never source scene: names, triangle budget, dimensions vs size, one material per object, UVs. Then the file itself: `python <kit>/optional/comfy/glb_check.py OUT.glb` fails UVs collapsed to a point or line (`pack_islands` with `margin_method='FRACTION'` and too large a margin, failed unwrap: repack, rebake) and images embedded in the glb (re-export with `export_image_format='NONE'`). Intended: `--flat MATERIAL` (flat colour from one texel), `--images` (the glb carries its textures). Wrong shape passes at right size: never report unseen.
10. Sheet (renders, measurements vs budgets, shape constants, rebuild command, `glb_check.py` command with its flags); commit (skill builder). Textures and wear: skill `specialty-tech-art`.

## Never

- Hand-edit exported mesh; commit one without your script or a note of how it was made.

## Report

Sheet path/URL first, then your honest list of what still looks wrong; what renders showed, fixes between rounds; pick, why; files; validator pass/fail table; engine render; branch, commit; unmakeable needs.
