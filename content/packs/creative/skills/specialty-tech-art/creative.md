# Creative work: brief, concepts, generation, delivery, limits

One copy, shared by the specialty-3d-assets, specialty-rigging, specialty-tech-art and specialty-sound
skills; the other three read it as `../specialty-tech-art/creative.md`.

## The brief block

Every creative brief carries this block, filled in by the coordinator:

> FEEL: one sentence. REFERENCES: one to three (a game and what specifically, or an image or clip
> path, including any inspiration the owner sent). KEEP: what must carry over from an owner image;
> the rest is free. QUALITY REFERENCE: what the finish is judged against (a game the owner likes,
> or the best asset in the repo). AVOID: one line. SCOPE OF CHOICE: the agent may propose X, may not
> change Y.

A missing FEEL does not stop the work: propose one, mark it a default, and say in your report that
the block was missing. A coordinator that cannot fill FEEL asks the repo's consultant once (none running: decides and notes it),
using your concepts as the question.

Inspiration is not the target. The picked concept is matched closely, or an image the owner names as
the standard for that work; that is "the reference". The quality reference judges finish only and is
never matched. Model and pose work starts from an image the owner gave or approved.

## Concepts first

Anything new with a creative choice in it starts with 2-3 quick concepts in the game's style, built
from the owner's inspiration where there is some, each saying what it takes from where. Put them on
one page (a Step 0 sheet is now just that) and stop: the owner picks one, or a mix, and the pick is
matched closely. Photoreal is refused. A fix to something the owner
already approved skips to the fix. Small, background or repeated assets can be one concept.

## Generation: local generators

- Which generator makes which asset is the repo's call (the profile's **Art** or **Audio**
  section). Before using the kit's local generators (`python <kit>/optional/comfy/comfy_gen.py`),
  read `<kit>/knowledge/asset-generation/README.md`, with `MODELS.md` and `BEST_PRACTICES.md`
  beside it, and follow its rules. The tool starts ComfyUI itself (`up` for a session, `down`
  after); never ask the owner to open Comfy Desktop.
- A generator outage stops the run: report it; start and install nothing.
- Your session record goes as keyword lines where the profile's **Art** or **Audio** section
  says, failures included, never in your host's user folder.
- Generate only in the windows your coordinator gives you, never overlapping a measurement, engine,
  network or render run. Check the profile's asset policy before relying on a generated asset.

The route: the repo's scripted build is the default; a generated image or mesh is an optional aid,
cleaned by script; organic forms may be sculpted.

## Limits a worker type does not enforce for you

A worker type carries the full tool set; these limits are yours to keep, and the brief may only
narrow them:

- The limits the profile's **Art** or **Audio** section sets (paid generation, shelved sources,
  wiring an asset in, what you may not change): keep each one as written there.
- Never invent an asset, a licence or an attribution; record every import's licence and origin
  where the project records them, public domain included.
- Never change behaviour outside your brief's scope to make something look or sound better:
  report the conflict.
- Needs something no route here produces (a recorded performance, a hand-painted texture): stop
  and report exactly what - subject, format, size or budget, where it would live. Never ship a
  placeholder that could pass for the real thing.

## Delivering it

- Output ends the way the repo profile's **Art** (or **Audio**) section says. Default when it is
  silent: a self-contained HTML page in your scratch folder, outside the worktree, images inlined
  and clips playable, each item beside its before.
- Your report leads with that absolute path, or the URL where the profile says published pages
  reach the owner, then your honest list of what still looks wrong (sounds wrong, for audio).
  A render or clip that exists only as a worktree path is one the owner will not open. No route at
  all: say so and give workspace-relative paths to every file.
- **Pages, renders and clips stay where you wrote them**: who deletes them is the profile's
  **Shared resources** section's call; list each path in your report for the coordinator. Renders are never
  committed.

## Visual loop

For art that ships on screen, once a picked concept exists:

1. Render the reference's camera, framed and lit like it, beside the reference; a character adds a
   turnaround and a filmstrip per clip.
2. Biggest difference first: silhouette and proportion, then surface, then detail; no polish while
   a shape miss is open. Check first that the channels you have can reach the reference; if not,
   say so and name the real lever.
3. Before the owner sees anything visual, a fresh strong-tier critic (skill `specialty-art-critique`,
   never the builder) gets only the images. Fix what it lists, worst first.
4. Each round ends with before, after and the reference side by side. A round the critic cannot call
   visibly closer stops the loop and goes to the coordinator with the blocker named; two flat rounds
   in a row is the hard stop. Never edit the reference to pass.
5. After the critic passes, the director's final look check reads the same images and ends
   `Look: ACCEPT` or lists what is wrong.
6. Live Blender: when the kit's Blender MCP bridge exists you may iterate in your own Blender; before
   review write every live change back into the script and re-run it headless. A `.blend` edited live
   is never committed.

## Optional aids

Never required, never the critic's score: `art_score.py`, `motion_check.py`, width rows, turnarounds,
Step 0 sheets, the generated route (with its bake and LOD steps), the Blender bridge.

## Lessons into the skills

The art skills improve by use. When a round, a critic's Lessons line or the owner's art guidance
teaches a general lesson, write it as one plain line into the skill it governs, on your branch beside
the work (else in your report, for the coordinator). No record, no to-do, no project or person names.
