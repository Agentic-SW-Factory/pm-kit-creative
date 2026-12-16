id: ART-LESSON-CRITIQUE-EVIDENCE
area: content
priority: -
priority_by: -
effort: -
state: pulled
pulled_at: 2026-12-15
pulled_by: kit/art-lessons-griffball
blocked_on: -
scope: content/packs/creative/skills/specialty-art-critique/SKILL.md
preempt: same owner request: drafted lessons committed into the pack skills on this branch
preempt_by: kit/art-lessons-griffball
preempt_at: 2026-12-15
displaced: -
summary: Art lessons: rounds carry art_score and same-crop pairs; critique briefs name the slice parts

## Lessons

1. **art.critique-evidence-pairs.** Each art round's evidence includes the art_score numbers and a same-crop pair (last round beside this round) for every gap the round claims to close. Without the numbers, four axes cap at 3. Without the pairs, two rounds look the same at sheet scale.
2. **art.critique-slice-scope.** A critique brief names which parts of the asset its slice covers. Parts left to a later slice are not scored as gaps of this round.

## Sightings

- 2026-12-15, GriffBall: hammer texture maps, round 3 critique (agent ae18a80f82ba8b633).
  - There was no `_score.json`, so the mean reached only 3.0.
  - The r2 and r3 sheets looked the same at sheet scale.
  - The head, which is the S3 slice, filled the most-seen frame.

## Where it would change

content/packs/creative/skills/specialty-art-critique/SKILL.md (its inputs), and creative.md's builder-sheet line.

## Found

Found on no branch (or on a branch since landed); not folded: critique lessons from GriffBall, sent by its coordinator

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
