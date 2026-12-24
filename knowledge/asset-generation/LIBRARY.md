# Creative library

One folder for the whole machine, so overlapping projects reuse an asset or a lesson instead of
generating it again. It grows from the projects' own work. `<library>` is the `add-only`
`guard.data_roots` entry in the repo's `.kit.json` whose `why` names the creative library, or the
folder the brief names. A repo can write it only with that entry, which is an owner change; reading
needs nothing.

## Layout

```
<library>/<category>/<name>.<ext>        the asset
<library>/<category>/<name>.<ext>.json   its entry
<library>/lessons/<category>/<YYYYMMDD>-<slug>.md
```

Categories: `concept`, `image`, `sound` (music and sound), `3d`, `rigging`, `techart`, `video`;
lessons also have `critique`. The folders are made once by the owner. **Never mkdir there**: the
root is add-only (new files only, never an overwrite or a delete), and a new category is an owner
to-do. `<name>` is `<slug>-<YYYYMMDD>`; a clash is refused, so pick another.

## Code

A reusable script, shader or piece of rendering code is pooled like an asset. Pool what another
project could use; code tied to one game (its rules, names or scene layout) stays in its repo.

- Category: `techart` for shaders and rendering code; a script that makes assets goes with what it
  makes (`3d`, `rigging`, `sound`, `image`, `video`; music is `sound`).
- Copy the file itself in as `<name>.<ext>` beside its entry: a path into the source repo is not
  enough. Code in several files is one file and entry each; each `summary` names the others.
- Its entry also has `source_path` (the file's path in `source_repo`) and `source_commit` (the full
  hash of a commit holding the copied content). `model` is `none` for hand-written code.

## An entry

A new `.json` file, never a straight `cp -n` of comfy_gen's sidecar: start from the sidecar (or
write the same flat keys by hand for a Blender, synth or Suno asset), set `file` to the library
name, and add what the tool cannot know.
- Required: `file`, `category`, `summary` (one line, the words a search will use), `tool`,
  `model` (a script's path, or `none`), `licence`, `source_repo`, `generated` (date).
  Code also needs `source_path` and `source_commit` (Code, above).
- `licence` is MODELS.md's value. `CHECK: see knowledge base` and any free text are written `unknown`.
- An attribution-required asset (CC BY, Suno and the like) also needs `author`, `source_url` and
  `attribution` (the text to ship). A Suno clip puts its id in `clip_id`.
- `reference_only: true` when the model is under MODELS.md "Reference-only models". The library
  never says an asset may ship: each repo's asset policy decides.
- When known: `prompt`, `seed`, `settings`.
- `scores` when the asset was critiqued: the critic's verdict (`PASS` or `ITERATE`) and, if the
  builder ran `art_score.py`, the `axes` block of its result.

## Search, reuse, add

- Search: Grep your words in `<library>/<category>/*.json`; read `<library>/lessons/<category>/`
  first: dated session records of what a tool or model did on one run. The rules for making a kind
  of art are the tree in `lessons/INDEX.md` beside this file, never the library.
- Reuse: `cp -n` the asset into the repo's own asset folder and write the repo's ATTRIBUTIONS row
  from the entry (with author, source_url and attribution when present). Code goes where the repo
  keeps code.
- Add: `cp -n` the asset into `<library>/<category>/`, then write its entry (above) as a new
  `.json` beside it.
- Improve: the old pair stays. Add the better file under the same slug with the new date, with its
  own entry whose `summary` says what changed and names the file it replaces. When a search finds
  several dates of one slug, take the newest.
- A file of about 130 bytes that starts `version https://git-lfs` is an unfetched git-lfs pointer, not
  the asset: ask the owner for `git lfs pull`.

## Lessons

One file per session record. Body: README rule 5's keyword line; promotion per README rule 5.

A repo with the data root uses the library, not `docs/ops/assets.md`. Only a repo without the root
writes the same line there, and copies those lines across when it gets the root. Work in a folder
that is not a kit repo ("Lights come on", the Project Fuse media folder) keeps its output and a lesson
file in that folder; the owner's seeding pass, run from a repo that has the root, catalogues both.
