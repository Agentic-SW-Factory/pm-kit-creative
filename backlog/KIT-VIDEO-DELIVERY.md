id: KIT-VIDEO-DELIVERY
area: content
priority: 3
priority_by: agent
effort: -
state: pulled
pulled_at: 2026-12-23
pulled_by: pack/video-delivery
design: 8d43de2527cacb1c3b2569754f3900d45cf365fe
blocked_on: -
scope: content/packs/creative
scope: optional/comfy/video_check.py
scope: optional/comfy/video_platforms.json
scope: tests/optional/comfy/test_video_check.py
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
- Table `optional/comfy/video_platforms.json`, beside its reader (as `rubric.json` sits beside `art_score.py`): `{name: {"check": {video_check keys}, "aspect", "caption", "ai_label", "cover", "safe_zone", "source_urls": [], "checked": "YYYY-MM-DD"}}`; names `youtube`, `tiktok`, `reels`, `x`.
- `video_check.py CLIP SPEC.json OUTDIR [--row NAME]`: with `--row`, the spec is `SPEC.json[NAME]["check"]`, then the same unknown-key and type refusal as today. Unknown name, or no `check` object: exit 2, listing the names. Without `--row` nothing changes (the table itself is then refused by its unknown keys). Rejected: a file per platform (four files, and source and date keys would need the refusal loosened).
- One skill `specialty-video-delivery/SKILL.md` (about 40 lines): owner posts (agents never sign in, upload or publish); re-fetch a row from its `source_urls` when `checked` is over 90 days old, and report the difference (the table changes only on a pack branch); encode, then `--row` per platform; captions and post text; AI label; cover and safe zones; what the check does not cover (aspect ratios a platform also accepts, frame-rate ranges, account-tier length limits, caption text). No fetcher, no date code.

### Prepared folder (contract for KIT-POST-ON-APPROVAL; skill text only, no code)
`<folder>/<row name>/`:
- `video.mp4`: passed `--row`.
- `post.json`: `title` (youtube only), `text` (caption or description), `ai_generated` (true or false, always present), `cover_seconds` (tiktok; TikTok takes a frame time, not a cover file).
- `cover.jpg`: youtube (under 2 MiB suits every category) and reels (JPEG, under 8 MB); absent for tiktok and x.
- `captions.srt`: youtube and x, when the video has speech; absent for tiktok and reels.

### Table values (read 2026-12-23)
| row | check | text limits | AI label |
|---|---|---|---|
| youtube (long form) | 1920x1080, h264, 48000, 2 ch, max 43200 s, max 256e9 bytes | title 100, description 5000, tags 500; SRT | disclose realistic altered or AI content, Studio "AI use"; viewer wording not published |
| tiktok | 1080x1920, h264, max 600 s, max 4e9 bytes | 2200 UTF-16 units; subtitle file not published | "Creator labeled as AI-generated" |
| reels | 1080x1920, h264, 3-900 s, max 300e6 bytes | 2200, 30 hashtags, 20 @; subtitle file not published | label "AI Info"; creator rule not published |
| x | h264, 0.5-1200 s, max 512e6 bytes | 280 weighted (more with Premium); SRT up to 1 MB | API field `made_with_ai`; rule and viewer wording not published |

- Sizes: a row checks width and height only where the pack has one delivery target; `x` publishes 1280x720, 720x1280 and 720x720, so it checks none. TikTok publishes only 360-4096 px, so 1080x1920 is the pack's choice (Reels recommends 9:16; 1080x1920 is the pack's choice there too). Byte limits read as decimal, the stricter reading.
- Frame rate and channel ranges have no key shape in the tool: left to the skill.

### Sources
- youtube: support.google.com/youtube/answer/1722171 (encoding), 71673 (length, size; over 15 min needs a verified account), 6375112 (resolutions), 57407 (text), 2734698 (captions), 14328491 (AI), 72431 (thumbnail 3840x2160, min width 640, JPG or PNG, 50 MB), 10059070 (Shorts to 3 min); developers.google.com/youtube/v3/docs/videos, /thumbnails/set.
- tiktok: developers.tiktok.com/doc/content-posting-api-media-requirements, content-posting-api-reference-direct-post; www.tiktok.com/community-guidelines/en/integrity-authenticity.
- reels: developers.facebook.com/docs/instagram-platform/instagram-graph-api/reference/ig-user/media; www.facebook.com/business/ads-guide/update/video/instagram-reels (ads page: safe zone 14% top, 35% bottom, 6% sides); transparency.meta.com/governance/tracking-impact/labeling-ai-content/.
- x: docs.x.com/x-api/media/quickstart/best-practices, media-upload-chunked; docs.x.com/x-api/posts/create-post; docs.x.com/fundamentals/counting-characters.

### Not published or not readable
Cover or safe zone: youtube safe zone, tiktok safe zone (ads page offers a file, no numbers), x cover and safe zone. help.x.com answered 403; help.instagram.com and TikTok's support article returned a title only.

### Tests
`tests/optional/comfy/test_video_check.py`: `--row` picks a row's check; unknown name and unknown key in a row's check refused; every shipped row loads and has its date and sources; one generated 1080x1920 MP4 with stereo 48 kHz passes tiktok, reels and x and fails youtube.

### Kit side (not this branch; needed for a green gate)
`tests/skills/test_skills.py` (`PACKED`, `EXPECTED`, `SPECIALTY_MIN`) must name the new skill: the pack gate fails `test_set_is_complete` without it, and the listing fails other pack branches until this lands, so the two land back to back. Docs: `content/skills/coordinator-dispatch/creative.md` and `roster.md`, `docs/content.md` table and skill count, `docs/shipping.md` list. None is owner-only.

### Size
About +150 net lines in the pack (tool 15, table 55, skill 40, tests 40); about +10 in the kit. No overlap with pack/critique-forms or pack/skin-gaps. Scope dropped: none.

## Files

- optional/comfy/video_check.py
- optional/comfy/video_platforms.json
- content/packs/creative/skills/specialty-video-delivery/SKILL.md
- tests/optional/comfy/test_video_check.py

## Found

Found on no branch (or on a branch since landed); not folded: new owner request; no branch covers delivery

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
