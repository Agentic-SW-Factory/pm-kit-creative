id: PACK-ART-LESSONS-RETIRE
area: none
priority: 4
priority_by: agent
effort: -
state: open
blocked_on: -
scope: none
session: kit-coordinator-a2
summary: After PACK-REWRITE lands: retire the 8 ART-LESSON* records and remove branch kit/art-lessons-griffball (source only)

PACK-REWRITE supersedes kit/art-lessons-griffball (1ae7530). GriffBall's coordinator ruled that branch never lands: its lessons are number-shaped and serve only as source, and the rewrite maps them in its design. The branch still holds 8 records in flight: ART-LESSON-CLIP-AND-DARK-BASE, -CRITIQUE-EVIDENCE, -NARROW-BAND-MARKS, -SCREEN-SHARE, -WEAR-AT-EVERY-LEVEL, -WEAR-ROUGHNESS-STEP, ART-LESSONS-BASELINE-LAYERS, ART-LESSONS-VISIBLE-LOCAL.

Done when: each of those records is retired, citing PACK-REWRITE's mapping table; the branch and its worktree are removed (worktree_remove, by explicit path); PACK-REWRITE has landed.

## Found

Found on pack/rewrite; not folded: A post-landing cleanup of another branch and its records; it cannot run before the rewrite lands

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
