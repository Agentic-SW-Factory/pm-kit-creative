---
name: specialty-rigging
description: Use when your brief says to load it - rigging and weighting a Blender character as a script, rendering test poses, and sharing one rig across skins.
---

# Specialty: scripted character rigs

Dispatch: senior-worker at least, never weak-worker; reads the repo profile's **Branches and worktrees**, **Build and test**, **Shared resources** and **Art**.

`creative.md` (`../specialty-tech-art/creative.md` from this folder) first. Props: specialty-3d-assets; characters, rigs, skins: yours. The shared rig is the rule; the steps are advice.

1. Inputs: body contract (document, section: skeleton, bone map, rest pose, scale, facing axis, clips, per-skin scenes); mesh; export path. None: stop, say so.
2. Bone map = contract. Armature by script: metarig renamed to map, or bone list at landmarks measured on mesh. Before weighting: one root, contract's parent chain, rest pose, consistent roll, exact names, joints inside mesh.
3. One continuous mesh, joint edge loops. A capped tube per limb segment cannot bend: rebuild, never weight around. A rigid plate within one bone segment: 100% to it; spanning a joint: split.
4. Weights by script by default; paint or edit where an organic form needs it. Check: normalised, influences per vertex within contract (silent: 4), none unweighted, every deforming bone used.
5. Before animation: a pose sweep and a bend test per joint at its full range; look for skin gaps and parts passing through each other. Contact sheet: fixed camera, light, labelled frames (a clip: every frame, `creative.md` "Visual loop"); read every image back. Before a round's plan is fixed, try each planned change in a scratch build with every budget and fit check; the plan keeps what passed.
6. Skins share one skeleton, bone map and rest pose (clips, hitboxes and carry stay shared); repeat 4-5 per skin. A per-skin proportion lever is an owner-approved exception: ask for it at the Visual loop's step 0.
7. Blender, renders: machine lock render kind (skill machine-lock-run). No random seeds, timestamps.
8. Validate export re-imported from disk vs contract; run `glb_check.py` on it (specialty-3d-assets step 9); sheet; commit (skill builder).

Advice: Metarig script API may fail in installed Blender: try early, fall back to bone list.

## Character route

Optional, for a generated character (caps: `<kit>/knowledge/asset-generation/BEST_PRACTICES.md`): picked A-pose sheet, TRELLIS.2 mesh, cleanup script (joint loops, texture and normal bake, LODs), Rigify metarig renamed to the bone map, automatic weights. Locomotion: mocap (CMU BVH first, Mixamo only owner-downloaded), retargeted and baked, or keyed with Bezier easing, overlap, damped springs for tails and cloth. Clips: `creative.md` "Visual loop".

- Option, stylised motion "on 2s": a Stepped modifier (step 2 at 24 fps) on the clip's curves holds each pose for two frames and leaves the keys alone. For Blender renders only: a glb export glides between the held poses. Run `motion_check.py` before adding it: a stepped clip's spike count says nothing.
- Option, motion cut to music: a timeline marker on each beat, with contacts and pose changes keyed on those frames.

## Never

- Hand-edit exported rig/mesh; change the shared skeleton or bone map for one skin, unless the owner approved a per-skin proportion lever.

## Report

Sheet path/URL first, then your honest list of what still looks wrong; what you saw; files, branch, commit; rig's remaining needs. Optional aids: worst gap per pose and skin, validator table, `motion_check.py`.
