id: PACK-LINUX-MARKER-DRIFT
area: tests
priority: 3
priority_by: agent
effort: s
state: pulled
pulled_at: 2026-12-19
pulled_by: pack/linux-marker-drift
pulled_session: kit-coordinator-a2
blocked_on: -
scope: tests
session: kit-coordinator-a2
summary: Bring kit commits 7036054fd, 912398d25, 025ca99f1 (Linux test markers) into the pack's 5 test files

After the pack was exported, three kit commits from 2026-12-18 (7036054fd, 912398d25, 025ca99f1: the Linux test markers) changed 5 pack test files under the kit's content/packs/creative paths. The pack repo lacks those changes, so install.md step 7's first check ("the diff is empty") fails. Port the three commits' changes to the matching pack test files; find them with `git -C Z:/GitHub/Agentic-Project_Manager-Kit show --stat <sha>`. Done when the kit-vs-pack diff of those files is empty and the pack's tests pass. This blocks KIT-CREATIVE-EXPORT slice 2 (pre-step P1).

## Found

Found on no branch (or on a branch since landed); not folded: Found in the KIT-CREATIVE-EXPORT design, in the kit repo. The fix belongs in the pack repo.

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
