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
5. Before animation: a pose sweep and a bend test per joint (arm raised, elbow, knee, shoulder, hip, squat, reach across, head); look for skin gaps and parts passing through each other. Contact sheet: fixed camera, light, labelled frames (a clip: every frame, `creative.md` "Visual loop"); read every image back.
6. Skins share one skeleton, bone map and rest pose (clips, hitboxes and carry stay shared); repeat 4-5 per skin. A per-skin proportion lever is an owner-approved exception, asked before round 1 when the concept is out of reach of the shared rig.
7. Blender, renders: machine lock render kind (skill machine-lock-run). No random seeds, timestamps.
8. Validate export re-imported from disk vs contract; sheet; commit (skill builder).

Advice: rigid plates gap at elbows, shoulders, hands; test raised arm, head, neck first. Metarig script API may fail in installed Blender: try early, fall back to bone list. Motion keyed, retargeted or mocap per repo.

Poses: start from a given or approved reference image; first check the rig's bones and limits can reach it, else name the real lever. Judge a hand accessory edge-on and in the hold frame; with arm length fixed by the rig, thickness is the lever.

First-person poses:
- Check the weapon head stays in frame at every key pose before refining the hands; arm armour close to the camera eats the frame.
- When arms move away from the camera, check every changed frame for a forearm missing at the frame edge (a floating glove).
- A hand facing the wrong way is not fixed by shortening its fingers: for a grip to read as wrapping, the back of the hand faces the viewer's side the knuckles are on.

## Character route

Optional, for a generated character (caps: `<kit>/knowledge/asset-generation/BEST_PRACTICES.md`): picked A-pose sheet, TRELLIS.2 mesh, cleanup script (joint loops, texture and normal bake, LODs), Rigify metarig renamed to the bone map, automatic weights. Locomotion: mocap (CMU BVH first, Mixamo only owner-downloaded), retargeted and baked, or keyed with Bezier easing, overlap, damped springs for tails and cloth. Visual loop (`creative.md`): every frame of each clip as contact sheets; the critic reads them; the owner gets the playable clip (gif).

## Never

- Hand-edit exported rig/mesh; change the shared skeleton or bone map for one skin, unless the owner approved a per-skin proportion lever.

## Report

Sheet path/URL first, then your honest list of what still looks wrong; what you saw; files, branch, commit; rig's remaining needs. Optional aids: worst gap per pose and skin, validator table, `motion_check.py`.
