id: ART-LESSON-CLIP-AND-DARK-BASE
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
summary: Art lessons: clip check after adding sky light; dark bases meet the floor via normal/roughness

## Lessons

1. **art.clip-check-after-sky.** After adding a reflection environment, count the clipped pixels on the asset in its most-seen frame. A near-white base (about 0.85 sRGB or more) blows out under sky light and hides every wear mark.
2. **art.dark-base-floor.** On near-black bases (rubber, black paint), a detail meets its visibility floor through a normal step or a roughness step. A check that demands an albedo step on them is the wrong gate.

## Sightings

- 2026-12-15, GriffBall: hammer texture maps, round 2 critique (agent a444fe73de9924394).
  - The default trim paint at 0.906 sRGB clipped to white in the first-person idle frame once the studio sky was added.
  - The black rubber grip could not show an 0.08 albedo seam drop, but its seams read through the normal map.

## Where it would change

content/packs/creative/skills/specialty-tech-art/SKILL.md, and the art-critique skill's checks:
- a clip count after any lighting or environment change;
- the visibility floor met by any one channel's step.

## Found

Found on no branch (or on a branch since landed); not folded: critique lessons from GriffBall, sent by its coordinator

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
