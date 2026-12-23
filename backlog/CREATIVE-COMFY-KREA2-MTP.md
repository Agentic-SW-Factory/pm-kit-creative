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
