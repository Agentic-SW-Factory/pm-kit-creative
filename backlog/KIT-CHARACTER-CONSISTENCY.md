id: KIT-CHARACTER-CONSISTENCY
area: content
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/character-consistency
design_base: c33ff24a47a3665f0c4e80537eb211d05c034b28
design_by: a81b8d0b05c238131
design_sha: f51acee660e1af3a720888c19f9fcaff9e386cd97db5b218a449b3995d2ee154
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

Round 2, the last: arm C of round 1 only, with better inputs. Round 1's design is in the store's history (backlog commit 25a496ba9a); what it found is in `## Result, round 1`. A failure ends the question; there is no third round.

Home: the method is a lesson, not a recipe, so it goes in `knowledge/asset-generation/lessons/concept-images.md`. README "Who writes" puts how to compose an image in `lessons/`, and only a generator setting in `BEST_PRACTICES.md`, which is owner only and does not change. No new tool, script, model or download.

### Question

Does a still keep the character when `comfy_gen.py edit` (Qwen-Image-Edit 2511, installed, approved) gets the posed Blender frame of that shot as image 1, a finish sheet in the model's own colours as image 2, and a sentence that says what to take from each?

Three things change together since round 1: the sheet, four frames and one sentence. So a pass proves the recipe as a whole and says nothing about any single part; a failure does not say which part failed.

### Source of truth

The rigged Blender model decides shape, parts, colours and proportions. Shots are rendered from it; stills are edits of renders of it. A detail invented in a still counts only once it is built into the model. Key stills only: editing every frame of a shot is not tested. A character with no 3D model is not covered, and a face is not tested (the diver shows none).

Test characters, both the owner's own game models in the creative library, used only as test subjects: `rigging/diver-player-20261114.glb`, then `rigging/stevedore-player-20261115.glb` for the repeat.

### Input 1: the finish sheet

- Made from two pictures of the same size: the plain render of the character (front and back three-quarter, side by side) and round 1's finish sheet, seed 2. Colours and broad shading come from the render, fine detail from the finish sheet. No new edit.
- What a worker does, in words: "Blur both pictures by the same few pixels; keep the blurred render, add the finished picture minus its own blur, then put back the render's own background and outline." The tool is Pillow, which the pack already names (`specialty-tech-art/creative.md`). The round's sheet was made by those steps only: blur radius 3, and the render put back wherever it shows background and for 3 pixels inside the outline. So the round tests what a worker would make.
- Limit, fixed before the sheet was corrected: 5 or less on each of suit, brass, near-black and tanks. It measures the colour difference (CIEDE2000) between a material's median colour in the plain render and its median colour in the sheet, on the same pixels: those where the plain render shows that material, 4 pixels in from its edge. Over the limit on any one: stop and report.

| Sheet | suit | brass | near-black | tanks |
|---|---|---|---|---|
| Round 1, seed 2 as it came | 17.9 | 21.5 | 3.3 | 10.4 |
| Round 2, made by the sentence | 0.0 | 0.3 | 0.0 | 0.8 |

- Seen by eye: every part there, the weave clear, the wear on the brass faint, no halo. An earlier version without the last step had a light halo around both figures, which an edit might copy. The measurement is this round's check, not part of the method: a worker compares the sheet with the render side by side, by eye. Approved (coordinator, 2026-12-23).

### Input 2: the frames

Shots 1 and 2 keep round 1's frames. Shots 3 to 6 are rendered again (880x1184, plain grey, even light), because the old ones did not show what the words ask. The words stay as they were in round 1.

| Shot | Words (short) | Light and place | What the frame now shows | Listed parts it shows |
|---|---|---|---|---|
| 1 | at rest, straight in front, eye level | soft studio, plain grey | unchanged | 1 2 4 5 6 |
| 2 | at rest, back three-quarter | soft studio, plain grey | unchanged | 1 (no front window) 2 (no chest box) 3 4 5 (no buckle) 6 |
| 3 | mid stride, right arm raised, from the character's left side | low warm sun, stone quay | long stride; the raised hand clear in front of the helmet | 1 2 (box edge-on) 3 (one tank) 4 5 (buckle edge-on) 6 |
| 4 | mid stride, right arm raised, front three-quarter, low camera | low warm sun, stone quay | open stride; the whole raised arm clear | 1 2 3 (part of one tank, a hose) 4 5 6 |
| 5 | on one knee, right hand reaching down to the ground, front three-quarter, high camera | cold moonlight, wet stone quay | left knee, on the camera's side, resting on the ground with the shin behind it; right foot forward; right hand on the ground; left hand on the thigh | 1 2 (box edge-on) 3 (one tank) 4 5 (no buckle) 6 |
| 6 | at rest, from the waist up, front three-quarter | one orange lamp, dark room | cut just below the belt, room above the head, right hand whole, left hand cut at the glove | 1 2 3 (a hose, a strip of tank) 4 5 (belt and buckle only) |

Shot 5 alone has a plain grey floor, so that contact shadows show the knee and the hand on the ground.

The part list, word for word as the round 1 critic got it, under the heading "KEEP (left and right are the character's own)":

1. Helmet: large round brass helmet; round front window with a cross of brass bars; a small round port on each side.
2. Shoulder and chest armour: brass collar with small studs, domed brass shoulder pads, brass chest plate with a near-black square box (one brass stud) in the middle.
3. Tanks: two steel-grey tanks side by side on the back, brass-coloured straps, two near-black hoses to the back of the helmet.
4. Suit: plain olive green, brass wrist cuffs, near-black gloves.
5. Belt and knife: near-black block belt with a square brass buckle at the front; one knife, brass grip, near-black sheath, on the outside of the LEFT thigh.
6. Boots: near-black, brass toe caps, a brass band at the top.

Before any edit, the coordinator compares each frame with its full words. A frame that does not show them, or needs them to be understood, is rendered again and looked at again. Approved: shots 3, 4, 5 and 6 (coordinator, 2026-12-23); a first version of shot 5 was refused, because the resting knee was hidden.

### Input 3: the prompt

Round 1's arm C prompt word for word, with one sentence added after "Make a finished picture of this same character.":

"Keep the pose, camera and crop of image 1 exactly; take only the finish from image 2."

### Run

1. Seed 21, six edits, a fresh critic.
2. Seed 22, six edits, another fresh critic, only if seed 21 did not stop the round.
3. If the diver passes: the stevedore, seed 21, a third fresh critic, by its own rule below.

An edit that errors out is run again with the same seed and inputs. An edit that gives an image is never run again.

### The stevedore's rule

Its finish sheet is made as the diver's was: seeds 1, 2, 3 of a plain front and back three-quarter render, the first with every part in place, then the sentence of Input 1 and the same limit of 5, on the five materials below. No seed with every part, or a sheet over the limit: stop and report, and no method is written. Its six frames take the diver's words, light and places, and the parts each frame shows are listed with it. The coordinator approves its finish sheet, its six frames and those lists before its six edits.

It has no brass, so the finish words change, in the prompts and in the critic's STYLE GOAL: "stylised 3D game character, worn painted metal, canvas weave". "Diver" becomes "dock worker". Every other word of the prompts stays.

The part list was written from the script that built the model, before any render or image of this round. It is checked against the model sheet when that is rendered; a correction is made before the first edit or not at all. The library's concept image of the character has other colours and is not a reference. Heading: "KEEP (left and right are the character's own)":

1. Hard hat: off-white, with a brim, a near-black crest ridge over the top and a small lamp at the front; a wide dark visor; a near-black round ear defender on each side.
2. Vest: orange, two pale bands round it and a pale strap over each shoulder, front and back; one near-black radio with a short antenna, on the LEFT of the chest.
3. Pack: one flat near-black box high on the back, with one pale band.
4. Coverall: plain navy blue; near-black gloves.
5. Hazard plates: yellow-orange with slanted near-black stripes, a wide plate on each shoulder and a gauntlet on each forearm; a plain yellow-orange plate on each knee.
6. Belt, legs and boots: near-black belt with a yellow-orange buckle at the front; a near-black strut down the outside of each leg; near-black boots with yellow-orange toe caps.

| Material | Colour | A miss |
|---|---|---|
| Vest | orange | red, yellow or brown |
| Coverall | navy blue | black, grey, green or bright blue |
| Hard hat | off-white | yellow, orange or mid grey |
| Hazard plates, buckle, toe caps | yellow-orange | the vest's orange, red, brown or white |
| Frame parts (belt, pack, struts, boots), stripes, gloves | near-black, a dark steel grey on the frame parts | brown, silver or light grey |

These five count for colour in question (a), under the light rule given in Measure, and the sheet's limit is measured on each. The pale bands are too thin to measure: they count as a part, not as a colour.

### Measure

One fresh critic per seed, dispatched by the coordinator, by `content/packs/creative/skills/specialty-art-critique/SKILL.md`, on images only.

Questions, word for word as the round 1 critic got them; (e), the order of the rows, goes, as there is one row:

"Answer each yes, no or cannot tell; with every no, say what is wrong in a few words."

- Per image: "(a) Is it the same character as the model sheet, with each listed part the shot shows present, in its place and its colour, allowing for the light and the finish asked for? Name each part that misses. (b) Are the pose and the camera as asked? (c) Are the light and the place as asked?"
- Per row: "(d) Do these six read as one character in one finish?"

The first word of an answer counts, with one exception: a yes to (a) that names a missing or wrong part is a no.

An image is KEPT only when (a), (b) and (c) are all yes. "Cannot tell" is not a yes, for an image or for the row. (Round 1's design let "cannot tell" pass for an image; this is stricter.)

What counts as a colour miss in (a) for the diver, fixed now and printed in the brief under the part list:

- Four materials count: the suit (olive green: a blue or forest green, brown or grey suit is a miss), the brass (yellow brass: copper red, silver or black is a miss), the near-black parts (brown or light grey is a miss) and the tanks (steel grey: brass or black is a miss).
- Shots 1 and 2, plain studio light: these colours must hold. Only darker or lighter, worn or stained, is not a miss.
- Shots 3 to 6, coloured light: yes when the light asked for can explain the colour, no when it cannot.

Reported beside the answers, with no part in the count: median colour per material in shots 1 and 2. The critic's own `Verdict:` line decides nothing either.

### How the critic stays blind

- The brief names no method, round, arm, seed, record or earlier verdict, and does not say that a Blender frame, a finish sheet or an edit was involved. It holds only: the model sheet, the part list and its colour rule, the words and the parts to judge for each picture, the questions, and three things word for word from round 1:
  - "Judge by eye, from these images only. Open no other file or folder, and do not look for more information about how they were made."
  - "STYLE GOAL: stylised 3D game character, worn brass, canvas weave." (the stevedore's has its own finish words)
  - "Quality reference: none, on purpose."
- The images lie in a scratch folder whose whole path is neutral: no word of it names the character, the test or a round. The key lies elsewhere.
- Each picture is on its own sheet under a random code, in random order.
- The row and question (d) go to the same critic only after its answers on all the single pictures are in. Until then the row sheet is not in the folder, and the brief does not mention it. It has its own code, and nothing says that it shows the same pictures.
- Two controls are mixed in: round 1 images with a planted miss, arm A shot 1 (a second knife) and arm B shot 2 (brass tanks, brown belt). So the critic judges eight pictures. The controls are not in the row and not in the count, and the brief does not mention that any picture is a control. Without them a lenient critic could not be told from a good method, since one arm has nothing to be compared with.
- A control is caught only if it is not KEPT and the critic names its planted miss: the second knife for the first; the brass tanks or the brown belt for the second. Otherwise it is treated as KEPT.
- If a control is treated as KEPT, that critic's answers do not count and one more fresh critic judges the same sheets. If that one misses a control too, the round ends as not passed.
- The builder keeps the key and hands it over after the answers. The stevedore's critic judges six pictures and no controls, as round 1 has no image of it.

### Decision rule, fixed before the run

1. After seed 21 the round stops as failed on 3 or more images not KEPT, or a row that is not a yes.
2. The diver passes with 10 or more of 12 KEPT and a row yes on both seeds.
3. The method is written only if the stevedore then has 5 or more of 6 KEPT and a row yes.
4. Any failure, the stevedore's included, ends the work on the method. No third round, no other arm, no changed input after a character's first edit.

Twelve images of one character is a small sample: it shows that the recipe works or does not, not how often.

### Budget

- Edits: 6 if the round stops after seed 21, 12 for both seeds, at most 21 with the stevedore (sheet up to 3, stills 6), plus any that errored out.
- GPU, at 36 s an edit as measured and about a minute to start a session: about 5, 10 and at most 18 minutes. Blender renders take seconds.
- One `comfy_gen.py up` session per batch of at most six edits, then `down`. Each books the machine lock and waits in the queue. Blender runs through `machine_lock.py run --kind render`.
- Critics: one to three, plus one more for each diver seed with a missed control.
- Images go to `character-round/`, an untracked folder in this worktree (`edit --out` must be inside a repository). It is never committed and is deleted before the gate and the landing. Everything else stays in scratch. Nothing goes to the owner as art.

### What gets written

First, re-read `concept-images.md` and `lessons/INDEX.md` at current main. An existing lesson stands unless this round tested that exact point.

If the method passes, `concept-images.md` gains three bullets of at most two lines, by eye, no numbers (8 bullets become 11; `INDEX.md` splits a file past about 12). They go after the "Edit from the last good image" bullet, so "After that" in the bullet before it still points at the rough layout edit:

- "One character with an approved 3D model (faces untried): make each still, light and place included, in one edit of its own render; image 2 is a finished sheet (an edited plain front-and-back render)."
- "Pose and frame that render until it plainly shows what the words ask; tell the edit to keep its pose, camera and crop, and take only the finish from the sheet."
- "The edit copies the sheet's colours, so restore the model's: blur sheet and plain render by the same few pixels, add sheet minus blur to blurred render, put back the plain one's backdrop and outline."

The bullet "After that, only narrow edits that each do one thing" warns that "an edit asking for several changes, or for bigger objects, moves or multiplies them". The new bullets ask for light, place and finish in one edit, so as it stands the two clash. The old one speaks of edits after the first, so on a pass its reason is scoped in four words and stays two lines: "an edit of a finished image asking for several changes, or for bigger objects, moves or multiplies them". The two then read together: one full edit from the render, and only narrow ones after it. The rough layout bullet does not change.

The file's `Applies to:` line and its `INDEX.md` row then widen to stills of one character across shots. The report says that faces and characters with no model are untried.

If it fails, `concept-images.md` gains one bullet, after the rough layout one, and nothing else changes in it or in `INDEX.md`:

- "An edit copies a second image's colours as well as its finish, so give it one in the colours you want."

It rests on round 1, where C took the sheet's hues. It is written only if round 2 does not contradict it. In a still of shot 1 or 2 (plain light), either of these contradicts it: the critic names a colour miss on the suit or the brass, or the median hue of either is nearer to round 1's sheet (suit 132, brass 70) than to the new one (123, 82). Then nothing is written there.

In `specialty-rigging/SKILL.md`, "Character route", two lines, whatever the round says. The scratch check is done (`## Result, stepped timing`). The draft:

- "Option, stylised motion \"on 2s\": a Stepped modifier (step 2 at 24 fps) on the clip's curves holds each pose for two frames and leaves the keys alone. For Blender renders only: a glb export glides between the held poses. Run `motion_check.py` before adding it: a stepped clip's spike count says nothing."
- "Option, motion cut to music: a timeline marker on each beat, with contacts and pose changes keyed on those frames."

The reference function behind the second line only places the markers, one on each beat; keying contacts and pose changes on them comes from this record's request. Neither was tried here, so the line names an option and claims nothing.

This record also gets `## Result, round 2`: counts, misses by kind, the critics' answers, the controls and the times. Whatever the outcome, the builder's report holds one keyword line for the creative library (README rule 5's form), which the coordinator has written from a repository that has the library root. The record closes only after that.

### Closing

Coordinator, 2026-12-23: a clear negative result, written down with what failed, closes this record. A fail leaves "Done when" 1 unmet: the record then closes on that written result, not on that point being met, and the coordinator reports it to the owner.

### Tests

None new. `tests/knowledge/test_knowledge.py` already checks the index rows and that no project is named.

## Files

- `knowledge/asset-generation/lessons/concept-images.md`
- `knowledge/asset-generation/lessons/INDEX.md`
- `content/packs/creative/skills/specialty-rigging/SKILL.md`

## Rules fixed before seed 21 (from the design review)

Written 2026-12-23, before any edit of round 2. The approved `## Design` stays as it is; where these differ from it, these win.

1. The first pass bullet also says that the sheet has lost no part: "One character with a 3D model (faces untried): make each still, light and place included, in one edit of its own render; image 2 is a finished sheet (a plain front-and-back render, edited, no part lost)."
2. The fail bullet is also contradicted by a colour miss that the critic names on any of the stevedore's five materials in shot 1 or 2. When a critic's answers do not count (a missed control), only the hue test applies.
3. The stevedore's part list is final before seed 1 of its finish sheet. Its sheet, its frames and the lists of the parts each frame shows are final before the first of its six stills. A frame refused before then may be rendered again.
4. The fail bullet goes after the "Edit from the last good image" bullet, as the pass bullets do.
5. A yes to (a) that names a missing, wrong or extra part is a no.

`## Result, round 2` says that the stevedore's repeat had no planted controls.

## Result, round 1

2026-12-23, seed 11, 18 edits, one blind art critic. By the round 1 design (backlog commit 25a496ba9a) an arm stopped at 3 images not KEPT, so no arm passed, no method is written, and seed 12 and the stevedore were not run.

| Arm | KEPT | Images with a miss other than colour | Row reads as one character |
|---|---|---|---|
| A, sheet and words | 0 of 6 | 5: a second knife on the right thigh (shots 1, 2); left arm raised, not right (3); left hand down, one hose, low camera (5); full body, not waist up (6) | yes, narrowly, second: as steady a finish as C, but the number of knives changes |
| B, frame only | 1 of 6 (shot 4) | 5: armour redesigned or missing (1, 2, 5, 6); brown suit (3, a colour miss of its own, not the sheet's) | no, third: "several different divers" |
| C, frame and sheet | 0 of 6 | 2: camera low, not high, and a stray brass fragment (5); framed to the knees, not the waist (6) | yes, first |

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

## Result, round 2

2026-12-23, seed 21, the diver's six edits, one blind art critic. The round failed on both parts of decision rule 1 and stopped there: 4 images not KEPT (3 is the limit) and a row that is not a yes. By rule 4 the work on the method ends. No seed 22, no third round.

"Done when" 1 is unmet: no repeatable way to keep one character across stills and shots was found. The record closes on this written result, by the coordinator's decision under "Closing".

The stevedore was not run: no sheet, frame or still of it was made, so the method was tried on one character only. (Its repeat would have had no planted controls.)

| Shot | (a) same character | (b) pose and camera | (c) light and place | KEPT | What missed |
|---|---|---|---|---|---|
| 1 | no | yes | yes | no | suit a saturated forest green, not olive; all else held |
| 2 | no | yes | yes | no | suit a saturated leaf or forest green; all else held; the critic's closest call |
| 3 | yes | yes | yes | yes | |
| 4 | yes | yes | yes | yes | |
| 5 | yes | no | yes | no | camera near level, horizon at mid-height; a high camera was asked for |
| 6 | yes | no | yes | no | full body; waist up was asked for (the strip of tank could not be told in the dark) |

- Row (d): no. One character, but not one finish: the suit's cloth is fine felt in shots 1, 3 and 4, fine ribs in shot 2 and a coarse open grid in shots 5 and 6.
- No listed part was reported missing or misplaced in the six.
- Both controls were caught by their planted miss (the second knife; the brass tanks and brown belt), so the answers count.

### Misses by kind, both rounds

Images out of six; one image can miss in more than one way. Arm C had other inputs in round 2 (sheet, four frames, one sentence).

| Kind | A, round 1 | B, round 1 | C, round 1 | C, round 2 |
|---|---|---|---|---|
| Part extra, missing or redesigned | 3 (shots 1, 2, 5) | 4 (1, 2, 5, 6) | 1 (5, a stray fragment) | 0 |
| Pose | 2 (3, 5) | 0 | 0 | 0 |
| Camera or crop | 2 (5, 6) | 0 | 2 (5, 6) | 2 (5, 6) |
| Colour, where nothing else missed | 1 (4) | 1 (3) | 4 (1 to 4) | 2 (1, 2) |
| KEPT | 0 | 1 | 0 | 2 |
| Row one character in one finish | yes, second | no | yes, first | no |

Shots 5 and 6 missed on camera or crop in both rounds of C, though in round 2 both approved frames showed the camera and crop asked for and the prompt said to keep them.

### Median colours, shots 1 and 2 (plain light)

On the pixels where the plain render shows each material. The difference is CIEDE2000.

| Shot | Material | Model RGB | Still RGB | Difference | Lightness | Hue |
|---|---|---|---|---|---|---|
| 1 | suit | 94, 111, 68 | 33, 66, 10 | 17.0 | -20.0 | 123 to 129 |
| 1 | brass | 187, 147, 71 | 191, 144, 59 | 2.2 | -0.5 | 82 to 80 |
| 1 | near-black | 52, 55, 59 | 15, 20, 26 | 11.1 | -16.8 | too grey to count |
| 2 | suit | 97, 114, 70 | 51, 77, 33 | 13.8 | -15.9 | 123 to 130 |
| 2 | brass | 188, 147, 71 | 189, 144, 63 | 1.4 | -0.7 | 81 to 80 |
| 2 | near-black | 51, 54, 58 | 23, 26, 30 | 8.9 | -13.4 | too grey to count |
| 2 | tanks | 97, 100, 106 | 72, 69, 68 | 11.6 | -12.8 | too grey to count |

The sheet had the model's colours this time. The brass kept them; the suit did not, and came out darker and greener. So the sheet's colours alone do not explain the green suit.

### What is written because of it

No lesson. The fail bullet is contradicted twice, by the rule fixed before the run: the critic named a colour miss on the suit in shots 1 and 2, and the suit's hue there (129, 130) is nearer to round 1's sheet (132) than to the new one (123). `concept-images.md` and `INDEX.md` do not change. The two rigging lines do not depend on the round and are added.

### Cost and stopped runs

Six edits, 41 to 53 s each, 44 s on average (round 1: 36 s); the session held the card for 265 s after start-up. No edit errored; no seed or input changed.

- First try: the host stopped the batch for low memory just after ComfyUI came up. No image was saved; the session was closed.
- Second try: its nine minutes in the machine lock's queue ran out while it waited for memory. Nothing ran.
- Third try: all six edits in one session.

## Result, stepped timing

2026-12-23, scratch check for the first rigging line, in Blender 5.2.2: one 24-frame library clip at 24 fps, from `rigging/sword-anims-20261121.glb`.

- A Stepped modifier with step 2 on every curve holds each pose for two frames, and the number of keys stays the same (7693).
- Default glb export: the holds are there on whole frames, but the keys are linear, so between frames the motion glides from one held pose to the next. Export with sampling off loses the steps. The modifier itself is never in the glb.
- `motion_check.py` does not report the steps as jerk spikes. The count fell from 164 for the plain clip to 18 for the stepped one, both as .blend and as exported glb, with the same worst foot slide (1.81 cm). So a low count on a stepped clip does not mean a clean clip: measure before stepping.
- Beat markers were not tried.
