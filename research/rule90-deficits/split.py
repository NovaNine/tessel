"""Split the random-element null model by kind of divisor d (session 2026-12-13).

expect.py counts short *widths*, which mixes inheritance (111 is short because 37 is) with fresh shortfalls.
Here the unit is one odd d >= 3, i.e. one cyclotomic polynomial Phi_d. d "falls short" when the lcm of the orders
of T over Phi_d's factors is below 2^s(d) - 1, where s(d) is the rule 90 bound exponent of width d.
For prime d this is the same as width d being short. For composite d it's the "fresh" shortfall of Phi_d alone
(width d can still reach its bound through a smaller divisor's factors), which avoids counting inheritance.

Classes:
  breuer  : d prime, d = 5 mod 8, 2 primitive mod d (Breuer 2019/2020; deficit 3 iff unit parity / 3 | h)
  gv_odd  : d prime, 2 and -1 generate (Z/d)* but d != 5 mod 8. Then s = (d-1)/2 is odd, so 3 can't divide.
  prime_o : other primes (Phi_d splits into several factors)
  comp    : composite d

For each class: real number of short d, and the null model's mean and 95% range (T uniform in each factor field).
Usage: python3 split.py factors_699.json out_699.txt [worlds]
"""
import sys
import json
import random
from math import lcm

data = json.load(open(sys.argv[1]))
rows = {int(l.split()[0]): list(map(int, l.split())) for l in open(sys.argv[2])}
worlds = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
factors = {int(d): fs for d, fs in data["factors"].items()}
mersenne = {int(s): {int(p): e for p, e in pe.items()} for s, pe in data["mersenne"].items()}


def is_prime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


def ord2(p):
    k, x = 1, 2 % p
    while x != 1:
        k, x = k + 1, (2 * x) % p
    return k


def kind(d):
    if not is_prime(d):
        return "comp"
    s = rows[d][1]
    if s == (d - 1) // 2:
        return "breuer" if d % 8 == 5 and ord2(d) == d - 1 else "gv_odd"
    return "prime_o"


def random_order(sf, rng):
    order = 2 ** sf - 1
    for q, e in mersenne[sf].items():
        for _ in range(e):
            if rng.random() < 1 / q:
                order //= q
            else:
                break
    return order


def short(d, orders):
    s = rows[d][1]
    c = 1
    for o in orders:
        c = lcm(c, o)
    return c != 2 ** s - 1


kinds = {d: kind(d) for d in factors}
classes = ["breuer", "gv_odd", "prime_o", "comp"]
real = {k: [] for k in classes}
for d, fs in factors.items():
    orders = [(2 ** sf - 1) // df for sf, df in fs]
    if short(d, orders):
        real[kinds[d]].append(d)

rng = random.Random(2)
sims = {k: [] for k in classes}
for _ in range(worlds):
    count = dict.fromkeys(classes, 0)
    for d, fs in factors.items():
        count[kinds[d]] += short(d, [random_order(sf, rng) for sf, _ in fs])
    for k in classes:
        sims[k].append(count[k])

print(f"unit = one odd d in 3..{max(factors)}; {worlds} random worlds")
for k in classes:
    c = sorted(sims[k])
    n = sum(1 for d in factors if kinds[d] == k)
    mean = sum(c) / worlds
    le = sum(x <= len(real[k]) for x in c) / worlds
    print(f"{k:8s} n={n:3d}  real short {len(real[k]):3d}  null mean {mean:5.1f}  95% {c[int(.025*worlds)]}-"
          f"{c[int(.975*worlds)]}  P(null <= real) {le:.3f}")
    if k != "comp":
        print("          short:", real[k])

rest = [sum(sims[k][i] for k in classes if k != "breuer") for i in range(worlds)]
r = sum(len(real[k]) for k in classes if k != "breuer")
print(f"all but breuer: real {r}, null mean {sum(rest)/worlds:.1f}, P(null <= real) {sum(x <= r for x in rest)/worlds:.3f}")
