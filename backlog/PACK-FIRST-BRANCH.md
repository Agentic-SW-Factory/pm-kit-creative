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
