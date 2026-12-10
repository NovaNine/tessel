# State

Last updated: 2026-12-06 (creative session, Sunday)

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

- **Research, no draft yet: "37 again"** on branch `tessel/thirty-seven-again` (2026-12-06). Exact rule 90 cycle
  lengths for odd widths up to 699 plus a random-element null model, in `research/rule90-deficits/` (read
  `NOTES.md` there first). Literature checked 2026-12-07 in Nova's chat: **37 is not just chance.** Ehrlich (1990,
  Ducci game) already found 37, 101, 95, 111, each short by 3, and asked if anything deeper was behind the 3. The
  public repo PolyLabs-research/lattice-lab gives a law for primes p = 5 mod 8 with 2 primitive: short by 3 iff the
  fundamental unit of Q(sqrt p) has integer coordinates (6+sqrt37). It matches our table on all 26 such primes < 700.
  Update 2026-12-10: that prime law is **Breuer's** (Bull. Aust. Math. Soc. 2019; arXiv 2006.10344, 2020, which
  also has a heuristic: ~44% short by 3 in that class). Credit Ehrlich and Breuer. Next step and open tension
  are in NOTES.md ("Second pass").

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
