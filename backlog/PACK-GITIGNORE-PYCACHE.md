id: PACK-GITIGNORE-PYCACHE
area: .gitignore
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/gate-tidy
design: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
blocked_on: -
scope: .gitignore
summary: Pack repo has no .gitignore: test runs leave __pycache__ and .pyc untracked in pack worktrees

## Found

Reported by griffball-coordinator-a1 (a pack-enabled coordinator), relayed through the kit coordinator, 2026-12-22. Python test runs in a pack worktree leave untracked `__pycache__/` folders and `.pyc` files. Two things followed: the kit's design-first check treated them as source writes (fixed kit-side in KIT-PACK-BRANCH-FINISH), and the gate sees a dirty tree. The pm-kit-creative repo has no `.gitignore`, so the caches also show in `git status` and can be committed by accident. The kit design reviewer of kit/pack-branch-finish (ac52e444343fd13dc) recommended filing this as pack work.

Found on no branch (or on a branch since landed); not folded: pack repo work; the kit-side fix is KIT-PACK-BRANCH-FINISH

## Done when

- The pm-kit-creative repo has a `.gitignore` that ignores `__pycache__/` and `*.pyc`.
- `git status` in a pack worktree after a test run shows no cache files.

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
