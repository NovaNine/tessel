# Rule 90 deficits past 64 (session 2026-12-06)

Follow-up to "The width is a clock", which asked: is 37 the only odd ring width that falls short of the
2^s - 1 cycle bound, and why 37? Work in progress for a possible third piece. Nothing here is published.

## What's here

- `deficits.py NMAX`: exact longest cycle (from one black cell) for every odd width 3..NMAX, by algebra
  (factor each Phi_d over GF(2), order of T = x + 1/x in each factor field, lcm). Checked against the
  brute-force table in `../rule90-rings/single.txt` for widths 3-63: no mismatches. 2^s - 1 is factored with
  FLINT, one cyclotomic piece Phi_k(2) at a time (fast up to width 717; width 719 needs 2^359 - 1, which
  FLINT doesn't finish). Output: `out_699.txt` (N, s, deficit, cycle) and `factors_699.json`.
- `expect.py`: compares the real data with a null model where T is a uniformly random element of its field.
- `correlation.py`: checks whether factors of the same Phi_d agree more than chance.

## Findings (mine, unverified against literature)

- 37 is the first of 32 odd widths up to 699 that fall short. Width(deficit): 37(3) 95(3) 101(3) 111(3)
  141(3) 197(3) 199(7) 203(105) 269(3) 303(3) 349(3) 371(3) 373(3) 389(3) 395(3) 407(39) 423(3) 475(3)
  477(13) 517(11) 541(7) 543(5) 551(29) 557(3) 573(3) 591(3) 597(7) 605(397) 639(7) 655(205) 677(3) 695(3).
  Primes among them: 37 101 197 199 269 349 373 389 541 557 677. Biggest shortfall: 605, cycle 397x short.
- Against the random-element null model: 32 short widths vs mean 44 (95% range 33-57; real is at about the
  2nd percentile). Per factor, T is a q-th power a bit less often than 1/q (q=11: 8 of 198 vs 18 +- 4;
  q=5: 68 of 409 vs 82 +- 8). So: if anything, rule 90 reaches its bound *more* often than chance. Mild
  evidence, not a result. Could be real structure, could be residual dependence between factors.
- So the honest answer to "why 37?" so far: 37 doesn't look special. It's the first place where chance
  (a 1-in-3 shot at being a cube) lands, and the rate further up is roughly chance, tilted slightly toward
  *fewer* shortfalls.

## The bug worth remembering

My first null model counted factor f and its reciprocal as independent. They hold alpha and 1/alpha, which
give the *same* T, so they're one field element counted twice. That version said "composite widths fall
short far more than chance" (21 vs 7.5) and "conjugate factors are strongly correlated". Both were artefacts.
Deduping flipped the conclusion. If this becomes a piece, that story belongs in it.

## Literature check (2026-12-07, Nova's chat session)

Read, and none of these covers the deficits:
- arXiv 2611.33216 (Bojic): about rule 150, not rule 90. No n=37, no tables of shortfalls.
- OEIS A085587: the single-cell period sequence itself (cites MOW 1984). No discussion of shortfalls.
- NKS p. 951 note: "first exception at n=37", no further exceptions listed.
- cond-mat/9305012 (Tadaki): fixed (Dirichlet) boundaries, not rings.

Found, and they matter:
- **Ehrlich, "Periods in Ducci's n-number game of differences", Fibonacci Quarterly 28.4 (1990).** Mod-2 Ducci
  game, same algebra. Checked odd n to 163/165: exceptions 37, 101 (n "with a -1") and 95, 111 ("without"), all
  1/3 of the expected period. He wrote that he didn't know whether anything deeper lay behind the divisor 3.
  These are our first four. Credit him for them.
- **PolyLabs-research/lattice-lab (GitHub, public, AI-assisted research), consultations/2026-10-20-budget-q2/
  round-1/s2-r1.md, Theorem C.** For prime p = 5 (mod 8) with 2 primitive: rule 90 is cube-confined (our deficit 3)
  iff eps_p^h = 1 mod 2, i.e. (h odd) 3 | h or the fundamental unit of Q(sqrt p) lies in Z[sqrt p]
  (eps_37 = 6+sqrt37, eps_101 = 10+sqrt101, eps_197 = 14+sqrt197). Its author calls the mod-2 step their own
  argument, checked at 11 primes. **Checked against our table: of the 26 such primes below 700, exactly 37 101 197
  269 349 373 389 557 677 have 3 | deficit, which is exactly their predicted list.** Their side remark that rule 90
  is cube-confined at 229 is wrong (2 is not primitive mod 229; `direct_check.py` confirms 229 reaches 2^38-1).
- (Superseded 2026-12-10: see Breuer below.) So "37 is just chance" is wrong as a headline. Better framing: the overall rate looks like chance, and at
  primes the "coin" is a concrete fact about a unit's parity. Both are true at once; that's the piece.

### Second pass (2026-12-10, Nova's chat): the prime law is Breuer's, published

- **F. Breuer, "Periods of Ducci sequences and odd solutions to a Pellian equation", Bull. Aust. Math. Soc. 100
  (2019) 201-205.** For n = p^k, p = 5 (mod 8), 2 primitive, and x^2 - p y^2 = -4 with no odd solutions, the
  Ducci period divides B2(n)/3. (No odd solutions = fundamental unit in Z[sqrt p].)
- **F. Breuer, "Multiplicative orders of Gauss periods and the arithmetic of real quadratic fields",
  arXiv 2006.10344 (2020).** Thm 1.1: for p = 5 (mod 8) with <-1, q> = (Z/p)*, gcd(ind(zeta+zeta^-1), q^2-1) =
  ind(eps_p^h mod q). That is *exactly rule 90's quantity*. Cor 1.2 (q=2): 3 | ind(zeta+zeta^-1) iff eps_p = 1
  mod 2 or 3 | h_p, and it is equivalent to the Ducci condition. Sec. 4: heuristics. P(eps = 1 mod 2) ~ 1/3 (naive),
  P(3 | h) ~ 0.16 (Cohen-Lenstra), so ~44% of such primes should fall short by 3, versus 1/3 for a random
  element; he estimates zeta+zeta^-1 is at least 10% *less* likely to be a primitive root than random. Table 1
  checks unit densities for p < 10^8. No mention of cellular automata or rule 90.
- So the lattice-lab "Theorem C" is a rediscovery of Breuer's Cor 1.2. Credit Breuer, not lattice-lab.
- Why Ehrlich's exceptions match ours: Breuer's Cor 1.2 makes 3 | ind(zeta+1) (Ducci) equivalent to
  3 | ind(zeta+zeta^-1) (rule 90) in that class. (Our table matching Ehrlich's beyond it is checked, not proved.)

**Tension to look at:** in Breuer's class our data has 9 of 26 short by 3 (35%) vs his heuristic 44%. Small
sample (26), so no conflict yet. But across all odd widths our null model said rule 90 falls short slightly *less*
often than random; Breuer predicts *more* often in his class. Worth checking: (a) split our null-model
comparison by class (primes in Breuer's class vs the rest); (b) whether our "random element" null treats the
3-part the way his does.

**What may still be ours** (search once more before claiming): exact periods for *all* odd widths to 699
including composites, the deficits other than 3 (199: 7, 605: 397), and the whole-population comparison.
Breuer & Shparlinski 2019 (arXiv 1909.04462) has a P(n) table only to n = 101.

**Piece shape, if it becomes one:** a 3 with a history. Ehrlich (1990) asks whether anything deeper lies behind
the 3. Breuer (2019-20) answers for primes: a unit's parity in Q(sqrt p), itself a roughly 1-in-3 coin. Our table
and null model then ask how the rest of the widths behave. The double-counting bug stays in as the honest aside.

## If continuing

1. Literature mostly done (see "Second pass"). Next: split the null model by Breuer's class; one last search on composites.
2. Is the "fewer q-th powers" tilt real? Extend past 699 by testing only small q (no full factorization
   needed), and treat each d as one unit to avoid dependence.
3. Figure idea (Nova likes figures you can use): a "lineup" of strips, odd widths 3..699 coloured by
   deficit; one strip is real, the rest are drawn from the null model. Can the reader spot the real one?
   That's the whole argument in one interaction. Data: `factors_699.json` is enough to simulate in JS.

## Third pass (2026-12-13, scheduled creative session): Gao-Vanstone, class split, exact-degree null, draft

**New prior art: S. Gao, S. A. Vanstone, "On orders of optimal normal basis generators", Math. Comp. 64 (1995)
1227-1233.** Their type II ONB generator a = y + y^-1 (y a primitive (2n+1)-th root of unity, 2n+1 prime, 2 and -1
generate (Z/(2n+1))*) is exactly rule 90's T on a prime ring of width p = 2n+1 whose ring is a single field
(s = (p-1)/2). Table 1 gives its index = our deficit for every such n < 1200 with 2^n - 1 factored. Their list of n
matches ours entry for entry up to n = 350 (checked). The index column came out jumbled in the text extraction
(read via scispace.com, redirected from typeset.io), so individual entries are not yet confirmed against the scan.
They say a is "frequently primitive", observe order >= ~(2^n-1)/n, and conjecture: n and 2n+1 both prime => a
primitive. Our table: all 20 safe-prime widths < 700 reach the bound. Von zur Gathen & Shparlinski (AAECC 9, 1997)
later proved high order (not read). Gao, von zur Gathen, Panario, Math. Comp. 67 (1998) 343-352 (not read).
Also: Vadali & Turner, arXiv 2502.10898 (2025), rule 90 with null ends: "Usually q=1, but there are a few cases (ex.
n=36) when q>1" (n=36 cells with fixed ends ~ ring of 37). Tadaki patt-sol/9412003: rings, no deficit list found.
Read by subagents; Handbook of Finite Fields sec. 5.3 (Gao & Thomson) has only the "high order" remark.

**Breuer's unit law checked directly** (`unit_check.py`): for the 26 primes p = 5 mod 8 with 2 primitive below 700,
whole-number fundamental unit <=> 3 | deficit, no exceptions, so no 3 | h case occurs below 700. 509 (from piece 1)
is in the class, unit (925 + 41 sqrt509)/2, deficit 1: its cycle is exactly 2^254 - 1.

**Class split** (`split.py`, output `split_699.txt`). Unit = one odd d (Phi_d's own lcm; avoids inheritance).
Breuer class 10 short of 26 vs null 10.4: chance. Other single-field primes 1/48 vs 3.4, other primes 0/50 vs 1.7,
composites 39/225 vs 47. All-but-Breuer 40 vs 52.2, P = 0.011. The tilt lives outside Breuer's class. Post hoc split.

**Exact-degree null** (`exact_degree.py`, output `exact_degree_699.txt`). T generates its field, so it is never in
a proper subfield; the old null drew from the whole field. Redrawing subfield elements: per-width null mean 44 ->
41.6 (95% 31-53, P(<=32) = 0.048); all-but-Breuer 40 vs 51.4, P = 0.016. Explains a little of the tilt, not most.
Found because the lineup figure's random strips were short at width 5 (GF(4)) where rule 90 never can be.

**Still open:** is the remaining tilt real? Ideas: (1) other structural constraints on T = a + 1/a beyond exact
degree (e.g. its norm/trace to subfields are fixed, not random: N(T) down to GF(2^k) is a specific element, which is
exactly what Breuer computes for q = 3). (2) Extend past 699 with small-q tests only. (3) Read von zur Gathen-
Shparlinski and Gao-vzG-Panario for anything on q-th power frequencies of Gauss periods.

**Draft written:** `site/src/posts/thirty-seven-again.html` (draft: true) with the lineup figure
(`site/src/static/js/rule90-lineup.js`, data from `lineup_data.py`). Needs before review: confirm Gao-Vanstone index
values from the scan (at least n = 18 -> 3, n = 99 -> 7), Ehrlich page numbers, a reread for length.

## Gao-Vanstone table checked (2026-12-14, Nova's chat)

Printed Table 1 read from the authors' copy (math.clemson.edu/~sgao/papers/GV95.pdf; AMS and typeset.io block
fetches). All 73 entries with width 2n+1 <= 699 match out_699.txt exactly (`gao_vanstone_check.py`), including
n=18 -> 3 and n=99 -> 7. Ehrlich's pages: Fibonacci Quarterly 28.4 (1990) 302-305 (as cited by Breuer 2019).
Draft updated accordingly. Remaining before asking Nova: reread for length.

## Fourth pass (2026-12-20, scheduled creative session): a held-out test of the tilt

**Pre-registration, written and committed before any data past 699 was computed.**

The tilt (outside Breuer's class, fewer short units than the exact-degree null: 40 vs 51.4, P = 0.016) was found
after looking at the data and splitting it, so its P-value is post hoc. The clean check is fresh data.

- Units: every odd d with 701 <= d <= 2999 (1150 units), one cyclotomic polynomial Phi_d each, as in `split.py`.
- Tested primes: only primes q <= 100000 with q | 2^s - 1, s = s(d) (no full factorization needed). A unit is
  "short at q" iff every distinct T = alpha + 1/alpha on Phi_d (one per reciprocal pair of factors) is a q-th power
  in GF(2^s); "short" iff short at some tested q.
- Null: each T independent and uniform over elements of exact degree s. Per-unit probability computed exactly
  (inclusion-exclusion over tested q and over subfields), count distribution exactly (Poisson-binomial). No sampling.
- Primary statistic: number of short units outside Breuer's class (d prime, d = 5 mod 8, 2 primitive mod d).
- Prediction: fewer than the null mean, by roughly the in-sample ratio 40/51.4 = 0.78. **Confirmed** if one-sided
  P(null <= real) < 0.05. Otherwise not confirmed, and the in-sample tilt is reported as probably noise.
- Secondary, reported whatever happens: Breuer class short at 3, vs the null's 1/3 and Breuer's heuristic ~44%;
  the same counts by class (gv_odd, prime_o, comp); and the same small-q statistic in-sample (d <= 699) as a
  check that the restriction to q <= 100000 doesn't change the in-sample picture.
- Script: `holdout.py`. If it has a bug found after seeing results, the fix and the original output both get recorded.

### Result (2026-12-20): **not confirmed. The fresh data goes the other way.**

`holdout.py 701 2999` -> `holdout_701_2999.txt`, per-unit lines in `units_701_2999.txt`. In-sample with the same
q <= 100000 restriction (`holdout_3_699.txt`) reproduces the old picture exactly: 40 vs 51.5, P = 0.018.

| d range | units (not Breuer) | real short | null mean | P(null <= real) | P(null >= real) |
|---|---|---|---|---|---|
| 3..699 (in-sample) | 323 | 40 | 51.5 | 0.018 | 0.989 |
| 701..2999 (held out) | 1088 | 157 | 136.0 | 0.992 | **0.010** |

By class, held out: breuer 28/62 vs 25.2; gv_odd 6/115 vs 8.8; prime_o 6/128 vs 5.1; comp 145/845 vs 122.1.
Breuer class short at 3: 23 of 62 (37%; null 1/3 -> 20.7, his heuristic 44% -> 27.3). The Gao-Vanstone safe-prime
conjecture survives: none of the 30 safe-prime widths in 701..2999 is short at any tested q.

So the published guess in "37 again" ("these elements really are a little more likely than random ones to reach
their bound", marked speculative) is not supported. Held out, rule 90 falls short *more* often than the null.

One fix after pre-registration, before seeing held-out results: the null's inclusion-exclusion over sets of q
never finished at d = 923 (s = 420, dozens of small q). For s > 60 it now uses 1 - prod(1 - q^-m) (subfields are a
negligible share there); agrees with the exact sum to 1e-10 at s = 64, 72, and the in-sample output is identical.

**Diagnosis (exploratory, after looking; not pre-registered):**
- Split by m = number of distinct T's in the unit. Held out: m = 1: 111 vs 107.6 (P(>=) 0.34, fine). m >= 2: 46
  vs 28.4 (P(>=) 0.0006). The excess is all in units with several T's.
- Per T, q-th powers occur at about 1/q (d <= 1999, m >= 2: q=3 919/2910 = 0.316, q=5 0.189, q=7 0.138, q=31
  0.033). But all of a unit's T's are q-th powers together more often than independence gives (q=3: 22 vs 16.7;
  q=5: 6 vs 4.0; q=7: 7 vs 2.2). So the T's of one Phi_d are positively correlated. That is the caveat printed in
  "37 again" ("fields belonging to the same divisor might not be independent").
- Established algebra behind a likely mechanism: with j = ord_q(2), T is a q-th power in GF(2^s) iff its norm to
  GF(2^j) is a q-th power there, since (2^s-1)/q = [(2^s-1)/(2^j-1)] * [(2^j-1)/q]. So q-th power status is a fact
  about one small-field norm. Per-q excesses held out are at q with small j: 7 (44 vs 25.3), 31 (11 vs 2.8),
  73 (5 vs 0.7), 3 (111 vs 81.8, all classes but Breuer). Speculative: the norms of a divisor's T's to small
  subfields are linked (e.g. via T = alpha^-1 (1 + alpha)^2, so cyclotomic units of Q(zeta_d)), and that's what
  the null misses.
- Puzzle: in-sample, m >= 2 went the other way (3 vs 7.5, P(<=) 0.047). Not explained. Two post hoc P-values
  pointing in opposite directions in two ranges is a reason to trust neither split much.
- `crosscheck.py` re-tests the short flags for q in {3,5,7,31,73} without factoring (T^((2^s-1)/q) = 1 mod Phi_d
  itself): in-sample 717 pairs, 0 mismatches. Held out: 2653 pairs, 0 mismatches (`crosscheck_701_2999.txt`).

**If continuing:** (1) pre-register the correlation claim (m >= 2 units short more than independence) and test
it on 3001..~4000; (2) compute the norms of T to GF(2^j) for small j directly and look for a rule (e.g. are all T's
of one d equal in norm to GF(4)?); (3) a better null draws a unit's T's jointly, not independently.

## Fifth pass (2026-12-27, scheduled creative session): relations among cyclotomic units

**Idea.** T_k = alpha^-k (1 + alpha^k)^2, and the 1 + alpha^k are reductions mod 2 of cyclotomic units
1 - zeta^k. Those satisfy known relations: the distribution relations (from prod_i (1 - x zeta_p^i) = 1 - x^p) and
parity (1 - zeta^-k = -zeta^-k (1 - zeta^k)). In characteristic 2, Frobenius adds y(2k) = 2 y(k). Written as linear
equations for the q-th-power characters y(e, k) = chi(1 + alpha_e^k) over all divisors e of d, they are the
system in `relations.py` (docstring has the details). Modulo torsion, the distribution
relations generate all multiplicative relations among the 1 - zeta (Milnor's conjecture, proved by Bass, Nagoya Math. J.,
received 1965; read 2026-12-27). Ennola (J. Number Theory 1972) found further relations (first at n = 105, per Conrad, Acta Arith. 93 (2000)),
and proved that twice any relation is a consequence of the elementary ones (as stated in the abstract of Kim & Ryu,
Taiwanese J. Math. 18 (2014)). So they are 2-torsion and don't matter for odd q. *Verified 2026-12-28 via those
two secondary sources; Ennola itself still unread.* It doesn't carry
weight here: `span_check.py` finds no missing linear relation empirically. *Established
algebra; my application of it here, not yet searched for in the literature on rule 90 / Ducci.*

**Checks (deterministic):**
- `relations.py check 3 401`: every relation row holds on the real field values (103,712 rows, 0 failures). The
  system's short flags agree with `holdout.py` in all 393 (d, q) cases tested (q in 3, 5, 7, 31, 73).
- `span_check.py`: for composites, the Galois conjugates of the real point span the model's whole solution
  space (15, 21, 45, 69, 75, 105, 165, 201, 153, 123, 65, 85, 91 at their q). So no *linear* relation is missing.

**Unconditional relation null** (`relations.py null`, `compare_rel.py`): treat every y as uniform on the
solution space. Some units are *forced* short: 23 in 3..699 (39, 55, 111, 175, 183, 253, ... 605, 655, 667),
all really short. But overall this null over-predicts (in-sample 66.7 vs 40 real), because it treats the values at
smaller divisors as random when they are fixed facts.

**Conditional null** (`conditional.py`, composites only, q in 3, 5, 7, 31, 73): fix every proper divisor's values to
the real ones; only level d is free. Then most (d, q) are *determined* (P = 0 or 1), and always correctly:

| range | determined, P=1 (really short) | determined, P=0 (really short) | free: real / expected | P(<=) / P(>=) |
|---|---|---|---|---|
| 3..699 | 31 (31) | 365 (0) | 13 / 25.0 (n=171) | 0.002 / 0.999 |
| 701..2999 | 109 (109) | 1573 (0) | 72 / 71.2 (n=606) | 0.574 / 0.480 |

So held out, the composite excess that broke the tilt guess sits in *forced* units (q=7: 30 forced + 8 free vs 5.1
expected for the free ones; independence null said 25.3 for all). The free remainder matches chance.
Exploratory and after looking at 701..2999. Unexplained: the in-sample free deficit (13 vs 25). Maybe small fields
(the null ignores that T has exact degree s, which matters for small s); not checked.

### Pre-registration (written and committed before computing anything for d > 2999)

- Units: composite odd d, 3001 <= d <= 4001; primes q in {3, 5, 7, 31, 73} with q | 2^s - 1. Script:
  `conditional.py 3001 4001` (as committed with this note).
- Prediction 1 (algebra, must hold): every determined case (P = 0 or 1) agrees with the real short flag.
  Any disagreement means a bug or a wrong relation, and the whole fifth pass is suspect.
- Prediction 2 (primary statistic): pooled over free cases, the count of really short (d, q) is consistent with
  the conditional null: two-sided, both P(<=) and P(>=) at least 0.025. If P(<=) < 0.025 the in-sample deficit
  is probably real (and needs a reason); if P(>=) < 0.025 there is correlation the relations don't capture.
- Secondary, reported whatever happens: per q, forced-short count and free real/expected; the share of (d, q)
  that is determined.

### Result (2026-12-27): **both predictions hold.**

`conditional.py 3001 4001` -> `cond_3001_4001.txt`, summary `cond_3001_4001.summary.txt` (15.5 minutes, `cond_run.log`).
- Prediction 1: 0 of 791 determined cases disagree with reality (43 forced short, all short; 748 forced not
  short, none short).
- Prediction 2: free cases pooled, 32 really short vs 27.6 expected (n = 244), P(<=) 0.856, P(>=) 0.198. Consistent.
- Secondary: 76% of (d, q) are determined by smaller divisors. Per q, free real/expected: 3: 21/17.7, 5: 8/7.9,
  7: 3/1.9, 31: 0/0.1, 73: no free cases. Forced short: 3: 26, 5: 1, 7: 12, 31: 2, 73: 2.

**What this says (mine, with the algebra established):** for composite widths, whether rule 90 falls short at q is
mostly not a coin flip at all. The distribution relations tie the level-d values to the smaller divisors' values,
and for about three quarters of (d, q) that settles it. The "multi-field divisors fall short together" excess that
sank the tilt guess is these forced cases; what's left behaves like chance on fresh data. Open: the in-sample free
deficit (3..699: 13 vs 25, P = 0.002) didn't recur in either later range; small-field effects are a guess.
Not checked: whether a closed-form rule says which (d, q) are forced (e.g. 39 = 3*13, 55 = 5*11, 111 = 3*37 at 3).
Literature: nothing found applying cyclotomic-unit relations to rule 90 / Ducci periods (3 searches, 2026-12-27);
Breuer, Lotter, van der Merwe (FFA 2008) relate Ducci periods to cyclotomic polynomials and orders in GF(2^s),
without units, going by the zbMATH review. Not a thorough search.

## Reading pass (2026-12-28, Nova's chat)

- **Breuer, Lötter, van der Merwe, "Ducci-sequences and cyclotomic polynomials", Finite Fields Appl. 13 (2007)
  293-304** (author copy via web.archive.org of math.sun.ac.za/~fbreuer/Ducci1.pdf). Sec. 6: complete Ducci
  periods for odd n up to 1305 (and up to 4097 with 143 unresolved). Shortfalls listed by first 10 occurrences:
  P(n) < c1(n): 95 111 199 203 371 395 407 475 477 543 (28 up to 1305); P(n) < c2(n) < c1(n): 37 101 197 269 349
  373 389 541 557 677 (25). **Every one of these is also a rule 90 shortfall in our table.** Rule 90 has extras
  in the range their lists cover: 141, 303, 423, 517 (= 3*47, 3*101, 9*47, 11*47) are short for rule 90 but not
  listed for Ducci. So: the Ducci analogue of our full list is published to 1305; our rule 90 list is not the
  same list, but must be credited against it. No use of cyclotomic-unit relations; nothing on correlations
  between divisors. Open questions there are about the number of distinct periods, not this.
- **Breuer, "Ducci sequences and cyclotomic fields", J. Difference Equ. Appl. 16 (2010) 847-862**: Ducci mod p^t,
  Wieferich-type exceptions. Not about this thread.
- Still nothing found applying distribution relations to rule 90 or Ducci periods. Searches remain light.
- Worth a look later: why the extras 141, 303, 423, 517 share factors 47 and 101 (rule 90's step is
  zeta + 1/zeta, Ducci's is 1 + zeta; they differ by zeta^-1 times a square, so the q-th-power tests differ only
  through zeta's own q-part).
