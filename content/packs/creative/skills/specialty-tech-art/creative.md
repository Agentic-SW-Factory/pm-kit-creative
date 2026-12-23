# Creative work: brief, concepts, generation, delivery, limits

## The brief block

> FEEL: one sentence. STYLE GOAL: the style or use the work is judged against, in the owner's words.
> REFERENCES: one to three (a game and what specifically, or an image or clip path, including any
> inspiration the owner sent). KEEP: what must carry over from an owner image; the rest is free.
> QUALITY REFERENCE: what the finish is judged against (a game the owner likes, or the best asset in
> the repo). AVOID: one line. SCOPE OF CHOICE: the agent may propose X, may not change Y.

A missing FEEL does not stop the work: propose one, mark it a default, say so in your report. A
missing STYLE GOAL does not stop work that has a reference or is at the concepts step: ask for it in
your report, never propose or default one (the owner's pick of a concept sets it).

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

0. Before round 1, one picture beside the reference: the fixed parts plain (shared rig, held item at
   real size) through the game camera at the reference's; a gap they or your channels can't reach
   goes to the owner, real lever named. Lay a game capture over the preview: judge what it draws.
1. Render at the reference's camera, framed and lit like it, beside it. An animation is rendered
   whole (owner rule): every frame as stills in order on labelled contact sheets, judged for motion and
   pose (a critic reads only a gif's first frame; above 20 images per request each is at most 3000 px
   a side). `render_glb.py --filmstrip --frames N` (default 8) draws a row per clip: N covers the clip,
   in sheets of 12-16 when long. The gif (ffmpeg or Pillow; else an animated PNG) goes with any hub
   post about it (`--attach`, 8 MiB).
2. Biggest difference first: silhouette and proportion, on grey renders until the critic passes the
   shape; then surface, then detail. Each planned change names the render where it shows.
3. Before the owner sees anything visual, a fresh strong-tier critic (skill `specialty-art-critique`,
   never the builder) gets only the images, the STYLE GOAL and the KEEP list, with close crops of
   each `Crop:` part your lessons name. Fix what it lists, worst first.
4. Each round ends with before, after and the reference side by side. A part still wrong gets 2-3
   variants by different levers, side by side next round; the critic picks on quality; variants that
   differ in style go to the owner by its "Owner picks:" line. A round the critic cannot call visibly
   closer goes to the coordinator, blocker named; two flat rounds in a row is the hard stop (a part's
   first variants round does not count toward it). Never edit the reference to pass.
5. After the critic passes the finish, the director's final look check reads the same images:
   `Look: ACCEPT` or what is wrong.
6. Live Blender (the kit's bridge) is allowed; write every live change back into the script and re-run
   it headless before review. A live-edited `.blend` is never committed.

## Optional aids

Never required, never the critic's score: `art_score.py`, `motion_check.py`, width rows, turnarounds,
the optional concept sheet, the generated route (with its bake and LOD steps), the Blender bridge.

## Lessons

Art lessons live by subject kind under `<kit>/knowledge/asset-generation/lessons/INDEX.md`: before
making concepts or the first round, read the files it names on your path; add a lesson as it says.
