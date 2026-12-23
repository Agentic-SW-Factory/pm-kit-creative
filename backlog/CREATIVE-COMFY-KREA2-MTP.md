id: CREATIVE-COMFY-KREA2-MTP
area: optional
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/krea2-mtp
design_base: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
design_by: a8e8ac80e486edc1a
design_sha: 6823e9b150ed5ceca807dfef99bae8268605aa75903c5305753de99c9db574e5
blocked_on: -
scope: optional/comfy/comfy_api.py
scope: tests/optional/comfy/test_comfy_api.py
summary: comfy_gen.py image --model krea2 rejected: TextGenerate node 30:16 gets mtp True, not an allowed value

## Found

Observed 2026-12-22 by a GriffBall senior-worker; relayed by griffball-coordinator-a1. On the installed ComfyUI, `comfy_gen.py image --model krea2` is rejected: node 30:16 (TextGenerate) is sent `mtp: True`, which is not among the node's allowed values [auto, off, 2-5, tree...]. The worker used `--model zimage` instead, so nothing is blocked.

Where: optional/comfy/comfy_gen.py:1117 loads the server's template `image_krea2_turbo_t2i` and converts it with comfy_api.to_api (optional/comfy/comfy_api.py:222). That maps a UI template's widget values onto the node's current widget inputs by position. Cause, checked at design: the template's node 16 saves 12 values and no `mtp` at all. The conversion skips the optional `presence_penalty` sub-widget, so use_default_template's `True` is written into `mtp`.

Not folded: found in use; the kit copy of optional/comfy is deleted by KIT-CREATIVE-EXPORT, so this repo's copy is the live one.

Found on no branch (or on a branch since landed); not folded: found in use by a GriffBall worker; no branch touches it

## Done when

- `comfy_gen.py image --model krea2` queues and runs on the installed ComfyUI (a live run, or a test with the current object_info for TextGenerate).
- A unit test in this repo pins the TextGenerate conversion: presence_penalty, thinking and use_default_template take their saved values; no mtp is sent when the template has none; a saved mtp value, where a template has one, lands in mtp.

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

### Cause

`_widget_values` (comfy_api.py) reads only the `required` sub-widgets of a dynamic combo's chosen option. TextGenerate's `sampling_mode` "on" option has `presence_penalty` as an optional sub-widget (ComfyUI comfy_extras/nodes_textgen.py). It is skipped, so every later saved value lands one input early. The krea2 template saves 12 values ending `0 (seed), 0 (presence_penalty), true (thinking), true (use_default_template)`. Current code gives `thinking: 0`, `use_default_template: True`, `mtp: True`. Reproduced by running `_widget_values` on those values with a spec written from the node source.

### Change

After the chosen option's required sub-inputs, also map its optional sub-inputs that are widgets. Required then optional is the order the installed templates' saved values show (and the node source's comment says), not a proven frontend rule. The top-level "is this spec a widget" test moves into a small helper used for both, so an optional socket sub-input takes no value. Required sub-inputs stay as they are. About +8 net lines.

No override and no allowed-value check: a value check would hide the error in `mtp` and leave `thinking` wrong. No runtime check for old saves without `presence_penalty`: no installed template has one.

Excluded: recursion into a dynamic combo nested inside a sub-widget (SaveVideo `format` > `codec`, nodes_video.py; the logic node at nodes_logic.py:262 nests one too). No installed template saves a value for that depth.

Errors: none new. A template saved with fewer values stops at the end of the list, as now.

### Reach

TextGenerate and TextGenerateLTX2Prompt saves (the non-V2 ones): 34 of 37 send a boolean as `mtp` today, and 2 more silently set `use_default_template` to False. Saved lists of 9, 11, 12 and 13 values all line up under the new order.

SaveVideo (294 nodes) also has dynamic combos. Its top-level `codec` set to h264 has an optional `encoding` sub-widget, so 4-value saves may now send `codec.encoding`. It is part of the build-time comparison: all installed templates converted with old and new code against the live object_info, every difference read, and no output may get worse.

### Tests

New tests/optional/comfy/test_comfy_api.py with a TextGenerate object_info and value lists built by hand (not copied from a template), with distinct values as real saves have (seed 1234, presence_penalty 1.5), so swapping the two fails.

- 12-value list: presence_penalty, thinking and use_default_template take their saved values, no `mtp` is sent, and every saved value is consumed. Red today.
- 13-value list: the same, and the saved `mtp` lands in `mtp`; every saved value is consumed.
- An optional socket sub-input in the spec takes no value.

### Done check

The comparison under Reach, then one `comfy_gen.py image --model krea2` under the machine lock; the image stays in the scratch folder. The machine was full at design time and ComfyUI was off, so the design is from the installed node source and templates. Never commit optional/comfy/__pycache__.

## Files

- optional/comfy/comfy_api.py
- tests/optional/comfy/test_comfy_api.py
