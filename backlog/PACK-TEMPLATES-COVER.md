id: PACK-TEMPLATES-COVER
area: tools
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/gate-tidy
design: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
blocked_on: -
scope: tools/run_tests.py
summary: Pack gate: run the kit's test_templates over the overlaid tree (its Art and Audio check now skips in the kit)

## Found

The code review of the kit's content/creative-export branch (tip c54d8998ae, the kit stops carrying the pack) found that the kit's tests/templates/test_templates.py now skips its Art and Audio section check when the pack is external. tools/run_tests.py `KIT_MODULES` (line 20) runs only test_packs, test_skill_commands and test_skills over the overlaid tree, so no gate covers that check now. It is a pack-repo change, so it cannot fold onto the kit branch.

Found on no branch (or on a branch since landed); not folded: pack-repo change found in the kit's content/creative-export review

## Done when

- tools/run_tests.py `KIT_MODULES` includes `tests.templates.test_templates`, and the pack gate runs it over the overlaid tree.
- The Art and Audio check is not skipped there, shown red and green (the skip is a silent `continue`, so output cannot show it): `tools/run_tests.py --text` passes; with every "Audio" mention removed from the pack's skills for the run, `test_agent_sections_are_named_by_the_agents` fails on `Audio`; then the skills are restored.

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
