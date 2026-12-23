id: KIT-VIDEO-DELIVERY
area: content
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/video-delivery
design_base: 8d43de2527cacb1c3b2569754f3900d45cf365fe
design_by: aec7901aa094f9a72
design_sha: ba6f68b76055cda2ab5a73320b719fecdc3909509153628501ffcc785d7476b5
blocked_on: -
scope: optional/comfy/video_check.py
scope: optional/comfy/video_platforms.json
scope: content/packs/creative/skills/specialty-video-delivery/SKILL.md
scope: tests/optional/comfy/test_video_check.py
scope: knowledge/asset-generation/README.md
summary: Delivery skill: owner-posts rule, per-platform spec table (YouTube, TikTok, Reels, X), captions, AI label


Owner request 2026-12-14, relayed by project-fuse's coordinator (item 5):
- The pack should prepare videos for YouTube "and other social media platforms".
- The platforms named are YouTube, TikTok, Instagram Reels and X ("those 3 are probably sufficient for now").
- Standing rule (Lights Come On): agents never sign in, upload or publish. The owner posts.

Analyst shape (2026-12-14):
- One generic delivery skill plus a JSON table of platforms. No skill per platform.
- The skill covers the owner-posts rule, the spec check, captions and text, each platform's AI-content label and thumbnail safe zones.
- Each table row holds aspect, max length, max size, codec, caption format, AI-label wording, source_url and a checked date. A row older than a set age is re-fetched before use, since specs and label rules drift.
- KIT-VIDEO-CHECK reads the table and reports pass or fail for each platform.
- Repo content stays in project-fuse: thumbnail.py, the *-upload.txt files and channel/.

Done when: the skill and a four-row table ship, each row sourced from the platform's own published page with its date. KIT-VIDEO-CHECK passes or fails a sample MP4 against each row.

Depends on: KIT-VIDEO-CHECK.

## Design

### Parts
- Table `optional/comfy/video_platforms.json`, beside its reader (as `rubric.json` sits beside `art_score.py`): `{name: {"check": {video_check keys}, "note", "aspect", "caption", "ai_label", "cover", "safe_zone", "source_urls": [], "checked": "YYYY-MM-DD"}}`; names `youtube`, `tiktok`, `reels`, `x`. `note` says which `check` keys are the pack's targets, which limits are API-only and which depend on the account.
- `video_check.py CLIP SPEC.json OUTDIR [--row NAME]`: with `--row`, the spec is `SPEC.json[NAME]["check"]`, then the same unknown-key and type refusal as today. Unknown name, or no `check` object: exit 2, listing the names. Without `--row` nothing changes. Rejected: a file per platform (source and date keys would need the refusal loosened).
- The docstring's encode line gains `-movflags +faststart+negative_cts_offsets -use_editlist 0` (in place of `-movflags +faststart`): YouTube and Reels ask for no edit lists.
- One skill `specialty-video-delivery/SKILL.md` (about 45 lines). `Dispatch:` worker at least, never weak-worker. It covers: the owner posts (agents never sign in, upload or publish); re-fetch a row from its `source_urls` when `checked` is over 90 days old and report the difference (the table changes only on a pack branch); encode, then `--row` per platform; captions and post text; AI label; cover and safe zones; YouTube long form is 16:9, a Short (up to 3 min) is the vertical cut; a landscape X clip fails the `x` row, which is for the vertical cut; what the check leaves unchecked (aspect, frame-rate and channel ranges, account-tier limits, text). No fetcher, date code or upload code.

### Prepared folder (contract for KIT-POST-ON-APPROVAL; skill text only)
`<folder>` is in a data root the brief names (a session can write only to its worktrees, agent temp and data roots, and temp may be cleared before the owner posts), kept until the owner posts; none named: ask. The check's OUTDIR is another folder (git-ignored, inside a checkout, as the tool requires). `<folder>/<row name>/`:
- `video.mp4`: passed `--row`.
- `post.json`: `title` and `tags` (youtube only), `text` (caption or description), `ai_generated` (always present: true = needs disclosure under this platform's rule; where the rule was not on the pages read, apply TikTok's), `cover_seconds` (tiktok only, which takes a frame time).
- `cover.jpg`: youtube (under 2 MiB suits every category) and reels (JPEG, under 8 MB).
- `captions.srt`: youtube and x, when the video has speech.

The skill's report shows the owner each `title`, `text` and `tags` as plain unescaped text, ready to paste.

### Table values (read 2026-12-23)
| row | check | text limits | AI label |
|---|---|---|---|
| youtube | h264, 48000, 2 ch (pack targets), max 43200 s, max 256e9 bytes; no width or height | title 100, description 5000, tags 500; SRT | disclose realistic altered or AI content, Studio "AI use"; viewer wording not on the pages read |
| tiktok | 1080x1920 (pack's choice), h264, max 600 s, max 4e9 bytes | 2200 UTF-16 units; subtitle file not on the pages read | creators must label AI-generated or significantly edited content showing realistic-looking scenes or people; label "Creator labeled as AI-generated"; API `is_aigc` |
| reels | 1080x1920 (pack's choice), h264, 3-900 s, max 300e6 bytes | 2200, 30 hashtags, 20 @; subtitle file not on the pages read | label "AI Info"; API `is_ai_generated`; creator rule not on the pages read |
| x | 720x1280 (pack target, the vertical cut scaled), h264, 0.5-1200 s, max 512e6 bytes | 280 weighted (more with Premium); SRT up to 1 MB | API `made_with_ai`; rule and viewer wording not on the pages read |

Notes per row:
- youtube: over 15 min needs a verified account. Codec, rate and channels are the pack's targets. 4K, 1440p and vertical pass; 16:9 is in the skill text.
- tiktok: 600 s and 4e9 bytes are API values; every account gets 3 min, only some 5 or 10. 1080x1920 is the pack's choice (published range 360-4096 px).
- reels: 300e6 bytes and 900 s are API values; the ads guide says 4 GB (and up to 15 min). 1080x1920 is the pack's choice (9:16 recommended, width up to 1920).
- x: 1200 s and 512e6 bytes are non-Premium (Premium: 6 h, 16 GB). X's best-practices page recommends 720x1280 but also states dimensions between 32x32 and 1280x1024, Premium 1080p; the row takes the recommended size and the note records the conflict.
- Byte limits are read as decimal, the stricter reading.

### Sources
- youtube: support.google.com/youtube/answer/1722171 (encoding, "No Edit Lists"), 71673 (length, size), 6375112 (resolutions), 57407 (text), 2734698 (captions), 14328491 (AI), 72431 (thumbnail 3840x2160, min width 640, JPG or PNG, 50 MB), 10059070 (Shorts); developers.google.com/youtube/v3/docs/videos, /thumbnails/set.
- tiktok: developers.tiktok.com/doc/content-posting-api-media-requirements, content-posting-api-reference-direct-post; www.tiktok.com/community-guidelines/en/integrity-authenticity.
- reels: developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media ("no edit lists"); www.facebook.com/business/ads-guide/update/video/instagram-reels (ads page: 4 GB; safe zone 14% top, 35% bottom, 6% sides); transparency.meta.com/governance/tracking-impact/labeling-ai-content/.
- x: docs.x.com/x-api/media/quickstart/best-practices, media-upload-chunked; docs.x.com/x-api/posts/create-post; docs.x.com/fundamentals/counting-characters.

Not on the pages read: youtube safe zone, tiktok safe-zone numbers, x cover and safe zone. help.x.com answered 403; help.instagram.com and TikTok's support article returned a title only.

### Edit lists (measured, ffmpeg 9.1, 4 s 30 fps H.264 and AAC)
| flags | elst boxes | video start | duration |
|---|---|---|---|
| `+faststart` (today) | 2 | 0 | 4.000 |
| `+faststart -use_editlist 0` | 0 | 0.067 | 4.067 |
| `+faststart+negative_cts_offsets -use_editlist 0` | 0 | 0 | 4.021 |

The third is chosen; its cost is the AAC priming (21 ms) left at the start of the audio.

### Tests
`tests/optional/comfy/test_video_check.py`: `--row` picks a row's check; unknown name and unknown key in a row's check refused; every shipped row loads with note, date and sources; one generated sample (1080x1920, 4 s, h264, stereo 48 kHz) passes youtube, tiktok and reels and fails `x`, and its FAIL lines are exactly `width` and `height`.

### Dependency and size
Depends on the kit's skill-set test accepting a new pack skill (the coordinator changes it first, on its own). Kit docs that list the pack's skills are a kit follow-up. About +160 net lines (tool 17, table 60, skill 45, tests 40). `knowledge/asset-generation/README.md` is left out (pack/skin-gaps holds it); no overlap with pack/critique-forms or pack/skin-gaps.

## Files

- `optional/comfy/video_check.py`
- `optional/comfy/video_platforms.json`
- `content/packs/creative/skills/specialty-video-delivery/SKILL.md`
- `tests/optional/comfy/test_video_check.py`

## Found

Found on no branch (or on a branch since landed); not folded: new owner request; no branch covers delivery

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
