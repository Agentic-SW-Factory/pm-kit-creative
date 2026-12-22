id: KIT-ART-SCORE-GAPS
area: optional
priority: 4
priority_by: agent
effort: -
state: open
blocked_on: -
scope: optional/comfy/art_score.py
scope: optional/comfy/rubric.json
scope: tests/optional/comfy/test_art_score.py
scope: content/packs/creative/skills/specialty-art-critique/SKILL.md
summary: art_score measurement gaps the critics hit that need a design change (after kit/creative-critique)

## Observed
Three art critiques (Step 0, round 1 and round 2 of the lantern) ran on optional/comfy/art_score.py and hit these gaps. Each was left unbuilt because it is outside the approved KIT-CREATIVE-CRITIQUE Design.
1. The centroid reads "bottom" on every base-heavy piece. It measures the pixel mass, not the bounding-box centre, which a critic misreads.
2. The papercut and clay backdrops darken at the bottom edge, so edge_touch counts backdrop as foreground. The fix belongs in the generation brief, as a plain-backdrop rule.
3. The --sheet form caps a looked axis at 3, so its mean is at most 3.25 unless palette is 4.
4. Shadow and ground are not told apart.
5. The 16 px component grid drops thin wires.
6. There is no per-region brightness number, so "the flame is brightest" is judged by eye.
7. Margins are not measured.
8. The background value (the #808080 target) is not reported.
9. The --sheet form has no difference image.
10. A blank frame gets shape ceiling 4, because components 0 and edge_touch 0 both get band 4 (review note on frame_numbers).

## Done when
A reviewed design picks which of these to build; the rest are closed with a reason. art_score.py stays under its line cap.

## Found

Found on kit/creative-critique; not folded: Each item changes which numbers the approved Design prints, or its mask or grid model, so it needs a new design review.

Scope overlaps the work of kit/creative-critique when filed:
  content/packs/creative/skills/specialty-art-critique/SKILL.md vs content/packs/creative/skills/specialty-art-critique/SKILL.md (changed on kit/creative-critique)
  optional/comfy/art_score.py vs optional/comfy/art_score.py (changed on kit/creative-critique)
  optional/comfy/rubric.json vs optional/comfy/rubric.json (changed on kit/creative-critique)
  tests/optional/comfy/test_art_score.py vs tests/optional/comfy/test_art_score.py (changed on kit/creative-critique)
  optional/comfy/art_score.py vs optional/comfy/art_score.py (scope of KIT-CREATIVE-CRITIQUE, pulled by kit/creative-critique)
  optional/comfy/rubric.json vs optional/comfy/rubric.json (scope of KIT-CREATIVE-CRITIQUE, pulled by kit/creative-critique)
  tests/optional/comfy/test_art_score.py vs tests/optional/comfy/test_art_score.py (scope of KIT-CREATIVE-CRITIQUE, pulled by kit/creative-critique)
  content/packs/creative/skills/specialty-art-critique/SKILL.md vs content/packs/creative/skills/specialty-art-critique/SKILL.md (scope of KIT-CREATIVE-CRITIQUE, pulled by kit/creative-critique)

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c); all scope is pack files now; found on kit/creative-critique (landed)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

Blocked on item:KIT-CREATIVE-EXPORT (2026-12-14): scope includes content/packs/creative (frozen during the pack export, owner Q-2679/Q-2699) and the art-critique tooling that goes with it; design it in the pack repo after KIT-CREATIVE-EXPORT

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
