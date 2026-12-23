id: CREATIVE-COMFY-COLORS-INPUT
area: optional
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/colors-input
design_base: f54b16a3a172816935b2ea54360d0e3912b334f2
design_by: a2ed9e39a25dc6546
design_sha: f76f7b708557dd1eebe7212d792d0d8906b84e91db4ad6d6c95b0f439e1a64c8
blocked_on: -
scope: optional/comfy/comfy_api.py
scope: tests/optional/comfy/test_comfy_api.py
summary: comfy_api.py never sends a required COLORS input (BuildJsonPromptIdeogram color_palette, 4 templates)

Found by the code review of pack/krea2-mtp (CREATIVE-COMFY-KREA2-MTP), by reading and an in-memory conversion; not run against a server.

`_widget` in optional/comfy/comfy_api.py lists the input types that have a saved value. `COLORS` is not among them, so BuildJsonPromptIdeogram's required `color_palette` is dropped from the converted graph in 4 installed templates, for example image_ming_image_01_design_image_edit. The server is expected to reject a graph missing a required input.

Also observed: 17 installed local LTX templates (for example video_ltx2_3_i2v) convert with LTXVEmptyLatentAudio `batch_size` 25 where the saved value is 1, because the `FLOAT,INT` input `frame_rate` is not treated as a widget.

## Done when

- Converting image_ming_image_01_design_image_edit sends `color_palette` with its saved value, and the values after it do not shift (unit test in tests/optional/comfy/test_comfy_api.py).
- A comparison over all installed templates shows no template's value changes outside these inputs: the `COLORS`, `CURVE`, `BOUNDING_BOX`, `BOUNDING_BOXES`, `VIDEO_EDIT`, `compositor` and `widgetType` inputs, the list values now wrapped, and the values after them that had shifted.

## Found

Found on pack/krea2-mtp; not folded: a different input type, the same before that branch, whose record is the shifted dynamic-combo values

Scope overlaps the work of pack/krea2-mtp when filed:
  optional/comfy/comfy_api.py vs optional/comfy/comfy_api.py (changed on pack/krea2-mtp)
  tests/optional/comfy/test_comfy_api.py vs tests/optional/comfy/test_comfy_api.py (changed on pack/krea2-mtp)
  optional/comfy/comfy_api.py vs optional/comfy/comfy_api.py (scope of CREATIVE-COMFY-KREA2-MTP, pulled by pack/krea2-mtp)
  tests/optional/comfy/test_comfy_api.py vs tests/optional/comfy/test_comfy_api.py (scope of CREATIVE-COMFY-KREA2-MTP, pulled by pack/krea2-mtp)

## Design

Findings, from the saved object_info, the 652 installed templates and ComfyUI's execution.py; not run against a server.

- `COLORS` is saved as one widgets_values entry holding the whole list. Only BuildJsonPromptIdeogram `color_palette` (required) uses it: 3 paid templates and 1 local one, image_ming_image_01_design_image_edit. Nothing follows it in that node, so nothing shifts.
- Adding `COLORS` alone does not make that template runnable. Its CreateBoundingBoxes node also drops `editor_state` (required, `BOUNDING_BOXES`), and the server reads a bare list as a link ("bad_linked_input"), so a list value must be sent as `{"__value__": [...]}`.
- Other saved values dropped the same way: `CURVE` (curve), `BOUNDING_BOX` (crop_region), `compositor`, and `FLOAT,INT` (LTXVEmptyLatentAudio frame_rate). The last is the worst: 17 local LTX templates send the saved frame rate as `batch_size` (25 instead of 1), silently. `VIDEO_EDIT` (VideoTrim `trim`, VideoCrop `crop`) is missed for the same reason; no installed template's converted value changes for it.

Cause: `_widgets` already treats an input with a `default` as a widget, but `and not str(typ).isupper()` cancels that for every custom type.

Change, in comfy_api.py only, adding no types:

1. `_widgets`: `is_widget` is `isinstance(typ, list) or typ in (<today's list>) or "default" in opts or "widgetType" in opts`, still with `not forceInput`.
2. `_widget_values`: `take()` wraps a list as `{"__value__": value}` where it stores it, and compares the raw value with the combo key. ComfyUI unwraps it (execution.py:999-1006). Nothing is added for dict saves, `_override` or PrimitiveNode.

Over all templates this newly sends color_palette, editor_state, last_incoming, curve, crop_region, frame_rate and, in one paid template (api_bytedance_seedream_5_0_layer_separation), the required `compositor` as {}; and changes LTXVEmptyLatentAudio batch_size from 25 to the saved 1. The same 2 conversion errors as before. No list value is sent today, so the wrap changes nothing existing.

Left out: `AUDIO_RECORD` (a microphone recording), `IMAGECOMPARE`. By reading only, ImageCompare's required `compare_view` is also unsent (27 local templates), and the templates save an empty list or nothing for it, so there is no value to map; unverified against a server.

Known limits: a custom node with `default` on an uppercase socket and no `forceInput` would be read as a widget; none is installed.

Test: one case in test_comfy_api.py, a node with a `FLOAT,INT` widget (options `"default": 25.0, "widgetType": "FLOAT"`), a `COLORS` widget (`"default": []`) and a later value, written as real specs because `widget()` gives no options: the list arrives wrapped and nothing shifts.

## Files

- `optional/comfy/comfy_api.py`
- `tests/optional/comfy/test_comfy_api.py`
