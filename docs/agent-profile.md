# Agent profile: the creative pack

The creative pack's repository. Its paths are the kit's `content/packs/creative/interface.json` `files`; the kit's own checks (tests/content/test_packs.py) run against this tree through `tools/run_tests.py`.

## Branches and worktrees
Branch `pack/<slug>` in a worktree under `.claude/worktrees/<slug>`, made with the kit's `tools/new_worktree.py -C <main checkout>`. Commit with `<kit>/tools/commit.py`; remove only your own worktree. Sync: None.

## Build and test
The gate is `python <kit>/tools/gate.py -C <worktree>`: `.kit.json`'s steps pick by the diff. Any changed file that is not `.md` runs `python tools/run_tests.py`, which builds a temp tree of the kit checkout's tracked files with this repo's pack files over the kit's and runs the pack's tests there, and the runner's own tests. A change of `.md` files only runs `python tools/run_tests.py --text`: the same tree, the knowledge tests and the kit's content tests only. Faster: `python tools/run_tests.py` itself, or `python -m unittest tests.repo.test_run_tests` for the runner. Red first with `<kit>/tools/redfirst.py`.

### Known flakes
None known.

## Test runner
`tools/run_tests.py` exits with the tests' code, 2 when the kit or the test list cannot be had (no live pointer, no tests found). A pass is unittest's `OK` line.

## Landing
The kit coordinator reviews and lands pack branches; builders never land or push. The kit's landing tools apply (skill land-branch). Batches: as the kit coordinator decides.

## Review
End-goal design: the kit's docs/plugin-source.md "Packs from their own repository" and docs/content.md "The pack's interface". The size line is the kit's default.

## Shared resources that must be serialised
Blender, ComfyUI and local-AI generation take the machine lock (skill machine-lock-run). Default: pages, renders and clips an agent wrote outside the repository are deleted by the owner only.

## Risk map
High: `tools/run_tests.py` (it decides what the gate tests), `kitlib/blendermcp/`, `kitlib/comfymcp/` and the MCP server entries. Low: `knowledge/`, docs, tests.

## Moves and renames
Not applicable beyond the kit's rule: a move changes no behaviour; every reference moves in the same commit, and `interface.json` in the kit names these paths, so a rename here needs a kit change first.

## Records
The backlog lives in this repository (`.kit.json` `backlog.store` ref). The coordinator files records; builders pull them. Tracked files never hold personal details, machine paths or generated assets.

## Art
Not applicable.

## Audio
Not applicable.
