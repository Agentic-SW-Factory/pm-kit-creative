id: PACK-CACHE-BUILD-OUTPUT
area: .kit.json
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-24
pulled_by: pack/cache-build-output
blocked_on: -
scope: .kit.json
summary: Landed pack worktrees are kept because Python caches are not named as build output

## Failure

The landing of pack/gate-tidy (2c77f97, 2026-12-24) kept its worktree and branch: `worktree ... has ignored files that are not build output (2): tests/repo/__pycache__/; tools/__pycache__/`. Now that `.gitignore` ignores Python caches, every pack worktree whose tests ran is kept after landing. The kit's own `.kit.json` names `__pycache__` as build output; the pack's does not.

## Done when

- The pack's `.kit.json` has `"worktree_remove": {"build_output": ["__pycache__"]}` (owner approval; the hub commits it).
- `worktree_remove.py` removes the landed gate-tidy and library-pooling worktrees without a refusal.

## Found

Found on no branch (or on a branch since landed); not folded: pack/gate-tidy, where it was found, has landed and is on main

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
