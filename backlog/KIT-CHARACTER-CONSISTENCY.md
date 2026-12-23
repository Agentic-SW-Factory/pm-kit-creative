id: KIT-CHARACTER-CONSISTENCY
area: content
priority: 4
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/character-consistency
design: c33ff24a47a3665f0c4e80537eb211d05c034b28
blocked_on: -
scope: content/packs/creative/skills/specialty-rigging/SKILL.md
scope: knowledge/asset-generation/BEST_PRACTICES.md
scope: knowledge/asset-generation/lessons
summary: Research one character kept consistent across ComfyUI stills and Blender shots; add on-2s/beat lines to rigging

Owner request 2026-12-14, relayed by project-fuse's coordinator (items 1 and 3: animation, character).

Analyst check (2026-12-14):
- Mocap retarget, keying and filmstrips are already in specialty-rigging "Character route" steps 4-6. A rig shared across skins is rule 8.
- Two pieces are new: stepped "on 2s" timing and keying to beat markers. project-fuse already codes both (anime_lib.py `step_animation`, `add_beat_markers`) and keeps them.
- The kit's knowledge has nothing on keeping one character consistent across ComfyUI stills (no IP-Adapter, no character sheet). The only lead is the `edit` model in MODELS.md.
- The VRM import stays in project-fuse (import_character.py).

Done when:
1. A research spike, with a measured round under the machine lock, settles a repeatable way to keep one character consistent across stills and shots. Its lessons go into knowledge/asset-generation/BEST_PRACTICES.md.
2. specialty-rigging gains at most two lines naming on-2s timing and beat-marker keying as options.

## Found

Found on no branch (or on a branch since landed); not folded: new owner request; no branch covers characters

Original kit scope also named knowledge/asset-generation, which is in this repo too.

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
