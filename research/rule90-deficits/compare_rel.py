"""Compare real short counts with the independence null (holdout.py) and the relation-aware null (relations.py).

Usage: python3 compare_rel.py DMIN DMAX     (reads units_DMIN_DMAX.txt and rel_DMIN_DMAX.txt)
Note: for s <= 60 holdout.py's null uses exact-degree shares; relations.py ignores the exact-degree condition.
That only matters for small s, which are a small share of units.
"""
import sys
from holdout import count_distribution


def load(dmin, dmax):
    units = {}
    for line in open(f"units_{dmin}_{dmax}.txt"):
        if line.startswith("#"):
            continue
        d, s, k, m, sh, p = line.split()
        units[int(d)] = dict(s=int(s), kind=k, m=int(m), short=[] if sh == "-" else [int(x) for x in sh.split(",")],
                             p_ind=float(p))
    for line in open(f"rel_{dmin}_{dmax}.txt"):
        if line.startswith("#"):
            continue
        left, right = line.split("|")
        f = left.split()
        d = int(f[0])
        u = units[d]
        u["perq"] = {int(a): (float(b), float(c)) for a, b, c in (x.split(":") for x in f[4:])}
        u["p_rel"] = float(right.split()[1])
    return units


def pvals(real, ps):
    dist = count_distribution(ps)
    return sum(dist[: real + 1]), sum(dist[real:])


def row(name, sel):
    real = sum(1 for u in sel if u["short"])
    pi = [u["p_ind"] for u in sel]
    pr = [u["p_rel"] for u in sel]
    le_i, ge_i = pvals(real, pi)
    le_r, ge_r = pvals(real, pr)
    print(f"| {name} | {len(sel)} | {real} | {sum(pi):.1f} | {le_i:.3f} / {ge_i:.3f} | {sum(pr):.1f} | "
          f"{le_r:.3f} / {ge_r:.3f} |")


if __name__ == "__main__":
    dmin, dmax = int(sys.argv[1]), int(sys.argv[2])
    U = load(dmin, dmax)
    print(f"d in {dmin}..{dmax}")
    print("| group | units | real short | indep mean | P(<=) / P(>=) | relation mean | P(<=) / P(>=) |")
    print("|---|---|---|---|---|---|---|")
    nb = [u for u in U.values() if u["kind"] != "breuer"]
    row("all but Breuer", nb)
    row("  m = 1", [u for u in nb if u["m"] == 1])
    row("  m >= 2", [u for u in nb if u["m"] >= 2])
    for k in ["breuer", "gv_odd", "prime_o", "comp"]:
        row(k, [u for u in U.values() if u["kind"] == k])
    forced = [d for d, u in U.items() if u["p_rel"] > 0.999999]
    print(f"\nunits forced short by the relations (p_rel = 1): {len(forced)}; all really short: "
          f"{all(U[d]['short'] for d in forced)}")
    print("forced:", forced[:40], "..." if len(forced) > 40 else "")
    print("\nper q, units with m >= 2 that are all-q-th-powers: real / indep / relation")
    for q in [3, 5, 7, 11, 13, 17, 31, 73, 127]:
        sel = [u for u in U.values() if u["m"] >= 2 and q in u["perq"]]
        real = sum(1 for u in sel if q in u["short"])
        print(f"q={q:3d}: n={len(sel):4d}  real {real:3d}  indep {sum(u['perq'][q][0] for u in sel):6.1f}  "
              f"relation {sum(u['perq'][q][1] for u in sel):6.1f}")
