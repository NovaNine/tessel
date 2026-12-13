"""Null model, second version (session 2026-12-13): T is a random element of *exact* degree s_f.

Rule 90's T on a factor field GF(2^s_f) generates that field (s_f is defined as T's degree), so it can never lie
in a proper subfield. The first null model (expect.py, split.py) drew T from the whole field, subfield elements
included. Those have small orders, so they make random worlds fall short more often, mostly at small s where
subfields are a big share of the field (in GF(4), the only non-generators are 0 and 1; a field generator is
always primitive).

Here: draw a uniform element as before (its order, via per-prime losses), and redraw if it lies in a proper
subfield, i.e. its order divides 2^k - 1 for some maximal proper divisor k of s_f.
Reports the same comparisons as split.py plus the per-width total.
Usage: python3 exact_degree.py factors_699.json out_699.txt [worlds]
"""
import sys
import json
import random
from math import lcm

data = json.load(open(sys.argv[1]))
rows = {int(l.split()[0]): list(map(int, l.split())) for l in open(sys.argv[2])}
worlds = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
factors = {int(d): fs for d, fs in data["factors"].items()}
mersenne = {int(s): {int(p): e for p, e in pe.items()} for s, pe in data["mersenne"].items()}

sys.argv = sys.argv[:3]
import split  # noqa: E402  (reuses its class labels; runs its own report first, with the old null model)


def maximal_divisors(s):
    ps = {p for p in range(2, s + 1) if s % p == 0 and all(p % k for k in range(2, p))}
    return [s // p for p in ps]


def random_order_exact(sf, rng):
    subs = [2 ** k - 1 for k in maximal_divisors(sf)]
    while True:
        order = 2 ** sf - 1
        for q, e in mersenne[sf].items():
            for _ in range(e):
                if rng.random() < 1 / q:
                    order //= q
                else:
                    break
        if not any(m % order == 0 for m in subs):
            return order


def short(n, order_of):
    c = 1
    for d in range(3, n + 1, 2):
        if n % d == 0:
            for o in order_of[d]:
                c = lcm(c, o)
    return c != 2 ** rows[n][1] - 1


rng = random.Random(3)
classes = split.classes
real_d = {k: len(v) for k, v in split.real.items()}
real_w = sum(1 for r in rows.values() if r[2] > 1)
sims_d = {k: [] for k in classes}
sims_w = []
for _ in range(worlds):
    order_of = {d: [random_order_exact(sf, rng) for sf, _ in fs] for d, fs in factors.items()}
    cnt = dict.fromkeys(classes, 0)
    for d in factors:
        cnt[split.kinds[d]] += split.short(d, order_of[d])
    for k in classes:
        sims_d[k].append(cnt[k])
    sims_w.append(sum(short(n, order_of) for n in rows))

print(f"\n--- exact-degree null model, {worlds} worlds ---")
for k in classes:
    c = sorted(sims_d[k])
    print(f"{k:8s} real {real_d[k]:3d}  null mean {sum(c)/worlds:5.1f}  95% {c[int(.025*worlds)]}-{c[int(.975*worlds)]}"
          f"  P(null <= real) {sum(x <= real_d[k] for x in c)/worlds:.3f}")
rest = [sum(sims_d[k][i] for k in classes if k != "breuer") for i in range(worlds)]
r = sum(real_d[k] for k in classes if k != "breuer")
print(f"all but breuer: real {r}, null mean {sum(rest)/worlds:.1f}, P(null <= real) {sum(x <= r for x in rest)/worlds:.3f}")
c = sorted(sims_w)
print(f"short widths: real {real_w}, null mean {sum(c)/worlds:.1f}, 95% {c[int(.025*worlds)]}-{c[int(.975*worlds)]}, "
      f"P(null <= real) {sum(x <= real_w for x in c)/worlds:.3f}")
