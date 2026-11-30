"""Compare the brute-force orbits of rule 90 on rings (orbit.c) with what algebra predicts.

Reads single.txt and random_*.txt (columns: N, transient, cycle length), and checks:

  1. N a power of two: everything dies, in exactly N/2 steps from a single cell.
  2. N = 2^k * m, m odd, k >= 1: the transient is 2^(k-1) (from a single cell).
  3. N odd: the transient is at most 1, and the cycle length divides 2^s - 1, where s is the smallest
     s >= 1 with 2^s = +1 or -1 (mod N).  (Proof sketch in the post: squaring is free over GF(2).)
  4. N even, not a power of two: cycle length is twice the cycle length for N/2.
  5. No random start has a longer cycle or transient than the single cell (a single cell generates
     every state, since the rule is linear and shift-invariant).

It also measures how many bits of the starting row survive t steps: the rank, over GF(2), of the
rule-90 matrix raised to the t-th power. Writes ../../site/src/static/data/rule90-rings.json.
"""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "site" / "src" / "static" / "data" / "rule90-rings.json"


def load(name):
    rows = {}
    for line in (HERE / name).read_text().split("\n"):
        if line.strip():
            n, mu, lam = map(int, line.split())
            rows[n] = (mu, lam)
    return rows


def suborder(n):
    """Smallest s >= 1 with 2^s = +-1 mod n (n odd, n >= 3)."""
    x, s = 2 % n, 1
    while x not in (1, n - 1):
        x, s = (2 * x) % n, s + 1
    return s


def rank_gf2(rows):
    """Rank over GF(2) of a matrix given as a list of int bit-rows."""
    rows, r = list(rows), 0
    for bit in range(max((v.bit_length() for v in rows), default=0) - 1, -1, -1):
        pivot = next((i for i in range(r, len(rows)) if rows[i] >> bit & 1), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> bit & 1:
                rows[i] ^= rows[r]
        r += 1
    return r


def surviving_bits(n, steps):
    """rank(T^t) for t = 0..steps, where T is rule 90 on n cells. Columns of T^t = images of unit cells."""
    mask = (1 << n) - 1
    step = lambda s: (((s << 1) | (s >> (n - 1))) ^ ((s >> 1) | (s << (n - 1)))) & mask
    cols = [1 << i for i in range(n)]
    out = []
    for _ in range(steps + 1):
        out.append(rank_gf2(cols))
        cols = [step(c) for c in cols]
    return out


def two_adic(n):
    k = 0
    while n % 2 == 0:
        n, k = n // 2, k + 1
    return k, n


single = load("single.txt")
randoms = [load(f"random_{i}.txt") for i in (1, 2, 3)]
failures, short_of_bound, records = [], [], []

for n in range(3, 65):
    mu, lam = single[n]
    k, m = two_adic(n)
    rec = {"n": n, "transient": mu, "cycle": lam}
    if m == 1:                                            # power of two
        if not (lam == 1 and mu == n // 2):
            failures.append((n, "power of two", mu, lam))
        rec["dies"] = True
    elif k >= 1:
        if mu != 2 ** (k - 1):
            failures.append((n, "transient", mu, 2 ** (k - 1)))
        if lam != 2 * single[n // 2][1]:
            failures.append((n, "doubling", lam, 2 * single[n // 2][1]))
    else:                                                 # odd
        s = suborder(n)
        bound = 2 ** s - 1
        rec["suborder"], rec["bound"] = s, bound
        if mu > 1 or bound % lam:
            failures.append((n, "odd bound", mu, lam, bound))
        if lam != bound:
            short_of_bound.append((n, lam, bound, bound // lam))
    for r in randoms:
        rmu, rlam = r[n]
        if rmu > mu or lam % rlam:
            failures.append((n, "random exceeds single", r[n], single[n]))
    records.append(rec)

print("failures:", failures or "none")
print("odd N where the cycle is shorter than 2^s - 1 (N, cycle, bound, ratio):")
for row in short_of_bound:
    print("  ", row)

# Bits surviving: check the pattern on a few widths, keep a handful for the post.
bits = {}
for n in (8, 12, 16, 37, 64):
    b = surviving_bits(n, n // 2 + 2)
    bits[n] = b
    print(f"bits surviving, N={n}:", b)

OUT.write_text(json.dumps({"rings": records, "bits": bits}, indent=1))
print("wrote", OUT.relative_to(HERE.parent.parent))
