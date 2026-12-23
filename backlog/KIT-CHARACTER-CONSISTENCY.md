id: KIT-CHARACTER-CONSISTENCY
area: content
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/character-consistency
design: c33ff24a47a3665f0c4e80537eb211d05c034b28
blocked_on: -
scope: content/packs/creative/skills/specialty-rigging/SKILL.md
scope: knowledge/asset-generation/BEST_PRACTICES.md
scope: knowledge/asset-generation/lessons
summary: Research one character kept consistent across ComfyUI stills and Blender shots; add on-2s/beat lines to rigging

Owner request 2026-12-14, relayed by project-fuse's coordinator (items 1 and 3: animation, character).

Analyst check (2026-12-14):
- Mocap retarget, keying and filmstrips are already in specialty-rigging "Character route" steps 4-6. A rig shared across skins is rule 8.
- Two pieces are new: stepped "on 2s" timing and keying to beat markers. project-fuse already codes both (anime_lib.py `step_animation`, `add_beat_markers`) and keeps them.
- The kit's knowledge has nothing on keeping one character consistent across ComfyUI stills (no IP-Adapter, no character sheet). The only lead is the `edit` model in MODELS.md.
- The VRM import stays in project-fuse (import_character.py).

Done when:
1. A research spike, with a measured round under the machine lock, settles a repeatable way to keep one character consistent across stills and shots. Its lessons go into knowledge/asset-generation/BEST_PRACTICES.md.
2. specialty-rigging gains at most two lines naming on-2s timing and beat-marker keying as options.

## Found

Found on no branch (or on a branch since landed); not folded: new owner request; no branch covers characters

Original kit scope also named knowledge/asset-generation, which is in this repo too.

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

Home: the method is a lesson, not a recipe, so it goes in `knowledge/asset-generation/lessons/concept-images.md`. README "Who writes" puts how to compose an image in `lessons/`, and only a generator setting in `BEST_PRACTICES.md`. The `edit` settings do not change here, and `BEST_PRACTICES.md` is owner only. Done-when 1 names `BEST_PRACTICES.md`; approving this design moves it to `lessons/`. No new tool, script, model or download.

### Question

Which images must `comfy_gen.py edit` be given so that one character stays the same in every still, and matches the Blender shots?

### Source of truth

The rigged Blender model decides shape, parts, colours and proportions. Shots are rendered from it. Stills are edits of renders of it, so both sides start from the same thing. A detail invented in a still counts only once it is built into the model. A character with no model yet: the picked concept image leads until the model exists (this round does not test that case). Key stills only: running `edit` on every frame of a shot is not tested.

### What is installed

Read from the saved object_info of 2026-12-23 and the model folders:

- Usable: Qwen-Image-Edit 2511 with the 4-step LoRA (`edit`, approved, Apache-2.0). Its encoder node takes 3 images; `edit` passes 2. The output takes its shape from image 1. The 2511 card claims better character consistency; the 2509 card says 1 to 3 input images work best and that depth, edge and keypoint maps work as inputs.
- No IP-Adapter, PuLID or InstantID node. PhotoMaker, style-model and ControlNet nodes exist, but their model folders are empty.
- Installed, not in `MODELS.md`, not used here: Qwen-Image 2.1 (up to 10 references, but its research licence bars commercial use) and the 2511 multiple-angles LoRA (Apache-2.0; 96 fixed camera positions, no poses, and a 3D model gives any angle already).
- Cut: training a LoRA for each character. The trainer node exists, but the base model is 20 GB on a 12 GB card, and every new character would need its own training.

### Test character

The diver, `rigging/diver-player-20261114.glb` in the creative library: rigged, flat material colours, no face, and parts that differ left to right and front to back. For the repeat, `rigging/stevedore-player-20261115.glb`: the nine main joints compared have the same names and rest pose, so one pose script should drive both. Both are the owner's own game characters, used only as test subjects.

### Inputs, made once

1. Blender renders of the library file: a model sheet (front, both sides, back) and the six shot frames, 880x1184 (a canvas size `edit` keeps, so nothing is cropped), plain grey background, even light, real material colours.
2. The part list, written from the model sheet before any image is generated: about ten parts, each with its place and colour, and which of them each shot shows.
3. The finish sheet: front three-quarter and back three-quarter renders side by side, given one `edit` for finish (worn brass, canvas weave, stylised 3D game character). Seeds 1, 2, 3; the first with every part right is used. If none is, stop and report.

### Shots

| Shot | Pose | Camera | Light and place |
|---|---|---|---|
| 1 | rest | front, eye level | soft studio, plain grey |
| 2 | rest | back three-quarter | soft studio, plain grey |
| 3 | stride, right arm raised | the character's left side | low warm sun, stone quay |
| 4 | stride, right arm raised | front three-quarter, low | low warm sun, stone quay |
| 5 | crouch, one hand down | front three-quarter, high | cold moonlight, wet quay |
| 6 | rest | front three-quarter, waist up | one orange lamp, dark room |

### Arms

Same six shots, same seeds (11 and 12), same words for pose, camera, light, place and finish. Only the images given, and the sentence saying what each image is, differ. 12 images per arm, 36 in all. No hex codes in a prompt (an earlier session record: they turned a flame blue-white).

| Arm | Image 1 | Image 2 | Tests |
|---|---|---|---|
| A, sheet and words | front half of the finish sheet | finish sheet | a still with no Blender frame |
| B, frame only | the shot's Blender frame | none | whether the frame alone carries the character |
| C, frame and sheet | the shot's Blender frame | finish sheet | whether the sheet also holds the finish steady |

### Measure

The art critic, dispatched by the coordinator, sees images only: the model sheet, one sheet per shot (six candidates in shuffled order, coded labels), and two sheets of three rows (one row per arm, one sheet per seed, rows shuffled). The builder keeps the key and hands it over after the answers are in.

- Per image, yes or no: same character as the model sheet; each listed part present, in its place and its colour, allowing for the light; pose and camera as asked; light and place as asked. An image is KEPT only when all are yes, so an image `edit` barely changed does not win.
- Per sheet of rows: which row reads most as one character in one finish.
- Reported, never decides: how far the outline of each B and C image overlaps its Blender frame (`rembg` cut-out, a few lines of scratch Python).

### Decision rule, fixed before the run

1. An arm passes with 10 or more of its 12 images KEPT.
2. B against C, when both pass: 2 or more images apart, the higher wins. Closer than that is a tie: C wins only if the critic picks its row on both seeds, else B, which needs one image less.
3. If only one of B and C passes, it is the method. A passing as well is written as the route for a still with no Blender shot; A failing is written as "pose it in Blender first". If only A passes, A is the method.
4. No arm passes: no method is written. Report the commonest failure and stop; no extra arm without a new approval.
5. The winner is repeated on the stevedore: its own finish sheet, six shots, seed 11, a fresh critic. 5 or more of 6 KEPT, and the lesson is written. Fewer: report, write nothing.

Twelve images per arm on one character is a small sample: it can separate a method that works from one that does not, not two close ones.

### Budget

- GPU: about 8 to 13 minutes per arm (12 edits at 40 to 65 s; past edits on this machine finished about 38 s apart, the median of 24 gaps, and two-image edits may be slower). With finish sheets, cut-outs, the repeat, renders and model loading, about 50 to 70 minutes in all.
- One `comfy_gen.py up` session per arm, with `down` after it, so other work gets the card in between. An arm past 20 minutes is stopped and reported.
- Blender runs through `machine_lock.py run --kind render`, `edit` through its own booking. Two critic dispatches.
- Scripts, renders and images stay in the session's scratch folder: no repository asset is being made, and nothing is committed or shown to the owner as art.

### What gets written

- `concept-images.md`: at most three bullets, by eye, no numbers. Expected, if C wins: take each still from a render of the 3D model posed and framed for that shot; give the same finished front-and-back picture as the second image every time, or each still invents its own wear; a detail liked in a still goes into the model first. Its `Applies to:` line, and its row in `INDEX.md`, widen to stills of a character across shots.
- `specialty-rigging/SKILL.md`, "Character route", two lines, whatever the round shows:
  - Option, stepped timing for a stylised look: hold each pose for two frames ("on 2s", 12 poses a second at 24 fps) with a Stepped modifier on the clip's curves; the keys stay as they are.
  - Option, motion cut to music: a timeline marker on each beat, with contacts and pose changes keyed on those frames.
  - Before the first line is written, a scratch Blender run checks that the modifier holds poses and what a glb export does with it.
- This record: a `## Result` section with the counts per arm, the critic's answers and the session line. This repository has no library root to write a session record to.

### Tests

None new. `tests/knowledge/test_knowledge.py` already checks the index rows and that no project is named.

## Files

- `knowledge/asset-generation/lessons/concept-images.md`
- `knowledge/asset-generation/lessons/INDEX.md`
- `content/packs/creative/skills/specialty-rigging/SKILL.md`
