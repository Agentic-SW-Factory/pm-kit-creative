id: KIT-CREATIVE-LIBRARY
area: content
priority: 4
priority_by: agent
effort: -
state: open
blocked_on: -
review: owner-answer 2026-12-24
answer: Q-2829 2026-12-24T07:07:41-05:00
scope: content/packs/creative/skills/specialty-art-critique/SKILL.md
summary: Creative library umbrella: inventory, shared library and lessons log per category, iterate each to owner-satisfied

## Owner request (2026-12-06, in the kit coordinator session)

Inventory all the creative work agents have generated across the owner's repos: image generation, music production, Blender, video, rigging and the rest. Centralize what is reusable into a library per category that every agent can use and build on, so that projects that overlap don't regenerate everything from scratch. Then improve each category one at a time until the owner is satisfied with its output: gather the right tools and skills for an agent, and have it improve iteratively while it builds up the library.

## Plan (umbrella; one slice record per category, filed as each starts)

1. Inventory (analyst research, read-only): in progress.
2. A shared library design: location, metadata per asset (prompt, model, seed, tool version, licence, source project), the binary store (git LFS or a folder plus a git-tracked catalog), and how an agent finds and reuses an asset.
3. A lessons log per category that agents append to after each creative task. A reviewed change promotes lessons into skill text, which stays owner-edited on the hub.
4. One category at a time: a loop of tools, then the skill, then generate, critique (specialty-art-critique and measurements), log the lesson and add to the library, repeated until the owner says satisfied. The owner picks the first category.

## Done when

- Each category the owner chose has a library, a lessons log, and the owner's "satisfied" recorded in its slice.

## Found

Found on no branch (or on a branch since landed); not folded: owner request 2026-12-06 in the kit coordinator session

Found on no branch (or on a branch since landed); not folded: owner request 2026-12-06; moved from the kit store, its work is pack content since the export

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

Blocked on owner (2026-12-09): asked as Q-2643 on the Action Hub by kit

## Owner answer (Action Hub, 2026-12-12T08:41:18-05:00)

Question: Q-2643, Creative library: which category to improve first?
Answer: Concept/critique
Via: tunnel

Blocked on item:KIT-CREATIVE-CRITIQUE (2026-12-13): library iterates each category with the critique loop; starts after KIT-CREATIVE-CRITIQUE lands (parked on owner Q-2673)

Blocked on item:KIT-CREATIVE-EXPORT (2026-12-14): creative library work lives in content/packs/creative, frozen during the pack export (owner Q-2679/Q-2699); the next category (critique of various art forms, Q-2696 note) is KIT-CREATIVE-CRITIQUE-FORMS, also waiting on the export

## Moved

Moved from the kit store (kit KIT-CREATIVE-LIBRARY retired 2026-12-22): its library, lessons and category loops are creative-pack work since the pack export (kit 5dfe3da82c) deleted the kit knowledge/ folder. Category 1 (concept/critique, Q-2643) is KIT-CREATIVE-CRITIQUE-FORMS here. The kit-side STYLE GOAL (1d29947) and art envelope (535e249) rules landed.

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

Blocked on item:KIT-CREATIVE-CRITIQUE-FORMS (2026-12-23): umbrella: the concept category is closed (Q-2696); its next slice, the critique of other art forms, is KIT-CREATIVE-CRITIQUE-FORMS

Blocked on owner (2026-12-23): asked as Q-2829 on the Action Hub by kit

## Owner answer (Action Hub, 2026-12-24T07:07:41-05:00)

Question: Q-2829, Creative library: which kind of art should improve next?
Answer: Other
Note: Creative library should be improved from actual work. For example, all of Griff balls work on 3d modeling, rigging ect. deepslates rendering and soon to be music. The kit doesnt need to handle the improvement itself I want to make sure we continue to pool together anything that we can reuse in future projects
Via: tunnel
Marked for review: a free-text answer, read by a coordinator before anyone pulls the record.
