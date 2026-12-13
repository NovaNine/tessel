"""Write the compact data the "lineup" figure needs (site/src/static/data/rule90-lineup.json).

The figure draws one strip of odd widths 3..NMAX marked by whether rule 90 falls short of its bound there. One
strip is real. The others are fresh random worlds from the exact-degree null model in exact_degree.py (T uniform among
the elements that generate each factor's field), drawn in the browser. To do that without big integers, everything is stored as prime exponents:

  widths : [[n, s, deficit], ...]           real data, from out_NMAX.txt
  divs   : {n: [d, ...]}                    odd divisors d >= 3 of n
  fields : {d: [s_f, ...]}                  one entry per factor of Phi_d (reciprocal pairs counted once)
  vq     : {s: [[q, e], ...]}               2^s - 1 = prod q^e
  sub    : {s: [{q: v_q(2^k - 1)}, ...]}    one entry per maximal proper subfield GF(2^k) of GF(2^s), for the q above.
                                            Rule 90's T generates its field, so random draws that land in a proper
                                            subfield are redrawn (see exact_degree.py).

Width n falls short iff for some prime q | 2^s(n) - 1, every factor f of every Phi_d (d | n) has
v_q(order of T on f) < v_q(2^s(n) - 1). This file also checks that rule against the real table before writing.

Usage: python3 lineup_data.py factors_699.json out_699.txt ../../site/src/static/data/rule90-lineup.json
"""
import sys
import json

data = json.load(open(sys.argv[1]))
rows = [list(map(int, l.split())) for l in open(sys.argv[2])]
factors = {int(d): fs for d, fs in data["factors"].items()}
vq = {int(s): {int(p): e for p, e in pe.items()} for s, pe in data["mersenne"].items()}


def valuation(x, q):
    k = 0
    while x % q == 0:
        x, k = x // q, k + 1
    return k


def short_by_rule(n, s, factor_vals):
    """factor_vals: list of (s_f, {q: v_q(order_f)}) over all factors of all Phi_d, d | n."""
    for q, e in vq[s].items():
        if all(vals.get(q, 0) < e for _, vals in factor_vals):
            return True
    return False


def maximal_divisors(s):
    primes = [p for p in range(2, s + 1) if s % p == 0 and all(p % k for k in range(2, p))]
    return [s // p for p in primes]


# Check the exponent rule reproduces the real table.
for n, s, deficit, _ in rows:
    fv = []
    for d in range(3, n + 1, 2):
        if n % d == 0:
            for sf, df in factors[d]:
                fv.append((sf, {q: e - valuation(df, q) for q, e in vq[sf].items()}))
    assert short_by_rule(n, s, fv) == (deficit > 1), n

out = {
    "widths": [[n, s, deficit] for n, s, deficit, _ in rows],
    "divs": {n: [d for d in range(3, n + 1, 2) if n % d == 0] for n, _, _, _ in rows},
    "fields": {d: [sf for sf, _ in fs] for d, fs in factors.items()},
    "vq": {s: sorted(pe.items()) for s, pe in vq.items()},
    "sub": {s: [{q: valuation(2 ** k - 1, q) for q in pe} for k in maximal_divisors(s)] for s, pe in vq.items()},
}
json.dump(out, open(sys.argv[3], "w"), separators=(",", ":"))
print("ok:", len(rows), "widths; rule matches the real table")
