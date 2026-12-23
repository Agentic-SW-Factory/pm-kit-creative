id: KIT-VIDEO-CHECK
area: content
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/video-check
design: a6fd1eb758570ac57a9a74ce7c9e51b4a6e41804
blocked_on: -
scope: optional/comfy/video_check.py
scope: tests/optional/comfy/test_video_check.py
scope: knowledge/asset-generation/README.md
summary: Video check tool: ffprobe spec check plus timed frame strip and sheet, for the creative pack

Owner request 2026-12-14, relayed by project-fuse's coordinator: extend the creative pack to "create a collection of assets and make animated videos for youtube" (item 2, edit/assembly).

Analyst check (2026-12-14):
- The kit has no ffmpeg or ffprobe use anywhere. ffmpeg and ffprobe are on PATH on this machine.
- project-fuse's assemble.py is built around that repo's own short.json, so it stays in project-fuse.
- verify_mp4.py and encode.py in lights-come-on run inside Blender (bpy and aud).

Done when: a stdlib tool in the creative pack (beside comfy compare_sheet.py) takes an MP4 and reports length, size, fps, audio rate and channels, and codec through ffprobe. It passes or fails each one against a spec row, and writes a frame strip and a contact sheet at fixed times. It is tested on a small generated clip. Encode settings go in the tool's header, not in a skill.

This is the shared base of KIT-VIDEO-DELIVERY and the video slice of KIT-CREATIVE-CRITIQUE-FORMS. Sequence pack paths against KIT-CREATIVE-EXPORT, which moves the pack.

## Found

Found on no branch (or on a branch since landed); not folded: new owner request; no branch covers video

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

## Design

### Home
`optional/comfy/video_check.py`, beside compare_sheet.py (already covered by the kit's interface.json, as are its test and the knowledge README; no kit change). Section: docs/content.md "The pack's interface".

### Reuse
- Contact sheet: `compare_sheet.load` / `render` / `out_refusal` (one HTML page, each frame labelled with time and frame number). No new layout code.
- Frame picking: `render_glb.frame_samples(0, total - 1, 8)`. render_glb's sheet composer itself needs bpy, so it is not reused.
- Out folder rule: `blender_run.out_refusal` (inside a git checkout, as art_score and the filmstrip).

### Command
`python video_check.py CLIP.mp4 SPEC.json OUTDIR`

SPEC.json is one row object; every key optional, a key left out is reported and not checked, an unknown key refuses (a typo never passes silently): `min_seconds`, `max_seconds`, `width`, `height`, `fps` (within 0.01), `audio_rate`, `audio_channels`, `video_codec`, `audio_codec`. KIT-VIDEO-DELIVERY keeps its table as JSON and adds row selection and its extra keys when it builds.

### Output
One line per value: `PASS|FAIL|INFO name value (want ...)`. Then in OUTDIR: `strip.png` (up to 8 frames in one row, left to right, scaled to 360 px high), `first.png`, `middle.png`, `last.png` (full size), `tile_NN.png`, `sheet.html`. Frames are written whether the clip passes or fails. Exit 0 all pass, 1 any FAIL, 2 refused.

### Fixed times
8 frames at even fractions of the clip from first to last frame, picked by frame number (`ffprobe -count_packets`), so a time is never past the end; a clip under 8 frames gives each frame once.

### Failure paths (exit 2, one line)
ffmpeg or ffprobe not on PATH; unreadable file, no video stream or ffmpeg error; bad spec; OUTDIR refused. No audio track is not an error: audio values read `none` and FAIL only if the row names an audio key.

### Header
The encode command for a deliverable MP4: libx264, yuv420p, crf 18, AAC 192k 48 kHz stereo, +faststart.

### Tests
Pure: saved ffprobe JSON in the test (all pass; each mismatch fails; no audio; unknown key; missing tool is exit 2). Real, skipped with a reason without ffmpeg: a 2 s generated clip (strip width, full-size frames, exit 0 and 1) and a 3-frame silent clip.

### Deletes
None. About 160 tool lines, 110 test lines, 2 README lines.

## Files
- optional/comfy/video_check.py
- tests/optional/comfy/test_video_check.py
- knowledge/asset-generation/README.md
