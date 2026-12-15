# PM kit creative pack

The creative pack of the PM kit (blender and comfy MCP servers, `optional/comfy` tools, the asset-generation knowledge, their tests), kept in its own repository; the kit's export lays these files over its tree on the pack's `pack_paths` (the kit's docs/plugin-source.md "Packs from their own repository"). `CLAUDE.md` imports this file.

- The pack holds only the paths the kit's `content/packs/creative/interface.json` lists. Anything else in the kit is read-only here: the kit's rules, tools and checks are not edited from this repository.
- Python standard library only. Windows and Linux.
- Tests: `python tools/run_tests.py` (a temp tree of the kit checkout with this repo laid over it, then the pack's tests); `python -m unittest tests.repo.test_run_tests` for the runner itself. Tests are unittest, in `tests/<pkg>/`.
- Work on a branch in a worktree under `.claude/worktrees/<slug>`, never in the main checkout. The kit coordinator reviews and lands pack branches; the gate is `python <kit>/tools/gate.py -C <worktree>`.
- The agent profile for worker agents is `docs/agent-profile.md`; each host's own-folder stub (`.claude/agent-profile.md`, `.codex/agent-profile.md`) points to it.
- The kit header's rules bind every agent here.
