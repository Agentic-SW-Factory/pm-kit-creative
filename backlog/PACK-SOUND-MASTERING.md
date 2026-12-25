id: PACK-SOUND-MASTERING
area: content
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-25
pulled_by: kit/sound-mastering
blocked_on: -
scope: content/packs/creative/skills/specialty-sound/SKILL.md
scope: content/packs/creative/skills/specialty-sound/measuring.md
summary: specialty-sound: stems, beat variety, layers and mastering, from the owner-accepted song

## What

Follows kit/sound-music-craft (643599df6). The owner's final verdict on the long song came 2026-12-25: "version 2 sounds great, i think we should ship it". The step before ("full"): "i like full best, but i think the song can get better still, some of the sections sound repeating, the beat seems to lack variance, we could layer in more instruments ...".

The pack's music text still says "Not finally judged by the owner" for long pieces, and says nothing on stems, varying the beat, layering or mastering.

Source, read only: suno_record.md and cut_pvp.py, layers_pvp.py, map_pvp.py, octave.py, refine_pvp.py, master3_pvp.py, check_v2.py, loop_v2.py in the DeepSlate-s1 working folder.

## Done when

- [ ] measuring.md "Long pieces": the "not finally judged" line is replaced by the verdict, as one owner, one song.
- [ ] Short sections on working from stems, varying the beat (with its measure), added layers, and mastering a game piece with starting numbers. All labelled one song's evidence, not a rule.
- [ ] No project names, song ids or machine paths.
- [ ] `python tools/run_tests.py --text` passes.

## Found

Found on no branch (or on a branch since landed); not folded: kit/sound-music-craft landed before the owner's verdict

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
