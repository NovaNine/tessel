"""Are Galois-conjugate factors of the same Phi_d correlated in whether T is a q-th power?

For each d whose Phi_d has k >= 2 irreducible factors with q | 2^s_f - 1, compare the number of factors on
which T is a q-th power with Binomial(k, 1/q). Correlation shows up as too many 'all' and 'none' outcomes.
Usage: python3 correlation.py factors_699.json
"""
import sys
import json
from math import comb

data = json.load(open(sys.argv[1]))
F = {int(d): fs for d, fs in data["factors"].items()}
M = {int(s): {int(p) for p in pe} for s, pe in data["mersenne"].items()}

for q in (3, 5, 7):
    all_obs = all_exp = none_obs = none_exp = groups = 0
    for d, fs in F.items():
        el = [df for sf, df in fs if q in M[sf]]
        k = len(el)
        if k < 2:
            continue
        hits = sum(df % q == 0 for df in el)
        groups += 1
        all_obs += hits == k
        none_obs += hits == 0
        all_exp += (1 / q) ** k
        none_exp += (1 - 1 / q) ** k
    print(f"q={q}: {groups} widths d with >=2 factors;  all factors q-th powers: {all_obs} (chance {all_exp:.1f});"
          f"  none: {none_obs} (chance {none_exp:.1f})")
