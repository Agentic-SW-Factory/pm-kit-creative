---
name: specialty-rigging
description: Use when your brief says to load it - rigging and weighting a Blender character as a script, rendering test poses, and sharing one rig across skins.
---

# Specialty: scripted character rigs

Dispatch: senior-worker at least, never weak-worker; reads the repo profile's **Branches and worktrees**, **Build and test**, **Shared resources** and **Art**.

`creative.md` (`../specialty-tech-art/creative.md` from this folder) first. Props: specialty-3d-assets; characters, rigs, skins: yours. The shared rig is the rule; the steps are advice.

1. Inputs: body contract (document, section: skeleton, bone map, rest pose, scale, facing axis, clips, per-skin scenes: first-person body, ragdoll); mesh; export path. None: stop, say so.
2. Bone map = contract. Armature by script: metarig renamed to map, or bone list at landmarks measured on mesh. Before weighting: one root, contract's parent chain, rest pose, consistent roll, exact names, joints inside mesh.
3. One continuous mesh, joint edge loops. Capped tube per limb segment cannot bend: rebuild, never weight around.
4. Rigid plate within one bone segment: 100% to it; spanning a joint: split.
5. Weights by script by default; paint or edit where an organic form needs it. Transfer from a reference skin only where it fits closely. Check: normalised, influences per vertex within contract (silent: 4), none unweighted, every deforming bone used.
6. Before animation: a pose sweep, a bend test per joint (arm raised, elbow, knee, shoulder, hip, squat, reach across, head); look for skin gaps and parts passing through each other.
7. Sweep + test animations (walk, or repo's shared clips) to a contact sheet: fixed camera, light; labelled frame per pose. Read every image back, say what you see; numbers do not prove shape.
8. Skins share one skeleton, bone map and rest pose (clips, hitboxes and carry stay shared); repeat 5-7 per skin. A per-skin proportion lever is an owner-approved exception, asked before round 1 when the concept is out of reach of the shared rig.
9. Blender, renders: machine lock render kind (skill machine-lock-run). No random seeds, timestamps.
10. Validate export re-imported from disk vs contract (names, rest pose, scale, facing, influences); sheet; commit (skill builder).

Advice: rigid plates gap at elbows, shoulders, hands; test raised arm, head, neck first. Metarig script API may fail in installed Blender: try early, fall back to bone list. Motion keyed, retargeted or mocap per repo; mocap cleanup cost unknown.

Poses: start from a given or approved reference image; first check the rig's bones and limits can reach it, else name the real lever. Judge a hand accessory edge-on and in the hold frame, as players see it; with arm length fixed by the rig, thickness is the lever.

## Character route

An optional route for a generated character; the advice above holds. Caps (faces, textures): `<kit>/knowledge/asset-generation/BEST_PRACTICES.md`; never restate.

1. Picked A-pose sheet (front, side, plain ground); TRELLIS.2 meshes it.
2. Cleanup script: one continuous mesh, joint loops (step 3); bake texture, normal map; LODs by Decimate.
3. Rig: Rigify metarig renamed to bone map, automatic weights, steps 5, 6. Fallback: bone list.
4. Locomotion: mocap, CMU BVH first (Mixamo only owner-downloaded), bundled BVH add-on, retargeted by bone-map constraints, baked. Text-to-motion optional: only owner-approved MODELS.md model.
5. Keyed: Bezier easing, never linear; arcs, holds; overlap, follow-through: phase offsets per chain; tails, cloth: damped springs, baked.
6. Motion loop (`creative.md`, "Visual loop"): turnaround and a filmstrip per clip; `motion_check.py` optional. The critic reads filmstrips; owner gets playable clips.

## Never

- Hand-edit exported rig/mesh; change the shared skeleton or bone map for one skin, unless the owner approved a per-skin proportion lever.

## Report

Sheet path/URL first, then your honest list of what still looks wrong; what you saw; files, branch, commit; rig's remaining needs. Optional aids: worst gap per pose and skin, validator table.
