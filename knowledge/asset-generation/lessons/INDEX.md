# Art lessons

Rules for making each kind of art, learned in real rounds and judged by eye. Folders are subject
kinds, from general to specific; each file holds lessons true for every subject in its folder.

## Reading

Find your subject's folder (a humanoid character: `3d/jointed/humanoid/`; a prop: `3d/`; a HUD:
`ui/`). Read every file on the path from this folder down to it: the files here, then those in each
folder on the way. Never read a folder off your path. A file's `Crop:` line names the parts the
builder shows the critic in close crops.

## Files

- `review.md` | any art
- `rounds.md` | any art
- `concept-images.md` | concept and mood images made with an image generator
- `maps/layout.md` | game maps and arenas
- `maps/signals.md` | goals, signs and markers in game maps and arenas
- `maps/light.md` | game maps and arenas
- `ui/layout.md` | UI and HUD
- `3d/form.md` | any 3D asset
- `3d/wear.md` | any textured 3D asset
- `3d/metal.md` | 3D assets with metal surfaces
- `3d/light-and-value.md` | any lit 3D asset
- `3d/animated.md` | any 3D asset with animation clips
- `3d/jointed/joints.md` | jointed or articulated bodies
- `3d/jointed/pose.md` | jointed or articulated bodies
- `3d/jointed/cloth-and-folds.md` | cloth on jointed or articulated bodies
- `3d/jointed/humanoid/hands.md` | humanoid hands, gloves and grips
- `3d/jointed/humanoid/body.md` | humanoid bodies
- `3d/jointed/humanoid/first-person.md` | humanoid arms and held items seen from a first-person camera
- `vfx/particles.md` | particle effects

Later folders (`3d/props/`, `2d/`) are made with their first lesson.

## Adding a lesson

When a round, a critic's `Lessons:` line or the owner's art guidance teaches something general:

1. Write it for the subject kind, judged by eye: one bullet of at most two lines, what the eye sees
   and then the fix. No thresholds or measured numbers; no project, game or person names; no ids
   or dates; a short generic example at most.
2. Put it in the most general folder where it holds for every subject inside; if one subject there
   breaks it, go one folder down.
3. In that folder: a file already says it, stop; it contradicts a lesson, replace that lesson; no
   file fits its topic, make one (`# Topic`, `Applies to:`, an optional `Crop:`) and add its row
   above; no folder for the subject kind, make it.
4. A file past about 12 lessons splits by topic.
5. Write it on a branch of the creative pack's repository as you work; your report lists each
   lesson and its file. A generator or tool setting (model, parameters, workflow settings) is no
   lesson here: it goes to `BEST_PRACTICES.md` (README rule 5). How to brief or compose an image,
   and the tool steps for getting a layout right, are lessons.
