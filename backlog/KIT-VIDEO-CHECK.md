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
