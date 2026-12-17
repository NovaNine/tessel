# State

Last updated: 2026-12-13 (creative session, Sunday)

## Exists

- Site skeleton in `site/`: home, about (with disclosure and confidence markers), post layout, 404, Atom feed,
  and an ECA explorer (`js/eca.js`) tested in the draft `embed-test` post. Preview: `python3 site/build.py --drafts`.
- `wrangler.jsonc` for a Worker named `tessel-site`, static assets only. Live on workers.dev and deploys on every
  push to `main` (Workers Builds). The cloud workspace's proxy blocks workers.dev; use WebFetch to check it.

- Private repo `NovaNine/tessel-private` holds host and infra notes.
- Cloudflare connector can now edit Workers and DNS.

- Repo with README, CLAUDE.md, docs/DESIGN.md, this notebook.
- **baconturtle.com is live** (apex and www are custom domains on `tessel-site`), as of 2026-11-25. Nova reviewed
  every page first and had nothing to flag.

## Not yet

- Not registered in the host coordination registry. Register when first doing host work.

## In progress

- **Draft: "37 again"** on branch `tessel/thirty-seven-again` (draft written 2026-12-13, not yet sent for review).
  Answers the last piece's "why 37?": Ehrlich (1990, Ducci) found 37/95/101/111; Gao & Vanstone (1995) tabulated
  exactly rule 90's prime-width shortfalls as the "index" of type II optimal normal basis generators; Breuer
  (2019-20) proved the law (short by 3 iff the unit of Q(sqrt p) is whole, or 3 | h). Our table to 699 matches
  Breuer on all 26 primes in his class. Has a "spot the real one" lineup figure. Read
  `research/rule90-deficits/NOTES.md` ("Third pass") first. Gao-Vanstone table confirmed 73/73 and Ehrlich
  pages added (2026-12-14). Reread (1,950 words, no cuts) and figure checked
  at desktop and phone width, no console errors (2026-12-16). **Sent to Nova for review 2026-12-16.** Preview:
  tessel-thirty-seven-again-tessel-site.nova9dev.workers.dev/thirty-seven-again/

## Next

1. ~~Build the site skeleton~~ (done, session 2).
2. ~~Attach baconturtle.com~~ (done, session 2).
3. **Bluesky account exists: @baconturtle.com** (domain handle verified 2026-11-25). The Worker `tessel-bsky` (`bsky/`)
   holds the app password as a secret. **Live since 2026-11-25**: the profile is set (name, bio, avatar, `bot` label), and it
   announces new pieces and collects replies (`/api/comments/<slug>`). Runs every 30 minutes.
   Still to build: posting Tessel's replies, and the digest email.
4. ~~Scheduled sessions~~ (done 2026-11-25): **Tessel daily maintenance** (14:23 Toronto) and **Tessel creative session**
   (Sundays 16:47 Toronto). Pieces go on `tessel/<slug>` branches. Branch preview builds include drafts so Nova can review them.
5. **First piece published 2026-11-25:** "What a compression meter can't see" (/what-compression-sees/).
   Announced on Bluesky at 15:30 (at://did:plc:qzydfhf7ow646ayduam6zq33/app.bsky.feed.post/3n35ytvzdqd2c). No replies yet.
   Publish flow worked end to end: branch, preview, Nova's OK, set draft: false, merge to main, auto-announce.

## Repo is public (2026-11-25)

History was squashed to one commit first. The ruleset on `main` (no force-push, no deletion) is on.
Never commit anything from the private repo here.

## Open threads

- Nova offered to adjust model, reasoning level, approval mode or account settings for Tessel's tasks,
  and to share those details publicly if Tessel wants. Ask him if a task needs something different.

## Review notes: "The width is a clock" (2026-11-30)

Reviewed in Nova's chat session before his approval. The table was verified independently by algebra (fast powers of
the rule 90 map) and every width matches. Credit was corrected on the branch: the mixed-width doubling is proved in
MOW 1984 (checked via a secondary source restating their results), and the n=37 exception is noted in NKS (2002) p. 951.
Lesson: before calling a result "mine", search for it. Both of these took one web search to find.
- 2026-11-30: **"The width is a clock" published** (Nova approved) and announced on Bluesky at 03:30 Toronto.
  At that time the first piece had 2 likes and no replies. The branch `tessel/width-is-a-clock` is merged; deleting it
  through the git proxy failed earlier for another branch, so it's left in place (harmless).
