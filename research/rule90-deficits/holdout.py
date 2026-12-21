"""Held-out test of the rule 90 "tilt" (session 2026-12-20). Pre-registered in NOTES.md, "Fourth pass".

The unit is one odd d >= 3, i.e. one cyclotomic polynomial Phi_d over GF(2), as in split.py. On each irreducible
factor f of Phi_d, rule 90's multiplier is T = x + 1/x, an element of exact degree s = s(d) (least s with
2^s = +-1 mod d). f and its reciprocal give the same T, so we keep one factor per reciprocal pair: m = phi(d)/(2s)
distinct T's.

d is "short at q" (q a prime dividing 2^s - 1) when every one of its T's is a q-th power in GF(2^s); then the
lcm of their orders misses a factor q. Only primes q <= QMAX are tested, so no factorization of 2^s - 1 is needed.

Null model: each T independent and uniform over the elements of GF(2^s) of exact degree s. The probability that a
unit is short at some tested q is computed exactly:
  - f(Q) = share of exact-degree elements that are Q-th powers (Q squarefree, Q | 2^s - 1). An element of GF(2^j)*
    is a Q-th power iff it lies in the subgroup of order (2^s-1)/Q; two subgroups of a cyclic group meet in a subgroup
    of order gcd. Mobius over subfields: count = sum_{j|s} mu(s/j) gcd(2^j - 1, (2^s-1)/Q).
  - P(short) = sum over nonempty sets S of tested primes of (-1)^(|S|+1) f(prod S)^m (inclusion-exclusion).
The count of short units in a class is then a sum of independent Bernoullis; its distribution is computed exactly.

Usage: python3 holdout.py DMIN DMAX [QMAX]   (prints per-unit lines to units_DMIN_DMAX.txt, summary to stdout)
"""
import sys
from math import gcd
from flint import nmod_poly, fmpz_poly

X = nmod_poly([0, 1], 2)
ONE = nmod_poly([1], 2)


# ---------- small number theory ----------

def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(n + 1) if sieve[i]]


def ord2(q):
    """Multiplicative order of 2 mod odd q."""
    k, x = 1, 2 % q
    while x != 1:
        k, x = k + 1, (2 * x) % q
    return k


def suborder(n):
    """Least s >= 1 with 2^s = +-1 mod n."""
    s, p = 1, 2 % n
    while p not in (1, n - 1):
        s, p = s + 1, (2 * p) % n
    return s


def is_prime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


def mobius(n):
    out, k = 1, 2
    while k * k <= n:
        if n % k == 0:
            n //= k
            if n % k == 0:
                return 0
            out = -out
        k += 1
    return -out if n > 1 else out


def kind(d, s):
    """Class labels as in split.py."""
    if not is_prime(d):
        return "comp"
    if s == (d - 1) // 2:
        return "breuer" if d % 8 == 5 and ord2(d) == d - 1 else "gv_odd"
    return "prime_o"


# ---------- the real T's ----------

def distinct_T(d):
    """One (T, f) per reciprocal pair of irreducible factors f of Phi_d over GF(2)."""
    phi = nmod_poly([int(c) % 2 for c in fmpz_poly.cyclotomic(d).coeffs()], 2)
    _, factors = phi.factor()
    out, seen = [], set()
    for f, _ in factors:
        recip = nmod_poly(list(reversed(f.coeffs())), 2)
        if str(recip) in seen:
            continue
        seen.add(str(f))
        out.append(((X + X.pow_mod(d - 1, f)) % f, f))
    return out


def short_primes(d, s, qs):
    """Tested primes q at which every T of Phi_d is a q-th power."""
    ts = distinct_T(d)
    n = 2 ** s - 1
    return [q for q in qs if all(t.pow_mod(n // q, f) == ONE for t, f in ts)], len(ts)


# ---------- the null model ----------

def exact_degree_share(s, Q):
    """Share of elements of exact degree s in GF(2^s) that are Q-th powers (Q squarefree, Q | 2^s - 1)."""
    n = 2 ** s - 1
    num = den = 0
    for j in range(1, s + 1):
        if s % j == 0:
            mu = mobius(s // j)
            if mu:
                num += mu * gcd(2 ** j - 1, n // Q)
                den += mu * (2 ** j - 1)
    return num / den


EXACT_S = 60


def p_short(s, m, qs, tiny=1e-18):
    """P(some tested q has all m independent exact-degree elements being q-th powers).

    For s > EXACT_S the proper subfields hold under 2^(1 - s/2) of the field, so exact degree is irrelevant and a
    uniform element's exponent is independent mod distinct primes: P = 1 - prod_q (1 - q^-m). For small s, use
    inclusion-exclusion over sets of tested primes with the exact-degree shares (few primes divide 2^s - 1 then;
    for large s with many small primes, e.g. s = 420, inclusion-exclusion would not finish).
    """
    if s > EXACT_S:
        keep = 1.0
        for q in qs:
            keep *= 1 - float(q) ** -m
        return 1 - keep
    total = 0.0

    def walk(start, Q, sign):
        nonlocal total
        for i in range(start, len(qs)):
            Q2 = Q * qs[i]
            term = exact_degree_share(s, Q2) ** m
            if term < tiny:
                continue  # supersets are smaller still
            total += sign * term
            walk(i + 1, Q2, -sign)

    walk(0, 1, 1)
    return total


def count_distribution(ps):
    """Exact distribution of a sum of independent Bernoulli(p)."""
    dist = [1.0]
    for p in ps:
        new = [0.0] * (len(dist) + 1)
        for k, v in enumerate(dist):
            new[k] += v * (1 - p)
            new[k + 1] += v * p
        dist = new
    return dist


def summarize(name, real, ps):
    dist = count_distribution(ps)
    mean = sum(ps)
    cdf = sum(dist[: real + 1])
    sd = sum(p * (1 - p) for p in ps) ** 0.5
    print(f"{name:14s} n={len(ps):4d}  real short {real:3d}  null mean {mean:6.1f} (sd {sd:4.1f})  "
          f"ratio {real / mean if mean else float('nan'):.2f}  P(null <= real) {cdf:.3f}")


if __name__ == "__main__":
    dmin, dmax = int(sys.argv[1]), int(sys.argv[2])
    qmax = int(sys.argv[3]) if len(sys.argv) > 3 else 100000
    primes = [q for q in primes_upto(qmax) if q > 2]
    order = {q: ord2(q) for q in primes}

    rows = []
    with open(f"units_{dmin}_{dmax}.txt", "w") as out:
        out.write("# d s kind m short_at_q p_short_null\n")
        for d in range(dmin | 1, dmax + 1, 2):
            if d < 3:
                continue
            s = suborder(d)
            qs = [q for q in primes if s % order[q] == 0]
            shorts, m = short_primes(d, s, qs)
            p = p_short(s, m, qs)
            k = kind(d, s)
            rows.append((d, s, k, m, shorts, p))
            out.write(f"{d} {s} {k} {m} {','.join(map(str, shorts)) or '-'} {p:.6g}\n")
            out.flush()

    print(f"units: odd d in {dmin}..{dmax}; tested primes q <= {qmax}")
    for k in ["breuer", "gv_odd", "prime_o", "comp"]:
        sel = [r for r in rows if r[2] == k]
        summarize(k, sum(1 for r in sel if r[4]), [r[5] for r in sel])
    sel = [r for r in rows if r[2] != "breuer"]
    summarize("ALL BUT BREUER", sum(1 for r in sel if r[4]), [r[5] for r in sel])
    br = [r for r in rows if r[2] == "breuer"]
    print(f"breuer class short at 3: {sum(1 for r in br if 3 in r[4])} of {len(br)} "
          f"(null 1/3 -> {len(br) / 3:.1f}; Breuer's heuristic ~44% -> {0.44 * len(br):.1f})")
    print("short primes d outside breuer:", [r[0] for r in rows if r[4] and r[2] in ("gv_odd", "prime_o")])
