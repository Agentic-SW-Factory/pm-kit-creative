id: KIT-CREATIVE-LIBRARY
area: content
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-24
pulled_by: pack/library-pooling
blocked_on: -
answer: Q-2829 2026-12-24T07:07:41-05:00
scope: knowledge/asset-generation/LIBRARY.md
scope: knowledge/asset-generation/README.md
summary: Creative library pools reusable work from the projects: a route for scripts, shaders and rendering code

## Failure

The owner (hub Q-2829, 2026-12-24; rule `art.pool-from-real-work`): the library grows from the projects' actual work, and the kit runs no improvement rounds of its own. Today LIBRARY.md has no route for code: an entry's `model` holds a script path inside the source repo, so scripts, shaders and rendering code stay where they were made (GriffBall tools/blender, DeepSlate's renderer). README.md rule 5 and LIBRARY.md "Lessons" offer `docs/ops/assets.md` as an "else", and repos with the library use it anyway.

## Done when

- LIBRARY.md: a reusable script, shader or piece of rendering code is added like an asset (a copy beside its entry, in an existing category; `techart` for shaders and rendering code), and its entry names the source repo, path and commit.
- LIBRARY.md and README.md: a repo with the data root uses the library; `docs/ops/assets.md` is only for a repo without it.
- No text in the pack describes a category-by-category improvement loop.
- The pack's text tests pass.

## Owner request (2026-12-06, in the kit coordinator session)

Inventory all the creative work agents have generated across the owner's repos and centralize what is reusable into a library per category that every agent can use and build on, so that projects that overlap don't regenerate everything from scratch.

The second half of that request, improving each category in turn until he is satisfied, was replaced by his answer below.

## Owner answer (Action Hub, 2026-12-24T07:07:41-05:00)

Question: Q-2829, Creative library: which kind of art should improve next?
Answer: Other
Note: Creative library should be improved from actual work. For example, all of Griff balls work on 3d modeling, rigging ect. deepslates rendering and soon to be music. The kit doesnt need to handle the improvement itself I want to make sure we continue to pool together anything that we can reuse in future projects
