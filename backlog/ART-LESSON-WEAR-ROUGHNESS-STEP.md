id: ART-LESSON-WEAR-ROUGHNESS-STEP
area: content
priority: -
priority_by: -
effort: -
state: pulled
pulled_at: 2026-12-15
pulled_by: kit/art-lessons-griffball
blocked_on: -
scope: content/packs/creative/skills/specialty-tech-art/SKILL.md
preempt: same owner request: drafted lessons committed into the pack skills on this branch
preempt_by: kit/art-lessons-griffball
preempt_at: 2026-12-15
displaced: -
summary: Art lesson: metal wear is a roughness step against the base, not albedo

## Lesson

On metal, wear reads through roughness contrast and reflections, not through albedo. A low-roughness base (under about 0.5) hides every scratch, so set the base roughness with the wear step in mind.

Rule key: art.wear-roughness-step (shared Art rule).

## Sightings

- 2026-12-15, GriffBall: hammer texture maps, round 1 critique (agent aa36d43106c835cf4).
  - The default pole's base roughness was 0.46 against a wear roughness of 0.25.
  - Its brushing and scratches were invisible on the chrome-like default, but showed on the rougher dockhand pole.
  - Fix: base roughness 0.55-0.6, and a roughness step of at least 0.3.

## Where it would change

content/packs/creative/skills/specialty-tech-art/SKILL.md: one line on setting metal wear as a roughness step, pointing at art.wear-roughness-step.

## Same critique, sightings of existing rules (no new rule)

- art.detail-to-pixels:
  - The bake should print each relief feature's texel width and its slope after blur. A feature narrower than about twice the blur sigma loses most of its height.
  - Set the grey-pass raking light per camera, at 20° or less to the surface. A fixed light leaves rotated crops flat.

## Found

Found on no branch (or on a branch since landed); not folded: a critique lesson from GriffBall, sent by its coordinator

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
