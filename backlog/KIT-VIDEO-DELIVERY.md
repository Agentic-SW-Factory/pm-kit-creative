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

## Found

Found on no branch (or on a branch since landed); not folded: new owner request; no branch covers delivery

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.
