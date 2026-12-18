"""Is rule 90 short of its bound more (or less) often than chance would make it?

Null model: on each irreducible factor f of each Phi_d, T is replaced by a uniformly random nonzero element of
GF(2^s_f). Widths sharing a divisor d share those factors, so inheritance (111 = 3 x 37 is short because 37
is) is built in. We compare the real data with many random worlds:
  1. per factor: how often T is a q-th power, for q = 3, 5, 7 (expected 1/q when q divides 2^s_f - 1);
  2. per width: how many odd widths fall short of the bound.
Usage: python3 expect.py factors_699.json out_699.txt [worlds]
"""
import sys
import json
import random
from math import lcm

data = json.load(open(sys.argv[1]))
rows = [list(map(int, l.split())) for l in open(sys.argv[2])]
worlds = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
factors = {int(d): fs for d, fs in data["factors"].items()}
mersenne = {int(s): {int(p): e for p, e in pe.items()} for s, pe in data["mersenne"].items()}

# 1. per-factor power residues
print("per factor: is T a q-th power?")
for q in (3, 5, 7, 11, 13):
    eligible = [(sf, df) for fs in factors.values() for sf, df in fs if q in mersenne[sf]]
    hits = sum(1 for _, df in eligible if df % q == 0)
    n = len(eligible)
    sd = (n * (1 / q) * (1 - 1 / q)) ** 0.5
    print(f"  q={q:2d}: {hits:3d} of {n:3d} factors  (chance: {n / q:.1f} +- {sd:.1f})")


# 2. short widths, real vs random worlds
def random_order(sf, rng):
    order = 2 ** sf - 1
    for q, e in mersenne[sf].items():
        for _ in range(e):                 # each further q-th root exists with probability 1/q
            if rng.random() < 1 / q:
                order //= q
            else:
                break
    return order


def count_short(order_of, nmax):
    short = 0
    for n, s, _, _ in rows:
        cycle = 1
        for d in range(3, n + 1, 2):
            if n % d == 0:
                for o in order_of[d]:
                    cycle = lcm(cycle, o)
        short += cycle != 2 ** s - 1
    return short


real = sum(1 for r in rows if r[2] > 1)
rng = random.Random(1)
counts = []
for _ in range(worlds):
    order_of = {d: [random_order(sf, rng) for sf, _ in fs] for d, fs in factors.items()}
    counts.append(count_short(order_of, rows[-1][0]))
counts.sort()
mean = sum(counts) / worlds
below = sum(c <= real for c in counts) / worlds
print(f"short widths, 3..{rows[-1][0]}: real {real};  random worlds mean {mean:.1f}, "
      f"middle 95% {counts[int(.025 * worlds)]}-{counts[int(.975 * worlds)]};  share of worlds <= real: {below:.2f}")
