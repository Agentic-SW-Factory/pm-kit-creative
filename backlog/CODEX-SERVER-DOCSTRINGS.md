id: CODEX-SERVER-DOCSTRINGS
area: hosts
priority: -
priority_by: -
effort: -
state: pulled
pulled_at: 2026-12-22
pulled_by: pack/codex-art-docs
design_base: a379b2e393cd5a0652fa4f01e15df354e77d9c40
design_by: a04447dce73cfbdda
design_sha: f7776ed426cfeaff81b000691e6b669bb1aa586520144aa810169f7f1105ef5a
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

Found on pack/codex-art-docs, and fixed there: the kit's Codex art route (kit commit 89247df8) opens the blender and comfy servers to a Codex topic session, but the module docstrings of both Codex server entries still say the guard refuses every call for now.

## Design

Comment text only; no code, name or behaviour changes.

- `blender_server.py` docstring: replace "Codex's guard ... refuses every call of the blender_* tools for now ..., so a Codex session can list them but not use them" with "Codex's guard (hosts/codex/adapter/policy.py) opens the blender_* tools to a topic session only and refuses them to every other marked session (docs/blender-mcp.md "Known limits")."
- `comfy_server.py` docstring: the same sentence for comfy_*, pointing to the same section, which holds the rule for both servers.
- Home: the two entries' own docstrings; the rule itself stays in docs/blender-mcp.md. Risk: low. Net lines: about 0. Tests: none added or changed; tests/blendermcp/test_server.py and tests/comfymcp/test_server.py run the entries as processes and stay green.

## Files

- hosts/codex/shell/mcp/blender_server.py
- hosts/codex/shell/mcp/comfy_server.py

## Done when

- Neither docstring says Codex refuses every call (grep "for now" in both files finds nothing).
- Both name the topic session and point to docs/blender-mcp.md "Known limits".

## Why this is here

A reader of either entry is told art tools cannot be used on Codex, which is false.
