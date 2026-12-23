id: KIT-POST-ON-APPROVAL
area: content
priority: 3
priority_by: agent
effort: -
state: blocked
blocked_on: condition
until: condition record:project-manager:KIT-POST-ON-APPROVAL closed
scope: content/packs/creative
summary: Post a prepared video to a platform only on the owner's hub approval click; agents never hold the credentials

Owner 2026-12-14: "can the posting to the platform be automated with my stamp of approval?"

This changes the standing Lights Come On rule that agents never sign in, upload or publish. It touches credentials and accounts, so its design needs owner decisions on the points below.

Shape:
- KIT-VIDEO-DELIVERY prepares a folder for each platform: the file, cover, caption and AI label.
- The hub shows it as one approval card per post.
- The owner's approve click makes the hub, not an agent, post it through the platform's official API.
- Tokens live in the owner's credential store, out of every agent's reach.
- Posts start private or as drafts where the platform allows it.

To check with the platforms' own docs (unverified):
- YouTube Data API: upload quota, and private uploads until the app is verified.
- TikTok Content Posting API: needs an app audit before public posts.
- Instagram Graph API: needs a business or creator account linked to a Facebook Page.
- X API: posting media may need a paid tier.

Depends on: KIT-VIDEO-DELIVERY.

## Found

Found on no branch (or on a branch since landed); not folded: new owner request; no branch covers posting

Waits on kit record: the hub side of this work (kitlib/hubsite, original scope) stays in the kit repo.
The record's blocker KIT-VIDEO-DELIVERY moved with it to this store.

Found on no branch (or on a branch since landed); not folded: moved from the kit store after KIT-CREATIVE-EXPORT landed (5dfe3da82c)

## Why this is here

Recorded by `backlog.py add`. Unprioritised on purpose: prioritising it is a separate act by somebody not mid-discovery.

Blocked on condition (2026-12-23): the pack half of the same owner request; hub question Q-2833, bound to the kit record, decides whether anything is built
