id: PACK-REWRITE
area: content
priority: 3
priority_by: agent
effort: m
state: pulled
pulled_at: 2026-12-18
pulled_by: pack/rewrite
pulled_session: kit-coordinator-a2
design: b09dcf5951b211611a16b584f626d8c594cf5623
blocked_on: -
scope: content/packs/creative/skills
session: kit-coordinator-a2
ref: Z:\AgentTemp\GriffBall-coordinator\creative-pack-postmortem.md
summary: Rewrite the creative pack's art skills per the owner's postmortem: judge on quality and distinct features, not numbers

## What

The owner's direction, relayed by griffball-coordinator-a2 on 2026-12-18: rewrite the creative pack's skills by the postmortem at Z:\AgentTemp\GriffBall-coordinator\creative-pack-postmortem.md (rules 1-8 and its drop list). Critique and art guidance must judge quality and distinct features, not numbers ("judgement based on quality and distinct features rather than values").

Text only, under content/packs/creative/skills. It should land promptly (owner: pack self-edits are fast; no full suite for .md-only changes).

Sources:
- The postmortem: rules 1-8 and the drop list.
- Branch kit/art-lessons-griffball (tip 1ae7530, 4 commits). GriffBall says not to land it as is: its rules are number-shaped (a luminance ratio, a separation number, a spacing statistic, a gap order). Keep any lesson that survives as plain advice and drop the rest. Once this lands, remove that branch.
- Kit record KIT-ART-GUIDANCE-PACK (project-manager store): pack text P1 and P4-P7 and the kit's Art rules H-pm-0090 to H-pm-0110. The rewrite decides each one: kept as plain advice, or dropped by the postmortem.

## Done when

- [ ] The pack skills follow postmortem rules 1-8, and nothing on its drop list remains.
- [ ] Each lesson on kit/art-lessons-griffball and each rule in KIT-ART-GUIDANCE-PACK is named as kept (where) or dropped (which postmortem rule).
- [ ] kit/art-lessons-griffball is removed after the landing.

## Found

Found on no branch (or on a branch since landed); not folded: Owner direction relayed by GriffBall (2026-12-18); no branch carries it

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
