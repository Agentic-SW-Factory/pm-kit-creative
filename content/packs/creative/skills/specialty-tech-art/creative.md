# Creative work: brief, concepts, generation, delivery, limits

## The brief block

> FEEL: one sentence. REFERENCES: one to three (a game and what specifically, or an image or clip
> path, including any inspiration the owner sent). KEEP: what must carry over from an owner image;
> the rest is free. QUALITY REFERENCE: what the finish is judged against (a game the owner likes,
> or the best asset in the repo). AVOID: one line. SCOPE OF CHOICE: the agent may propose X, may not
> change Y.

A missing FEEL does not stop the work: propose one, mark it a default, say so in your report.

Inspiration is not the target. "The reference" is the picked concept, matched closely, or an image
the owner names as the standard for that work. The quality reference judges finish only and is never
matched. Model and pose work starts from an image the owner gave or approved.

## Concepts first

Anything new with a creative choice starts with 2-3 quick concepts in the game's style, built from the
owner's inspiration where there is some, each saying what it takes from where. Lay them on one page and stop: the owner picks one, or a mix, and the pick is matched
closely. Photoreal is refused. A fix to something already approved skips to the fix.

## Generation: local generators

- The repo's profile (**Art** or **Audio**) says which generator makes which asset. Before using the
  kit's (`python <kit>/optional/comfy/comfy_gen.py`), read `<kit>/knowledge/asset-generation/README.md`
  with `MODELS.md` and `BEST_PRACTICES.md` beside it. The tool starts ComfyUI itself (`up`, `down`);
  never ask the owner to open Comfy Desktop.
- An outage stops the run: report it; start and install nothing. Record your session as keyword lines
  where the profile says. Generate only in the windows your coordinator gives you; check the
  asset policy before relying on a generated asset.
- The route: the repo's scripted build is the default; a generated image or mesh is an optional aid,
  cleaned by script; organic forms may be sculpted.

## Limits

- Keep each limit the profile's **Art** or **Audio** section sets. Never invent an asset, a licence
  or an attribution; record every import's licence and origin. Never change behaviour outside your
  scope to make something look or sound better: report it.
- A need no route here meets (a recorded performance, a hand-painted texture): stop and report what,
  in what format and size, and where it would live. Never ship a placeholder that could pass for it.

## Delivering it

- Output ends as the profile says. Default: a self-contained HTML page in your scratch folder outside
  the worktree, images inlined and clips playable, each item beside its before.
- Your report leads with that absolute path (or the URL the profile gives), then your honest list of
  what still looks wrong (sounds wrong, for audio). A worktree-only path is one the owner will not
  open. No route at all: say so and list the files.
- Pages, renders and clips stay where you wrote them; list each path. Renders are never committed.

## Visual loop

For art that ships on screen, once a picked concept exists:

1. Render at the reference's camera, framed and lit like it, beside the reference. An animation
   (a character clip, a swing, any motion) is rendered whole (owner rule): every frame, shown to the
   critic as stills in order on labelled contact sheets (a critic reads only the first frame of a
   gif; above 20 images per request each is at most 3000 px a side), never a few picked stills.
   The critic judges motion across frames as well as each pose. `render_glb.py --filmstrip` draws
   `--frames N` (default 8) per clip, one row per clip: raise N to cover the whole clip and, for a
   long one, split the frames into sheets of 12-16. The animation itself, as a gif (made by the
   repo's render route, or ffmpeg or Pillow where the machine has them; an animated PNG is the
   fallback), is attached to any hub question, to-do or approval about it (`--attach`; the hub
   takes a file of up to 8 MiB).
2. A first-person or game-camera render plays the clip the game plays under that pose (e.g. Idle),
   never the rest pose (seen: a rest-pose first-person render showed the carry 0.1-0.2 of the frame
   off).
3. Biggest difference first: silhouette and proportion, then surface, then detail; no polish while a
   shape miss is open. First check your channels can reach the reference; if not, name the real lever.
   A preview that applies a pose step twice can draw a rig offset from the game (seen: 30 mm low):
   when a numeric probe and a render disagree, overlay the probe's points on the render before
   tuning anything.
4. Before the owner sees anything visual, a fresh strong-tier critic (skill `specialty-art-critique`,
   never the builder) gets only the images. Fix what it lists, worst first.
5. Each round ends with before, after and the reference side by side. A round the critic cannot call
   visibly closer stops the loop and goes to the coordinator with the blocker named; two flat rounds
   in a row is the hard stop. Never edit the reference to pass.
6. After the critic passes, the director's final look check reads the same images: `Look: ACCEPT` or
   what is wrong.
7. Live Blender (the kit's bridge) is allowed; write every live change back into the script and re-run
   it headless before review. A live-edited `.blend` is never committed.

## Optional aids

Never required, never the critic's score: `art_score.py`, `motion_check.py`, width rows, turnarounds,
Step 0 sheets, the generated route (with its bake and LOD steps), the Blender bridge.

## Lessons into the skills

When a round, a critic's Lessons line or the owner's art guidance teaches a general lesson, write it as
one plain line into the skill it governs, on your branch beside the work (else in your report). No
record, no to-do, no project or person names.
