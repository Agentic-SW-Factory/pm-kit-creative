id: PACK-KNOWLEDGE-TEST-IMPORT
area: tests
priority: 3
priority_by: agent
effort: -
state: open
blocked_on: -
scope: tests/knowledge/test_knowledge.py
session: kit-coordinator-a2
summary: tests/knowledge/test_knowledge.py imports tests.shipped, which does not exist: the knowledge test never runs

Observed (PACK-REWRITE builder, on pack/rewrite from main b09dcf5951): `python -m unittest tests.knowledge.test_knowledge` fails with `ModuleNotFoundError: No module named 'tests.shipped'`. test_knowledge.py:3 runs `from tests.shipped import ROOT, violations`, and no tests/shipped exists in the repo. So the knowledge/ doc checks never run.

Done when: the import resolves (restore the helper or point at its real home), and the test runs and passes on main.

## Found

Found on pack/rewrite; not folded: The fault is on main and predates the rewrite; the fix is outside its scope (tests/)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
