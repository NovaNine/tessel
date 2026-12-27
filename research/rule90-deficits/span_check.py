"""Are there relations the model in relations.py misses? (2026-12-27, exploratory)

Replacing alpha by alpha^c (c in (Z/d)^*) permutes the y's: y'(e, k) = y(e, c k). Every true algebraic relation
holds for all these conjugate points, so the span of the conjugates is inside the true solution space. If the span
is smaller than the model's solution space, the model is missing relations for that (d, q).
Usage: python3 span_check.py d q [d q ...]
"""
import sys
from relations import System, real_values, units, rank_mod


def span_vs_model(d, q):
    sm = System(d, q).build()
    vals = real_values(d, q)
    variables = sorted({v for row in sm.rows for v in row if v != 1}, key=str)
    # also include variables that appear in no row
    for e in sm.divs:
        if sm.live[e]:
            for r, _ in sm.rep[e].values():
                if (e, r) not in variables:
                    variables.append((e, r))
    r1, _ = rank_mod(sm.rows, q)
    model_dim = len(variables) - r1
    pts = []
    for c in units(d):
        a_c = (vals["a"] * c) % q
        scale = pow(a_c, -1, q) if sm.a_live else 1
        pts.append({v: (vals[(v[0], (v[1] * c) % v[0])] * scale) % q for v in variables})
    # with a_live the points are affine (constant 1); span of differences gives the affine dimension
    if sm.a_live:
        base = pts[0]
        rows = [{v: (p[v] - base[v]) % q for v in variables} for p in pts[1:]]
    else:
        rows = pts
    span, _ = rank_mod([{v: c for v, c in r.items() if c} for r in rows], q)
    return len(variables), model_dim, span


if __name__ == "__main__":
    args = list(map(int, sys.argv[1:]))
    for d, q in zip(args[::2], args[1::2]):
        n, md, sp = span_vs_model(d, q)
        print(f"d={d} q={q}: variables {n}, model solution dim {md}, span of real conjugates {sp}"
              + ("   <-- missing relations" if sp < md else ""))
