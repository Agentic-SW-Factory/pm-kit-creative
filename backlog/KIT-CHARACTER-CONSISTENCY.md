id: KIT-CHARACTER-CONSISTENCY
area: content
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/character-consistency
design_base: c33ff24a47a3665f0c4e80537eb211d05c034b28
design_by: a4d211cdd13af29c9
design_sha: fae248ab189a47755f6f7426c5c3711b1277995bb0ea416c676a9bc43358b9db
blocked_on: -
scope: knowledge/asset-generation/lessons/concept-images.md
scope: knowledge/asset-generation/lessons/INDEX.md
scope: content/packs/creative/skills/specialty-rigging/SKILL.md
summary: Research one character kept consistent across ComfyUI stills and Blender shots; add on-2s/beat lines to rigging

Owner request 2026-12-14, relayed by project-fuse's coordinator (items 1 and 3: animation, character).

Analyst check (2026-12-14):
- Mocap retarget, keying and filmstrips are already in specialty-rigging "Character route" steps 4-6. A rig shared across skins is rule 8.
- Two pieces are new: stepped "on 2s" timing and keying to beat markers. project-fuse already codes both (anime_lib.py `step_animation`, `add_beat_markers`) and keeps them.
- The kit's knowledge has nothing on keeping one character consistent across ComfyUI stills (no IP-Adapter, no character sheet). The only lead is the `edit` model in MODELS.md.
- The VRM import stays in project-fuse (import_character.py).

Done when:
1. A research spike, with a measured round under the machine lock, settles a repeatable way to keep one character consistent across stills and shots. Its lessons go into knowledge/asset-generation/lessons/.
2. specialty-rigging gains at most two lines naming on-2s timing and beat-marker keying as options.

## Found

Found on no branch (or on a branch since landed); not folded: new owner request; no branch covers characters

Original kit scope also named knowledge/asset-generation, which is in this repo too.

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

Home: the method is a lesson, not a recipe, so it goes in `knowledge/asset-generation/lessons/concept-images.md`. README "Who writes" puts how to compose an image in `lessons/`, and only a generator setting in `BEST_PRACTICES.md`. The `edit` settings do not change here, and `BEST_PRACTICES.md` is owner only. No new tool, script, model or download.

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
2. The part list, written from the model sheet before any image is generated: the five or six parts that identify the character, each with its place and colour, and which of them each shot shows.
3. The finish sheet: front three-quarter and back three-quarter renders side by side, given one `edit` for finish (worn brass, canvas weave, stylised 3D game character). Seeds 1, 2, 3; the first with every part right is used. If none is, stop and report. The critic never sees this sheet: two of the three arms are given it, so showing it would favour them.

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

Same six shots, same seeds (11 and 12), same words for pose, camera, light, place and finish. Only the images given, and the sentence saying what each image is, differ. Seed 11 runs for every arm first (18 edits); only arms still in run seed 12 (6 each). No hex codes in a prompt (an earlier session record: they turned a flame blue-white).

| Arm | Image 1 | Image 2 | Tests |
|---|---|---|---|
| A, sheet and words | front half of the finish sheet | finish sheet | a still with no Blender frame |
| B, frame only | the shot's Blender frame | none | whether the frame alone carries the character |
| C, frame and sheet | the shot's Blender frame | finish sheet | whether the sheet also holds the finish steady |

Arm A's first image is half of the finish sheet, enlarged, so A starts softer than B and C. The result says so.

### Measure

One fresh art critic per judged seed, dispatched by the coordinator, by `content/packs/creative/skills/specialty-art-critique/SKILL.md`. The brief holds:

- STYLE GOAL: the finish phrase. KEEP: the part list, with the parts each shot shows. Reference: the model sheet. Quality reference: none, on purpose.
- Images only: the model sheet, one sheet per shot (one candidate per arm still in, shuffled, coded), and one row sheet (one row of six per arm, shuffled). Row codes differ from shot codes, and the brief never says that they show the same images. The builder keeps the key and hands it over after the answers.
- Each sheet is at most 3000 px a side: shot sheets hold three images at full size, row sheets are scaled down to fit. Eight images per critic.

Questions, each answered yes, no or cannot tell:

- Per image: (a) the same character as the model sheet, and each listed part the shot shows present, in its place and its colour, allowing for the light; (b) pose and camera as asked; (c) light and place as asked. An image is KEPT when no answer is no. "Cannot tell" is reported beside the count and does not fail an image. Misses are reported apart as character, pose and light.
- Per row: do these six read as one character in one finish?
- With two or more rows: the order of the rows, from most to least one character in one finish.

The critic's own `Verdict:` line is reported and decides nothing here.

### Decision rule, fixed before the run

1. After seed 11 an arm stops if it has 3 or more images not KEPT, or if its row is not a yes: it can no longer pass. The other arms run seed 12.
2. An arm passes with 10 or more of its 12 images KEPT and a yes to the row question on both seeds. "Cannot tell" on a row is not a yes.
3. If B and C both pass, C wins only if its row is placed above B's on both seeds. Otherwise B wins, which needs one image less.
4. If only one of B and C passes, it is the method. If A passes as well, it is noted as the route for a still with no Blender shot. If only A passes, A is the method.
5. If no arm passes, no method is written: report the misses by kind and stop. No extra arm without a new approval.
6. The winner is repeated on the stevedore: its own part list and model sheet, a finish sheet if the arm uses one, six shots, seed 11, a fresh critic, the same questions. The lesson is written only with 5 or more of 6 KEPT and a yes to the row question.

Twelve images per arm on one character is a small sample: it can separate a method that works from one that does not, not two close ones.

### Budget

- Edits: at most 48 (finish sheet up to 3, 18 on seed 11, up to 18 on seed 12, stevedore up to 9). At most 21 if no arm survives seed 11.
- GPU: 32 to 52 minutes for 48 edits at 40 to 65 s, 14 to 23 for 21. Past edits on this machine finished about 38 s apart (median of 24 gaps); two-image edits were not timed apart and may be slower. Model loading and Blender renders come on top, untimed: allow 10 to 15 minutes.
- One `comfy_gen.py up` session per batch of six edits, then `down`, so a batch stays within README's slice of about 10 minutes and other work gets the card in between. A batch past 15 minutes is stopped and reported.
- Critic dispatches: one to three (seed 11; seed 12 if an arm survives; the stevedore if there is a winner).
- `edit --out` is an untracked folder in this worktree, `character-round/` (README, "`--out` is always inside the repository"). It is never committed, and is deleted before the gate and the landing. The pose script, the Blender renders and the critic's sheets stay in the session's scratch folder. Blender runs through `machine_lock.py run --kind render`, `edit` through its own booking. Nothing goes to the owner as art.

### What gets written

- First, re-read `concept-images.md` and `lessons/INDEX.md` at current main. An existing lesson stands unless this round tested that exact point.
- `concept-images.md`, by eye, no numbers, each bullet at most two lines. The claim covers only a character with an approved 3D model, and says that faces are untried (the diver shows none).
  - C wins: no new bullet. C is a case of the bullet at lines 11-12 ("draw a rough layout by script and edit with it as one input image and a finished image as a second"), so that bullet is extended: for a character with an approved 3D model, the layout is its posed render, and the same finished image goes into every still.
  - B wins: one new bullet: edit each still from a render of the approved 3D model, posed and framed for that shot, with the same finish words every time.
  - A passes: one short bullet for a still with no render, or, if A is the method, that bullet alone.
  - The file's `Applies to:` line and its `INDEX.md` row widen to stills of one character across shots.
- `specialty-rigging/SKILL.md`, "Character route", two lines. They do not depend on the round:
  - Option, stepped timing for a stylised look: hold each pose for two frames ("on 2s", 12 poses a second at 24 fps) with a Stepped modifier on the clip's curves; the keys stay as they are.
  - Option, motion cut to music: a timeline marker on each beat, with contacts and pose changes keyed on those frames.
  - Before the first line is written, a scratch Blender run checks that the modifier holds poses, what a glb export does with it, and whether `motion_check.py` reports the stepped clip as jerk spikes. If it does, the first line says so.
- This record: a `## Result` section with the counts and misses per arm, the critic's answers and the session line.
- The creative library, whatever the outcome, a failed round included: one keyword line in README rule 5's form (`date | command | model | what for | result | lesson`). This repository has no library root, so the builder puts the line in its report and the coordinator has it written as a session record from a repository that has the root. The record closes only after that.

### Tests

None new. `tests/knowledge/test_knowledge.py` already checks the index rows and that no project is named.

## Files

- `knowledge/asset-generation/lessons/concept-images.md`
- `knowledge/asset-generation/lessons/INDEX.md`
- `content/packs/creative/skills/specialty-rigging/SKILL.md`

## Result, round 1

2026-12-23, seed 11, 18 edits, one blind art critic. No arm passed, so by rules 1 and 5 no method is written, and seed 12 and the stevedore were not run.

| Arm | KEPT | Images with a miss other than colour | Row reads as one character |
|---|---|---|---|
| A, sheet and words | 0 of 6 | 5: a second knife on the right thigh (shots 1, 2); left arm raised, not right (3); left hand down, one hose, low camera (5); full body, not waist up (6) | answer not passed on to the builder; it changes nothing |
| B, frame only | 1 of 6 (shot 4) | 5: armour redesigned or missing (1, 2, 5, 6); brown suit (3, a colour miss of its own, not the sheet's) | no: "several different divers" |
| C, frame and sheet | 0 of 6 | 2: camera low, not high, and a stray brass fragment (5); framed to the knees, not the waist (6) | yes, and ranked first |

A and B are out whatever the sheet's colours. C is unproven, not passed: its other four images (shots 1 to 4) missed on colour only, a forest-green suit and copper brass, which are the finish sheet's colours.

### The finish sheet was the wrong one

The design asks for the first of three seeds with every part right, and a stop if there is none. Seed 1 had brown boots; seed 3 lost the window bars and had a brown belt and chest box; seed 2 had every part in place but the wrong suit and brass colours. The builder used seed 2 and ran the arms before asking; the coordinator accepted it before the verdict. Both calls were wrong: the round should have stopped there.

Measured afterwards, as median colours on the pixels where the plain render shows each material: hue of the suit 123 in the model, 132 in the sheet, 133 in C and 116 to 117 in B (shots 1 and 2, plain light); hue of the brass 82, 70, 69 to 72 and 84 to 89. C took the sheet's colours; B, which never got the sheet, stayed near the model's. Both came out darker than the model.

### Did the edits keep the Blender frame?

Outline overlap with the frame (1 is the same outline), from `rembg` cut-outs. It was in a draft of the design and not in the approved one; it decides nothing.

| Shot | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| B | 0.83 | 0.99 | 0.92 | 0.99 | 0.99 | 0.73 |
| C | 0.99 | 0.91 | 0.85 | 0.70 | 0.61 | 0.63 |

- Shot 5: the frame has the high camera asked for; C left it. B, with the same frame and words, kept it. The frame's hand stops above the ground while the words say it reaches the ground, and C moved the pose to fit the words.
- Shot 6: the frame is cut below the belt as asked, but tight, with one hand cut off. Both arms drew the figure smaller (best fit 0.86 for B, 0.82 for C), so the sheet alone is not the cause.
- Shot 3: the frame hides the raised arm behind the helmet; both arms moved it forward. Shot 4: the frame hardly shows the stride; C opened the legs, B did not.
- So the frames of shots 3 to 6 did not show clearly what the words asked, which is a fault in the inputs, and C, given two images, followed its frame less closely than B in shots 4 and 5.

### Departures from the design

- The part list was written after finish sheet seed 1, but before seeds 2 and 3 and every arm image.
- Finish sheet seeds 2 and 3 ran in one session.
- The model's own rest pose is a T, so the arms were lowered for the model sheet, the finish sheet and shots 1, 2 and 6.
- Arm A's first image was the enlarged front half of the finish sheet, padded at the sides, so A started softer.
- The host stopped the batch for low memory before arm C's first edit; that session was closed, and all six C images come from one later session.

### Cost

21 edits (3 sheets, 18 arm images), 35.9 s each on average over the 18, about 13 minutes of session time after start-up. The cut-outs took one more minute.
