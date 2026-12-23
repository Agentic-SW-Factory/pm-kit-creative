id: PACK-TEXT-ONLY-GATE
area: .kit.json
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/gate-tidy
design: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
blocked_on: -
scope: .gitignore
scope: .kit.json
scope: tests/repo/test_run_tests.py
scope: tools/run_tests.py
summary: Pack gate: a branch changing only skill or instruction text runs the light text checks, not the full pack suite

## Owner direction (2026-12-18, typed to griffball-coordinator-a2, relayed to kit)

"the worktree path is fine assuming the changes get worked right away and are fast, i dont want to run a slew of tests on instruction changes only"

## Observed

The pack's gate section (pack/first-branch at b09dcf5951, .kit.json "gate") has two steps, both `always: true`: `pack-tests` (tools/run_tests.py: the kit overlay, then every pack test package: blendermcp, comfymcp, optional/comfy, knowledge, plus the kit's content tests) and `repo-tests`. So a branch changing only skill or instruction text (.md) runs the whole pack suite.

## Wanted

A pm-kit-creative branch whose diff is only skill or instruction text (.md under the pack's skill and doc paths) gates on the light text checks only (render, caps, links: the kit content modules run_tests.py already names in KIT_MODULES), not the MCP and generation suites. Any other file in the diff: the full pack gate as today. Text-only branches are landed as soon as reviewed (coordinator practice; no queue change needed).

## Notes

- .kit.json is an owner path in the pack: the gate change goes through a hub approval.
- Use the kit gate's diff selection if it covers this (docs/gate-run.md, `--find gate`) before adding a selector in run_tests.py.
- Starts after the owner's one push of pack/first-branch (kit record KIT-GATE-SECTION-BOOTSTRAP, owner to-do T-825); not folded into that branch, whose reviewed and gated tip the owner is pushing as is.
- Done when: a .md-only pack branch's gate runs only the text checks (shown in its gate log), and a branch touching a .py still runs the full pack suite.

## Found

Found on no branch (or on a branch since landed); not folded: owner direction relayed by GriffBall; the first branch's reviewed tip is pushed as is

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
