id: CREATIVE-COMFY-COLORS-INPUT
area: optional
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/colors-input
design: f54b16a3a172816935b2ea54360d0e3912b334f2
blocked_on: -
scope: optional/comfy/comfy_api.py
scope: tests/optional/comfy/test_comfy_api.py
summary: comfy_api.py never sends a required COLORS input (BuildJsonPromptIdeogram color_palette, 4 templates)

Found by the code review of pack/krea2-mtp (CREATIVE-COMFY-KREA2-MTP), by reading and an in-memory conversion; not run against a server.

`_widget` in optional/comfy/comfy_api.py lists the input types that have a saved value. `COLORS` is not among them, so BuildJsonPromptIdeogram's required `color_palette` is dropped from the converted graph in 4 installed templates, for example image_ming_image_01_design_image_edit. The server is expected to reject a graph missing a required input.

## Done when

- Converting image_ming_image_01_design_image_edit sends `color_palette` with its saved value, and the values after it do not shift (unit test in tests/optional/comfy/test_comfy_api.py).
- A comparison over all installed templates shows no other change.

## Found

Found on pack/krea2-mtp; not folded: a different input type, the same before that branch, whose record is the shifted dynamic-combo values

Scope overlaps the work of pack/krea2-mtp when filed:
  optional/comfy/comfy_api.py vs optional/comfy/comfy_api.py (changed on pack/krea2-mtp)
  tests/optional/comfy/test_comfy_api.py vs tests/optional/comfy/test_comfy_api.py (changed on pack/krea2-mtp)
  optional/comfy/comfy_api.py vs optional/comfy/comfy_api.py (scope of CREATIVE-COMFY-KREA2-MTP, pulled by pack/krea2-mtp)
  tests/optional/comfy/test_comfy_api.py vs tests/optional/comfy/test_comfy_api.py (scope of CREATIVE-COMFY-KREA2-MTP, pulled by pack/krea2-mtp)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
