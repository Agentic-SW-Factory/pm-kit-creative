id: CODEX-SERVER-DOCSTRINGS
area: hosts
priority: -
priority_by: -
effort: -
state: pulled
pulled_at: 2026-12-22
pulled_by: pack/codex-art-docs
design: a379b2e393cd5a0652fa4f01e15df354e77d9c40
blocked_on: -
scope: hosts/codex/shell/mcp/blender_server.py
scope: hosts/codex/shell/mcp/comfy_server.py
preempt: folds onto pack/codex-art-docs, the branch that found it
preempt_by: pack/codex-art-docs
preempt_at: 2026-12-22
displaced: KIT-VIDEO-CHECK rank 1 priority 3
displaced: CREATIVE-COMFY-KREA2-MTP rank 3 priority 3
displaced: PACK-TEXT-ONLY-GATE rank 9 priority 4
summary: blender_server.py and comfy_server.py docstrings still say Codex refuses every art tool call

## Found

Found on pack/codex-art-docs; not folded: docs-only branch with no pulled record: the design-first guard refuses source writes there; comment text only

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
