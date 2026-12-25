id: PACK-SOUND-MUSIC-CRAFT
area: content
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-25
pulled_by: kit/sound-music-craft
blocked_on: -
scope: content/packs/creative/skills/specialty-sound
summary: Update specialty-sound with the music and Suno craft learned from real work

## What

Owner request, 2026-12-25 (relayed by deepslate-standby-a2): "I want to use a lot of the work we are doing now to update the creative pack's music instructions."

specialty-sound says how to prompt Suno and check a take, but not how to make effects with it, build a long piece, cut and loop music, or mark a loop. Its lyrics-field form `*effect*` for a sound effect led to a narrator reading the words out when used through the song tool.

Source: suno_record.md and the cut scripts in the DeepSlate-s1 working folder (read only).

## Done when

- [ ] SKILL.md "Generated audio": effects go through Suno's sounds tool, not the song tool; negative style for unwanted voices; links heard first, downloads only for pieces the owner names; music for games calm by default; no denoising or cutting a clip unasked. The old `*effect*` wording no longer contradicts this.
- [ ] A music section or file beside measuring.md: finding the bar grid, joining bar to bar, the checks at a join, keeping a build-up with its drop, loop marks in one file, long pieces from several continuations of one point, the key check per part, replacing an unwanted stretch.
- [ ] Each rule says whether it is the owner's word, measured, or observed once. Long pieces are marked as not finally judged.
- [ ] Nothing on mastering or added synthesised instruments (the owner has not heard them). No project names, song ids or machine paths.
- [ ] `python tools/run_tests.py --text` passes.

## Found

Found on no branch (or on a branch since landed); not folded: owner request; no branch in flight covers it

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
