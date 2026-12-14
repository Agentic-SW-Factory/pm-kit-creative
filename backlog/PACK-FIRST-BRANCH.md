id: PACK-FIRST-BRANCH
area: tools
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-14
pulled_by: pack/first-branch
design: 0155ba8a8a700a08b06182259deb9c5957d99205
blocked_on: -
scope: tools/run_tests.py
scope: AGENTS.md
scope: CLAUDE.md
scope: docs/agent-profile.md
scope: .kit.json
scope: LIBRARY.md
scope: tests/repo
scope: knowledge/asset-generation/LIBRARY.md
summary: Pack repo first branch: run_tests.py over the kit, repo instructions, profile, .kit.json gate

Design: kit record KIT-CREATIVE-EXPORT, ## Design item 6 (store Z:/GitHub/project-manager). Owner go: Q-2699 ("Go, assets too"); the kit coordinator reviews and lands pack landings (Q-2679).

Done when:
- tools/run_tests.py (stdlib, about 80 lines) builds a temp tree of the kit checkout's tracked files with this repo's pack files laid over on the kit's pack_paths, and runs the pack test modules; its own test shows a pack file shadows the kit's copy.
- AGENTS.md, CLAUDE.md, docs/agent-profile.md and the LIBRARY.md git-lfs pointer line exist.
- .kit.json (gate step = run_tests.py, daily_full on) is approved by the owner on the hub.
- The branch lands with the pack gate green.

## Found

Found on no branch (or on a branch since landed); not folded: design item 6 of kit record KIT-CREATIVE-EXPORT; first work in this repo

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

Home: tools/run_tests.py (a pack-repo tool; kit design: KIT-CREATIVE-EXPORT item 6; docs/plugin-source.md "Packs from their own repository").

### run_tests.py
- `main(argv)`: `--kit` (a kit checkout), default `default_kit()`; returns the unittest exit code. Exit 2 with a message when no kit or no interface is found.
- `default_kit()` copies docs/plugin-source.md's sanctioned pointer snippet: plugin-live.json (LOCALAPPDATA, else ~/.local/share, under pm-kit), read with utf-8-sig; `path` is trusted only when `<path>/.pm-kit-export` exists, else fail loudly (exit 2, no guessing). That path goes on sys.path (an export holds kitlib); the kit is `layout.export_checkout(path)` (the marker's `checkout`).
- `main` computes the paths with the kit's `export.pack_paths('creative', oids, data)`, fed the kit checkout's interface.json and hosts.json read from its working tree.
- `build_tree(kit, pack, dest, paths)`: `paths` is the tuple. Copies the kit's `git ls-files` into dest, deletes what lies on `paths` (replace, not merge: a file the pack dropped is gone), then copies the pack's files on `paths` from `git ls-files --cached --others --exclude-standard`, skipping any listed but missing. A commented one-line local copy of `export._on` does the path match. Not `export.export` (it drops the top-level tests/). Kit files under hosts/<h>/shell/packs/creative/ stay (pack_paths already excludes them).
- No git init/add: no test in the 7 modules asks git (checked by grep); add them only if a run shows one needs it.
- Runs `python -m unittest` with cwd dest on tests.blendermcp tests.comfymcp tests.optional.comfy tests.knowledge tests.content.test_packs tests.skills tests.content.test_skill_commands; dest removed after.

### Test
tests/repo/test_run_tests.py (+ __init__.py): `python -m unittest tests.repo.test_run_tests`; no kitlib. Throwaway kit and pack repos, a literal paths tuple. Cases: a pack file shadows the kit's copy; the kit's copy of a path the pack dropped vanishes (red by changing replace to merge); hosts/<h>/shell/packs/creative/ keeps the kit's copy; a pack file off the paths (README.md, tests/repo) is not copied; an untracked, unignored pack file is copied.

### Docs and instructions
- AGENTS.md: the pack repo's rules, from the kit template (templates/common/AGENTS.md), trimmed to this repo: what it is, run_tests.py as the build/test, the git workflow, owner-locked paths, the pack-only files. CLAUDE.md: `@AGENTS.md`.
- No .claude/ or .codex/ folder is tracked here, so no host profile stubs.
- docs/agent-profile.md from agent-profile.TEMPLATE.md, every heading kept; inferences marked "(inferred)" for the owner.
- knowledge/asset-generation/LIBRARY.md (the pack's file; there is no top-level LIBRARY.md): one line under "Search, reuse, add": a file of about 130 bytes starting `version https://git-lfs` is an unfetched LFS pointer; ask the owner for `git lfs pull`, never use it as an asset.

### .kit.json
Owner-only: not written. Proposed in the report: gate steps (run_tests.py; the repo's own test) and daily_full on, keeping the backlog store.

### Not done / questions
- The kit's pointer is the live pack-source only after the kit install (O4); run_tests.py needs nothing else.
- The pack repo has no README.md in this tree (the design names one): not added.

## Files
- tools/run_tests.py
- tests/repo/__init__.py
- tests/repo/test_run_tests.py
- AGENTS.md
- CLAUDE.md
- docs/agent-profile.md
- knowledge/asset-generation/LIBRARY.md
