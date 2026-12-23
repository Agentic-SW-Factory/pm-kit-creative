id: PACK-TEXT-ONLY-GATE
area: .kit.json
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/gate-tidy
design_base: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
design_by: af8668b52b993b71e
design_sha: 7756824e20aa58b539406ff4f56e47a4169d3734d5b3699442d60516c2b6ced3
blocked_on: -
scope: .gitignore
scope: .kit.json
scope: docs/agent-profile.md
scope: tests/repo/test_run_tests.py
scope: tools/run_tests.py
summary: Pack gate: a branch changing only skill or instruction text runs the light text checks, not the full pack suite

## Owner direction (2026-12-18, typed to griffball-coordinator-a2, relayed to kit)

"the worktree path is fine assuming the changes get worked right away and are fast, i dont want to run a slew of tests on instruction changes only"

## Observed

The pack's gate section (pack/first-branch at b09dcf5951, .kit.json "gate") has two steps, both `always: true`: `pack-tests` (tools/run_tests.py: the kit overlay, then every pack test package: blendermcp, comfymcp, optional/comfy, knowledge, plus the kit's content tests) and `repo-tests`. So a branch changing only skill or instruction text (.md) runs the whole pack suite.

## Wanted

A pm-kit-creative branch whose diff is only skill or instruction text (.md under the pack's skill and doc paths) gates on the light text checks only (caps, links: the kit content modules run_tests.py already names in KIT_MODULES), not the MCP and generation suites. Any other file in the diff: the full pack gate as today. Text-only branches are landed as soon as reviewed (coordinator practice; no queue change needed).

## Notes

- .kit.json is an owner path in the pack: the gate change goes through a hub approval.
- Use the kit gate's diff selection if it covers this (docs/gate-run.md, `--find gate`) before adding a selector in run_tests.py.
- Starts after the owner's one push of pack/first-branch (kit record KIT-GATE-SECTION-BOOTSTRAP, owner to-do T-825); not folded into that branch, whose reviewed and gated tip the owner is pushing as is.
- Done when: a .md-only pack branch's gate runs only the text checks (shown in its gate log), and a branch touching a .py still runs the full pack suite.

## Found

Found on no branch (or on a branch since landed); not folded: owner direction relayed by GriffBall; the first branch's reviewed tip is pushed as is

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

Covers PACK-TEXT-ONLY-GATE, PACK-TEMPLATES-COVER and PACK-GITIGNORE-PYCACHE on one branch.

Home: the gate's own step selection (kit docs/gate-run.md "Steps", "Selection"): `globs`, `exclude`, `skip_if_selected`. No selector in run_tests.py. Not `docs_only`: it never covers a strict path, and the kit's strict list holds `content/packs/**`, so a skill-text branch would still run the full gate.

Commits: the hub approval carries `.kit.json` and `docs/agent-profile.md` only; the other three files go in an ordinary commit.

### Parts
- `.kit.json` (owner path, by hub approval): `pack-tests` and `repo-tests` change from `always` to `globs ["*"]`, `exclude ["*.md"]`: any changed path that is not `.md` selects both. New step `text-tests`: `always`, `skip_if_selected ["pack-tests"]`, runs `tools/run_tests.py --text`. A full or daily run is the same two steps as today.
- `tools/run_tests.py`: `KIT_MODULES` gains `tests.templates.test_templates` (both modes). `--text` runs the target `knowledge` and `KIT_MODULES` only. The module-list loop moves out of `main` into one function, `test_list(find, text)`: in, a finder (target to its modules) and the mode; out, the module names; `Refused` (exit 2) for a target with no modules, as now. No flag: the full list. The docstring's usage line names `--text` beside `--kit`.
- `docs/agent-profile.md` (owner path, same hub approval): "Build and test" says which steps a `.md`-only change and any other change run. `AGENTS.md`, `CLAUDE.md` and the profiles count as text.
- `.gitignore`: `__pycache__/` and `*.pyc`. It also keeps an untracked cache file from selecting the full gate on a text branch.

### Tests
tests/repo/test_run_tests.py, one new class on `test_list` with a stub finder: text mode is knowledge plus every kit module, the default is every target plus every kit module, an empty target is refused.

### Proof after the commit
This branch's own gate never runs `text-tests` (its diff holds `.kit.json` and `.py` files), so it is shown apart, against the branch tip as base:
1. With only a `.md` edit in the tree, `gate.py -C <worktree> --base <branch tip> --plan` names `text-tests` alone, then one real run without `--plan` whose log shows `text-tests` alone and passing.
2. With a `.py` edit in the tree, the same `--plan` names `pack-tests` and `repo-tests` and not `text-tests`.
3. Both edits are reverted and the tree is clean before the branch's own gate.

### Red and green for PACK-TEMPLATES-COVER
The kit test skips the Art and Audio check by a silent `continue`, so a run's output cannot show it. Green: `tools/run_tests.py --text` passes. Red: every "Audio" mention removed from the pack's skills for the run, the same command fails in `test_agent_sections_are_named_by_the_agents` on `Audio`; then the skills are restored.

### Deletes
Nothing.

## Files

- .gitignore
- .kit.json
- docs/agent-profile.md
- tests/repo/test_run_tests.py
- tools/run_tests.py
