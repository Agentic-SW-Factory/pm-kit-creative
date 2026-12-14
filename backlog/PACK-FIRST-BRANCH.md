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
scope: tests/repo/__init__.py
scope: tests/repo/test_run_tests.py
scope: knowledge/asset-generation/LIBRARY.md
summary: Pack repo first branch: run_tests.py over the kit, repo instructions, profile, .kit.json gate

Design: kit record KIT-CREATIVE-EXPORT, ## Design item 6 (store Z:/GitHub/project-manager). Owner go: Q-2699 ("Go, assets too"); the kit coordinator reviews and lands pack landings (Q-2679).

Done when:
- tools/run_tests.py (stdlib, about 80 lines) builds a temp tree of the kit checkout's tracked files with this repo's pack files laid over on the kit's pack_paths, and runs the pack test modules; its own test shows a pack file shadows the kit's copy.
- The LIBRARY.md git-lfs pointer line exists.
- Owner-only, drafted in scratch and sent to the owner as one approval (not built on this branch): AGENTS.md, CLAUDE.md, docs/agent-profile.md, .claude/agent-profile.md and .codex/agent-profile.md (pointer stubs, else the profile is dead), .kit.json (gate step = run_tests.py, daily_full on).
- The branch lands with the pack gate green.

## Found

Found on no branch (or on a branch since landed); not folded: design item 6 of kit record KIT-CREATIVE-EXPORT; first work in this repo

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

Home: tools/run_tests.py (a pack-repo tool; kit design: KIT-CREATIVE-EXPORT item 6; docs/plugin-source.md "Packs from their own repository").

### run_tests.py
- `main(argv)`: `--kit` (a kit checkout); `default_kit()` is called only when `--kit` is absent (no argparse default). Returns the child's exit code. Exit 2 with a message when: no kit, a bad pointer, `export_checkout` returns None, or `pack_paths` raises RefreshError.
- `default_kit()` copies docs/plugin-source.md's pointer snippet: plugin-live.json (LOCALAPPDATA, else ~/.local/share, under pm-kit), utf-8-sig; `path` trusted only when `<path>/.pm-kit-export` exists, else exit 2, never a fallback.
- Which kitlib main uses: main imports `layout` and `export` lazily from the live export (on sys.path to call `layout.export_checkout(path)`), so the export's kitlib is in sys.modules and stays the one for `pack_paths`; with `--kit`, the kit checkout is put on sys.path instead. Fine: main only reads the interface. The tests run in a child (`sys.executable -m unittest <modules>`, cwd dest, no PYTHONPATH), so dest's kitlib, with the pack's kitlib/blendermcp and comfymcp, is the one tested. A comment says so.
- `main` computes the paths with `export.pack_paths('creative', oids, data)` (comment: oids {path: oid}, data {oid: (type, bytes)}), fed the kit's interface.json and hosts.json.
- `build_tree(kit, pack, dest, paths)`: copies the kit's `git ls-files` (skipping tracked files missing on disk, as for the pack), deletes what lies on `paths` (replace, not merge), copies the pack's files on `paths` from `ls-files --cached --others --exclude-standard`, skipping missing files and __pycache__; then `git init -q` in dest (no add), since RealTree's tree_files runs `git ls-files -co` there. A one-line local copy of `export._on` (comment cites it). Not `export.export`. Kit files under hosts/<h>/shell/packs/creative/ stay. Noted in a comment: the tree is the checkout's working tree, not pushed main, and the export's symlink and submodule filtering is not reproduced.
- Modules: `modules(dest)` expands each target (tests/blendermcp, comfymcp, optional/comfy, knowledge, skills: every test*.py under it as a dotted name, as kitlib/tooldeps/selftree.py `_walk_modules` does; tests.content.test_packs and tests.content.test_skill_commands as they are). A bare `unittest tests.blendermcp` loads only the package `__init__` and runs zero tests with exit 0, so packages are never passed bare.
- Child: `python -m unittest <modules>`, cwd dest; main returns its exit code; dest removed after.

### Test
tests/repo/test_run_tests.py (+ __init__.py), `python -m unittest tests.repo.test_run_tests`, kitlib-free, throwaway kit and pack repos, a literal paths tuple, hermetic temp LOCALAPPDATA/HOME for main. It runs as the .kit.json's second gate step (repo-tests). Cases: pack file shadows the kit's; kit copy of a path the pack dropped vanishes (red: merge); packs/creative root keeps the kit's; pack file off the paths not copied; untracked unignored copied; gitignored untracked not copied; tracked file deleted from disk skipped (pack and kit); `git ls-files -co` in dest lists a copied pack file (red without git init); missing pointer -> exit 2; pointer with no .pm-kit-export -> exit 2; exit-code propagation (a throwaway dest with a trivial failing module: non-zero child gives non-zero main; a passing one gives 0); coverage: every test*.py under this repo's tests/ (minus tests/repo) is named by `modules` (red when a package is passed bare).

### Docs
knowledge/asset-generation/LIBRARY.md: one line under "Search, reuse, add": a file of about 130 bytes starting `version https://git-lfs` is an unfetched LFS pointer; ask the owner for `git lfs pull`. The owner-only drafts (see Done when) are written to the scratch folder, not the branch.

## Files
- tools/run_tests.py
- tests/repo/__init__.py
- tests/repo/test_run_tests.py
- knowledge/asset-generation/LIBRARY.md
