id: CREATIVE-COMFY-KREA2-MTP
area: optional
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/krea2-mtp
design: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
blocked_on: -
scope: optional/comfy/comfy_gen.py
scope: optional/comfy/comfy_api.py
scope: tests/optional/comfy/test_comfy_gen.py
summary: comfy_gen.py image --model krea2 rejected: TextGenerate node 30:16 gets mtp True, not an allowed value

## Found

Observed 2026-12-22 by a GriffBall senior-worker; relayed by griffball-coordinator-a1. On the installed ComfyUI, `comfy_gen.py image --model krea2` is rejected: node 30:16 (TextGenerate) is sent `mtp: True`, which is not among the node's allowed values [auto, off, 2-5, tree...]. The worker used `--model zimage` instead, so nothing is blocked.

Where: optional/comfy/comfy_gen.py:1117 loads the server's template `image_krea2_turbo_t2i` and converts it with comfy_api.to_api (optional/comfy/comfy_api.py:222). That maps a UI template's widget values onto the node's current widget inputs by position (_widget_inputs, comfy_api.py:88). Inference, not checked: the TextGenerate node changed `mtp` from a boolean to a combo after the template was saved, so the template's old boolean value lands in the new combo. The fix is either an override for that input or a mapping that checks each value against its widget's spec.

Not folded: found in use; the kit copy of optional/comfy is deleted by KIT-CREATIVE-EXPORT, so this repo's copy is the live one.

Found on no branch (or on a branch since landed); not folded: found in use by a GriffBall worker; no branch touches it

## Done when

- `comfy_gen.py image --model krea2` queues and runs on the installed ComfyUI (a live run, or a test with the current object_info for TextGenerate).
- A unit test in this repo pins the TextGenerate `mtp` conversion: the template's old value becomes a value the node accepts.

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

### Cause (the inference in Found is wrong)

`_widget_values` (comfy_api.py) reads only the `required` sub-widgets of a dynamic combo's chosen option. TextGenerate's `sampling_mode` "on" option has `presence_penalty` as an optional sub-widget (ComfyUI comfy_extras/nodes_textgen.py). It is skipped, so every later saved value lands one input early. The krea2 template saves 12 values ending `0 (seed), 0 (presence_penalty), true (thinking), true (use_default_template)` and has no `mtp` value at all. Current code gives `thinking: 0`, `use_default_template: True`, `mtp: True`. Reproduced by running `_widget_values` on the template's values with a spec written from the node source.

### Change

After the chosen option's required sub-inputs, also map its optional sub-inputs that are widgets, in that order (the node source: optional widgets follow required ones). The top-level "is this spec a widget" test moves into a small helper used for both, so an optional socket sub-input takes no value. Required sub-inputs stay as they are. About +8 net lines.

No override and no allowed-value check: `mtp` then has no saved value, is not sent, and the server's default "auto" applies. A value check would hide the error in `mtp` and leave `thinking` wrong.

Errors: none new. A template saved with fewer values stops at the end of the list, as now.

### Reach

Every template with a TextGenerate or TextGenerateLTX2Prompt node (about 35 of the 668 installed); saved value lists of 9, 11, 12 and 13 all line up under the new order. comfy_gen's own krea2 is among them. Other nodes with optional dynamic-combo sub-widgets change the same way; which ones is checked at build time by converting all installed templates with old and new code against the live object_info and reading every difference.

### Tests

One test in test_comfy_gen.py: a TextGenerate object_info and the krea2 saved values give `presence_penalty 0, thinking True, use_default_template True` and no `mtp` (red today: `mtp True`). An optional socket sub-input in the same spec takes no value.

### Done check

Live object_info comparison above, then one `comfy_gen.py image --model krea2` under the machine lock; the image stays in the scratch folder. The machine was full at design time and ComfyUI was off, so the design is from the installed node source and templates.

## Files

- optional/comfy/comfy_api.py
- tests/optional/comfy/test_comfy_gen.py
