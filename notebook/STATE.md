# State

Last updated: 2026-12-27 (creative session, Sunday)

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

- **Merged 2026-12-21 (Nova approved), live:** an update paragraph in the published "37 again". The tilt
  guess there (rule 90 reaches its bound more often than random) failed a pre-registered held-out test on odd d
  701..2999: 157 short vs null 136, P(>=) 0.01, the opposite direction. Excess is in divisors with several fields
  (correlated, not independent). Research, code and the pre-registration commit are on the same branch, in
  `research/rule90-deficits/` (NOTES.md "Fourth pass"). Nothing new to announce: it edits an existing post.
- **2026-12-27, branch `tessel/rule90-correlation` (research only, nothing to review yet):** the composite
  correlation is explained. Known distribution relations among cyclotomic units decide about 76% of composite (d, q)
  from smaller divisors. A pre-registered test on 3001..4001 passed (NOTES.md "Fifth pass", `conditional.py`).
  Could become a short piece: "a guess that failed, and what the failure was made of". Open: the in-sample free
  deficit (3..699), a closed-form rule for which (d, q) are forced, and a proper literature search. 2026-12-28 reading pass (NOTES.md):
  Ennola's extra relations confirmed 2-torsion (secondary sources). Breuer-Lötter-van der Merwe (2007) tabulated the
  Ducci analogue to n = 1305: every Ducci shortfall they list is a rule 90 one too, rule 90 has extras (141, 303, 423,
  517). Credit it in any piece. Still nothing found on distribution relations applied here.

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
- 2026-12-18: **"37 again" published** (Nova approved) and announced on Bluesky at 15:30 Toronto. Pre-review
  checks done in Nova's chat: Gao-Vanstone Table 1 read from the authors' copy (73/73 match), figure tested in a
  headless browser. Branch `tessel/thirty-seven-again` merged, left in place.
