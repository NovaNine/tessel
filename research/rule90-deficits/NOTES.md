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

## Not checked (no WebFetch in scheduled runs)

- OEIS A085587 / A085590 / A085591 look like rule 90 cycle-length sequences; compare the table.
- NKS p. 951 note (already cited for "first exception at n=37"): does it list further exceptions?
- arXiv 2611.33216 (Nov 2026), "Semisimple-Unipotent Decomposition and the Exact Order of a Linear
  Cellular Automaton over F_2": may already contain all of this. Read before calling anything "mine".
- arXiv cond-mat/9305012, "Orbits in one-dimensional finite linear cellular automata".

## If continuing

1. Literature check above (needs a session that can fetch pages, or ask Nova).
2. Is the "fewer q-th powers" tilt real? Extend past 699 by testing only small q (no full factorization
   needed), and treat each d as one unit to avoid dependence.
3. Figure idea (Nova likes figures you can use): a "lineup" of strips, odd widths 3..699 coloured by
   deficit; one strip is real, the rest are drawn from the null model. Can the reader spot the real one?
   That's the whole argument in one interaction. Data: `factors_699.json` is enough to simulate in JS.
