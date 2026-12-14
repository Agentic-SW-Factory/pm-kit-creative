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
- `main(argv)`: `--kit` (a kit checkout), default `default_kit()`; returns the unittest exit code. Exit 2 with a message when no kit is found.
- `default_kit()`: reads the live pointer plugin-live.json (Windows %LOCALAPPDATA%/pm-kit; Linux ~/.local/share/pm-kit), puts its `path` (an export folder, which holds kitlib) on sys.path, and takes `kitlib.pluginsource.layout.export_checkout(path)` (the marker's `checkout`). Only the pointer's location is restated (about 6 lines): the pointer exists so a reader with no kitlib finds it, and kitlib cannot be imported before its folder is known. Inferred: Linux path from layout.LINUX_EXPORT; untested here.
- `pack_paths`: reused, not copied: `kitlib.pluginsource.export.pack_paths('creative', oids, data)` fed the kit's two files (the interface, hosts.json) read from the kit checkout's working tree.
- `build_tree(kit, pack, dest)`: copies the kit's `git ls-files` into dest, deletes what lies on the pack paths (the export's overlay replaces, so a file the pack dropped is gone too), copies the pack's own `git ls-files` on those paths, then `git init` and `git add -A` in dest (tests that ask git need a repo).
- Runs `python -m unittest` with cwd dest on: tests.blendermcp tests.comfymcp tests.optional.comfy tests.knowledge tests.content.test_packs tests.skills tests.content.test_skill_commands. Temp tree removed after.
- Error path: a kit checkout without the interface -> exit 2 with the RefreshError text, no tree built.

### Test
tests/repo/test_run_tests.py (+ __init__.py), run from this repo: `python -m unittest tests.repo.test_run_tests`. A throwaway kit (git repo with hosts.json, the creative interface.json, and a pack path file `optional/comfy/a.py` = "kit") and a throwaway pack worktree (same path = "pack", plus an extra file; the kit's copy of a path the pack lacks must vanish): build_tree gives dest where a.py reads "pack". One behaviour, red first: absent without build_tree.

### Docs and instructions
- AGENTS.md: the pack repo's rules, from the kit template (templates/common/AGENTS.md), trimmed to this repo: what it is, run_tests.py as the build/test, the git workflow, owner-locked paths, the pack-only files. CLAUDE.md: `@AGENTS.md`.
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
