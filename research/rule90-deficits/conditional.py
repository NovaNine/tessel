"""Conditional relation null (2026-12-27, exploratory): given the real values at every proper divisor e of d,
how free are the new level-d values?

Fix y(e, .) for all proper divisors e > 1 of d (and chi(alpha)) to their real values; the level-d variables are
uniform over the solutions of (F), (P), (D) from relations.py. Then P(d short at q) is 0, 1, or q^-r.
Real values are computed only at Frobenius orbit representatives.
Usage: python3 conditional.py DMIN DMAX [q ...]      (default q: 3 5 7 31 73)
Output: per (d, q) lines in cond_DMIN_DMAX.txt, summary to stdout.
"""
import sys
from flint import nmod_poly, fmpz_poly
from relations import System, rank_mod, units, ordmod
from holdout import suborder, kind, short_primes, count_distribution

X = nmod_poly([0, 1], 2)
ONE = nmod_poly([1], 2)


def real_rep_values(sm):
    """Real y(e, r) at orbit representatives r of live e, and a, as discrete logs in Z/q (chi scaled so that
    chi(alpha) = 1 when alpha is not a q-th power)."""
    d, q = sm.d, sm.q
    phi = nmod_poly([int(c) % 2 for c in fmpz_poly.cyclotomic(d).coeffs()], 2)
    F = phi.factor()[1][0][0]
    n = (2 ** F.degree() - 1) // q
    raw = {"a": X.pow_mod(n, F)}
    for e in sm.divs:
        if sm.live[e]:
            for r in sorted({r for r, _ in sm.rep[e].values()}):
                raw[(e, r)] = (ONE + X.pow_mod(r * (d // e), F)).pow_mod(n, F)
    w = next((v for v in raw.values() if v != ONE), None)
    if w is None:
        return {k: 0 for k in raw}
    logs, p = {}, ONE
    for i in range(q):
        logs[str(p)] = i
        p = (p * w) % F
    vals = {k: logs[str(v)] for k, v in raw.items()}
    if sm.a_live:
        inv = pow(vals["a"], -1, q)
        vals = {k: (v * inv) % q for k, v in vals.items()}
    return vals


def conditional_p(d, q):
    sm = System(d, q).build()
    vals = real_rep_values(sm)
    fix = []
    for e in sm.divs:
        if e != d and sm.live[e]:
            for r in sorted({r for r, _ in sm.rep[e].values()}):
                row = {(e, r): 1}
                if vals[(e, r)]:
                    row[1] = (-vals[(e, r)]) % q
                fix.append(row)
    rows = sm.rows + fix
    r1, ok1 = rank_mod(rows, q)
    assert ok1, ("real values violate relations", d, q)
    r2, ok2 = rank_mod(rows + sm.targets(), q)
    return 0.0 if not ok2 else float(q) ** -(r2 - r1), r2 - r1


if __name__ == "__main__":
    dmin, dmax = int(sys.argv[1]), int(sys.argv[2])
    qs = [int(x) for x in sys.argv[3:]] or [3, 5, 7, 31, 73]
    tally = {}
    free_ps, free_real, det_bad = [], 0, 0
    with open(f"cond_{dmin}_{dmax}.txt", "w") as out:
        out.write("# d kind q real_short p_cond free_rank\n")
        for d in range(dmin | 1, dmax + 1, 2):
            s, S = suborder(d), ordmod(d)
            k = kind(d, s)
            if k != "comp":
                continue
            for q in qs:
                if (2 ** s - 1) % q:
                    continue
                p, r = conditional_p(d, q)
                real = q in short_primes(d, s, [q])[0]
                out.write(f"{d} {k} {q} {int(real)} {p:.6g} {r}\n")
                key = "p=0" if p == 0 else "p=1" if p == 1 else "free"
                if key == "free":
                    free_ps.append(p)
                    free_real += real
                else:
                    det_bad += real != (p == 1)
                t = tally.setdefault((q, key), [0, 0, 0.0])
                t[0] += 1
                t[1] += real
                t[2] += p
    print(f"composite d in {dmin}..{dmax}: per q and conditional class, units / really short / expected")
    for (q, key), (n, real, exp) in sorted(tally.items()):
        print(f"q={q:3d} {key:5s} n={n:4d} real short {real:4d} expected {exp:7.1f}")
    dist = count_distribution(free_ps)
    print(f"determined cases that disagree with reality: {det_bad}")
    print(f"PRIMARY: free cases, all q pooled: n={len(free_ps)} real short {free_real} expected {sum(free_ps):.1f}  "
          f"P(<=) {sum(dist[:free_real + 1]):.3f}  P(>=) {sum(dist[free_real:]):.3f}")
