# Sound: sources, searching, preparing, measuring, music

The specialty-sound skill's reference file.

## Sources, in order

Go down only when the step above genuinely cannot, and say why.

1. **Procedural** - tune the project's synthesis or write a script. Free, instant, deterministic,
   no licence or attribution. Best for tones, hums, blips, whooshes, loops.
2. **Free-licence library** - real-world material synthesis cannot reach: impacts, crowd,
   footsteps. Prefer public domain over attribution-required. Record every import where the
   project records them, whatever the licence.
3. **Text to speech** - only for the lines the profile's **Audio** section allows it.
4. **Local music generation** - only for what the profile's **Audio** section allows it. ACE-Step
   via `python <kit>/optional/comfy/comfy_gen.py music` (MIT;
   `<kit>/knowledge/asset-generation/MODELS.md`). It re-runs itself under the machine lock
   (kind local-ai): a kit lock wrapper, run directly (skill machine-lock-run), with no lock of
   your own around it. Short runs while exploring; ask for `[Instrumental]`. `check` fails: start
   and install nothing, say so. Record every session, failures included, where the profile's
   **Audio** section says: tags, seconds, seed, what you measured, the owner's verdict once you
   have it.

## Searching a library

- Two or three words per query: terms are ANDed, so a long query returns nothing.
- Filter licence and duration in the same query: a game one-shot is a second or two, and long
  field recordings otherwise drown the results.
- Sort by rating; take several candidates; measure all before choosing. Pick on numbers and
  spectrogram; the owner hears the shortlist.
- Preview files usually suffice for a short effect and need no authorisation beyond the API key.
  Full-quality originals may need an interactive login only the owner can do: try preview first,
  say if it falls short.

## Preparing a clip

Prepare each clip the way the profile's **Audio** section says, with the project's tool if it has
one, and print what changed: a step that silently altered a clip looks identical to one that did
nothing.

## Measuring

Every clip, before and after: duration, peak, average level, clipped samples, DC offset, first and
last sample, trailing silence, largest jump between neighbouring samples.

- **First and last sample at zero**, or the clip clicks. The most common defect.
- **Read the largest jump against what the sound should do.** A tone's own slope is
  `2*pi*f/rate` times its amplitude, so a bright note legitimately reads high; far above that,
  landing mid-sustain rather than on an attack, is a real discontinuity.
- **Compare against the set, not nothing.** Dump every existing sound and put the new one beside
  them: fine alone and 10 dB louder than its neighbours is a defect, and only the comparison shows
  it.
- **Look at the spectrogram:** a click is a vertical stripe; a truncated tail a hard edge; all
  hiss a wash with no structure.

## Music: cutting, looping, lengthening

Work on copies; the downloads stay untouched. Cut only what the owner asked for (`SKILL.md`
"Generated audio").

### Shortening

- Owner's: keep a build-up AND its drop. A cut that removed the drop was rejected at once.

### Bar grid and joins

Measured. One game loop made with steps 1, 2 (first method), 3 and 4: the owner said "this sounds good"
(observed once).

1. Grid: bar length from the tempo (`4*60/bpm` in 4/4); beat position from where loudness rises,
   folded at the beat period.
2. Loop point (which bar can jump back to which): spectrum features at the 16 steps of each bar,
   mean removed, each bar normalised, cosine similarity between all bars. For choosing the parts of a long piece
   instead: per-bar level, low/mid/high band levels, strongest pitch classes.
3. Join bar line to bar line: 20 ms equal-power blend ending about 12 ms before the beat. Nudge each
   entry a few tens of ms until its drum onsets line up with those at the exit.
4. Check every join:
   - drum onsets against the grid;
   - largest sample step at the join against that of the ordinary drum hits just before it;
   - level of the 4 s before against the 4 s after.

### Loop marks

Observed once: one game file can carry marks instead of being cut into several: loop from and to,
bar length, where the ending starts. The game jumps back from "from" to "to", and on leaving, goes
to the ending at the next bar line, with the same blend. Rebuild the approved cut from the shipped
file by its marks and compare; never trim the file afterwards without moving the marks.

### Long pieces

One owner, one song, after the finishing steps below: "version 2 sounds great, i think we should
ship it".

- Observed once: extending an extension does not get long. Suno ended the song at a little over
  3 minutes, so later links came back 26 to 46 s.
- Observed once: what worked is several different continuations from the SAME point of the original
  (`audio-extensions-create`, same `continue_at`, new section directions), joined locally at bar
  lines without their endings, one ending kept.
- Measured: check each part's key. One continuation slid down a semitone after 30 s; it went last,
  so nothing has to jump back up.
- Observed once: to replace an unwanted stretch, extend from the bar line where it begins, with the
  unwanted mood in the negative style. Check every take: one still had the mood.

### Finishing a piece

One song's evidence, not a rule. The owner asked for more: repeating sections, little beat variety.

- **Stems:** split the source on Suno (costs credits; observed once: nothing against the download
  limit for a downloaded song). Observed once: stems line up with the mix to the sample. Change a
  part by subtracting its stem from the mix and adding the new one, never by summing stems: five
  stems left a remainder.
- **Beat variety:** move whole drum bars between sections at the level that was there, reorder the
  eighths inside a bar, silence drums and bass for a beat before a climax. Measured: bars whose drum
  level over 16ths correlates above .93 with one of the two before fell from 44% to 19% (with the
  added drums below).
- **Layers:** the song's own strings and brass doubled an octave down; added drums, no pattern two
  bars running; hits at turning points. In climaxes the added parts sat 5 to 8 dB under the song.
- **Master**, in this order (loud action piece, not background music; playback level is still set
  in the game):
  1. EQ: roll off below 30 Hz; +2 dB at 55 Hz, -2 at 300, +2 at 2.5 kHz, +3 at 9-16 kHz.
  2. Punch in three bands (split 120 Hz and 2.5 kHz): boost attacks 0.45, 0.35, 0.3 dB per dB.
     Low band mono, high band width 1.15.
  3. Parallel saturation 20%, room reverb 0.05.
  4. Expansion: 0.5 dB per dB from the median level, held to -3/+1.5 dB.
  5. Gain and limiter at 192 kHz to -12.5 LUFS (ceiling -1.5 dB; measured true peak -1.4).
- Compare versions at equal loudness. On the finished file, check clicks against the previous
  version and measure the loop and ending joins again.
