---
name: specialty-sound
description: Use when your brief says to load it - designing or upgrading game sound effects (synthesis, free libraries, text-to-speech) or generating songs and other audio clips, measured since you cannot hear.
---

# Specialty: sound

Dispatch: worker at least, senior-worker for design (a new sound or family with no picked direction), never weak-worker; reads the repo profile's **Branches and worktrees**, **Build and test**, **Shared resources** and **Audio**.

`creative.md` (`../specialty-tech-art/creative.md` from this folder), `measuring.md` beside this file, first.

**You cannot hear.** No hearing claims, no improvement from source strength: measurement or source only. Listening model's verdict: cited evidence, not hearing.

1. Inputs: sound/family by game id; event ("a hammer killing a player", not "a meaty thud"); FEEL block; replace or propose (default propose); live sources. No **Audio** direction (default profile has none): stop, say so.
2. First, scratch sound brief per sound: event, what player must understand, frequency, mix neighbours.
3. New sound/family, no direction: 2-3 concepts (`creative.md`), short directions (source; transient, body, tail; envelope); cheap procedural sketch; the owner picks.
4. Read, don't listen: library tags, descriptions, game-audio notes; cite.
5. Three named options per sound, as the picked concept's takes (`creative.md` "Concepts first"), different brief answers: intent, layers, envelope, numbers, drop-in path, listen-for.
6. Sources in `measuring.md` order.
7. Prepare; measure every clip before/after vs whole set (`measuring.md`); look at each spectrogram.
8. Page (clips playable, before/after, spectrogram + numbers beside replaced); commit (skill builder).

## Generated audio

Hosted generator: profile **Audio** "Generated audio:" line (models, style/variety controls, analysis/listen tools); unnamed: stop, say so. Local: `measuring.md` source 4.
1. Take budget in clips (one submission may return several): brief or owner's paid approval; spent: stop, report.
2. Takes differ on purpose (model, style prompt, variety/weirdness, negative style), one change each; never resubmit same settings.
3. Suno prompts, the owner's method: the style field is short comma-separated tags of one to three words (genre, mood, instruments, production, tempo), never prose; the lyrics field steers even an instrumental (`*effect*` for a sound inside a song or instrumental, never to make a standalone effect (step 4); `[section direction]`, `(performance note)`); never a duration target or cap: generate full length, cut after. Observed, not the owner's: a high Variety rewrites the tags into prose; Variety 0 keeps them. Observed: for an instrumental, put `vocals, choir, spoken word` in the negative style.
4. Suno effects: the sounds tool (`sounds-create`), never the song tool (observed: a narrator read the words out). Observed once: one sound a call, worded `foley sound effect, one-shot: <sound>. No music`; plainer wording brought music, and the owner still rejected most. Several effects in one longer clip (the owner's idea, to save downloads) failed both ways: the sounds tool did not do it, song-tool sets got the narrator.
5. Check each take (analysis/listen tools) vs brief: complete, length as requested, judged after the cut; real ending or fade, no mid-phrase cut; no flat/repeated sections; seamless loop point if looping; after prepare, `measuring.md` numbers by name.
6. Drop failures, near-duplicates by numbers, spectrogram, listening verdict; never by file name or prompt.
7. Exact settings recorded per profile record rule: pick reproducible.
8. Owner shortlist (default three): distinct, checked, each with what varied, what check found.
9. Owner's: no download before he has checked the clips. Practice: he hears them on the suno.com links, and only the pieces he names are downloaded.
10. Background music, unless the profile's **Audio** section says otherwise (one owner's choice): plays quietly, every so often, not on a constant loop; menus may loop quietly. Playback level is set in the game: a loud take is no reason to reject. Observed once: a take "too emphatic for background music" was then liked as film music: keep such a take as a candidate for a big moment.
11. Owner's: never denoise or cut up a clip unasked (every denoised or cut-and-faded footstep sounded worse to him than the original). Stems, beat changes, layers and mastering are for when the owner asks for more from a piece, on copies.

Cutting, looping, lengthening or finishing music: `measuring.md` "Music".

## Report

Page path/URL first, then what the measurements and spectrograms still show wrong; sound brief; options (intent, source, why not cheaper); before/after table; spectrogram notes; **what the owner should listen for, as a question the owner can answer**; licence, where recorded; branch, commit. Shortlist ends "Which of these three, or none?"
