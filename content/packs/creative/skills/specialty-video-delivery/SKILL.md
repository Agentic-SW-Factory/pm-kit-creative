---
name: specialty-video-delivery
description: Use when your brief says to load it - preparing a finished video for YouTube, TikTok, Instagram Reels or X, as a folder per platform that the owner posts.
---

# Specialty: video delivery

Dispatch: worker at least, never weak-worker; reads the repo profile's **Branches and worktrees**, **Build and test**, **Shared resources** and **Art**.

**The owner posts.** Never sign in, upload or publish, on any platform or through any API or tool.

The platform table: `<kit>/optional/comfy/video_platforms.json`, rows `youtube`, `tiktok`, `reels`, `x`; each row's `note` says which limits are the pack's own targets, API values or account-dependent.

1. Inputs: the video, the platforms, the post's words or the facts to write them from, `<folder>`. `<folder>` is in a data root the brief names (you can write only to your worktrees, agent temp and data roots, and temp may be cleared before the owner posts). None named: ask.
2. A row whose `checked` is over 90 days old: re-read its `source_urls` first and report each difference. The table changes only on a pack branch.
3. Encode with the line in `<kit>/optional/comfy/video_check.py`'s header (no edit lists, both streams from 0). YouTube long form is 16:9; a Short (up to 3 min) is the vertical cut. TikTok and Reels take the vertical cut; X takes it scaled to 720x1280. A silent clip fails `youtube` on the pack's audio targets: add a silent track (second input `-f lavfi -i anullsrc=r=48000:cl=stereo`, plus `-shortest`) and say so in the report.
4. Check each file: `python <kit>/optional/comfy/video_check.py <folder>/<row>/video.mp4 <kit>/optional/comfy/video_platforms.json <outdir> --row <row>`. `<outdir>` is a git-ignored folder inside a checkout, never `<folder>`. Read the frames. A landscape X clip fails the `x` row, which is for the vertical cut: report it as that.
5. The check leaves to you: aspect ratios, frame rate, bitrate and channel ranges (each row's `note`), account-tier length limits, the text. The encode line keeps the source's frame rate: outside a row's range, set the number in place of `source_fps`. Its `-crf 18` and `-b:a 192k` can exceed a row's bitrate: for `reels` use `-b:a 128k` and add `-maxrate 25M -bufsize 25M`.
6. Text: each row's `caption` limits. Cover and safe zones: each row's `cover` and `safe_zone`; keep text and logos inside them.
7. AI label: each row's `ai_label`.

## Prepared folder

`<folder>/<row>/`, one per platform:

- `video.mp4`: passed `--row <row>`.
- `post.json`: `text` (caption or description); `ai_generated`, always present (true: needs disclosure under this platform's rule; where the row's rule was not on the pages read, apply TikTok's); youtube also `title` and `tags`; tiktok also `cover_seconds`.
- `cover.jpg`: youtube (under 2 MiB suits every category) and reels.
- `captions.srt`: youtube and x, when the video has speech.

## Report

Folder path first, then each platform's check result and what the frames show wrong; then each `title`, `text` and `tags` as plain unescaped text, ready to paste; which to mark as AI and why; rows re-read and what differed.
