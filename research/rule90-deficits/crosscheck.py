"""Independent check of holdout.py's "short at q" flags (session 2026-12-20).

holdout.py factors Phi_d, keeps one factor per reciprocal pair, and tests each T separately. Here, no factoring:
T = x + x^(d-1) is a q-th power on *every* factor of Phi_d iff T^((2^s-1)/q) = 1 mod Phi_d itself (CRT).
Usage: python3 crosscheck.py units_FILE q1,q2,...
"""
import sys
from flint import nmod_poly, fmpz_poly

X, ONE = nmod_poly([0, 1], 2), nmod_poly([1], 2)
qs = list(map(int, sys.argv[2].split(",")))
bad = checked = 0
for line in open(sys.argv[1]):
    if line.startswith("#"):
        continue
    d, s, _, _, sh, _ = line.split()
    d, s = int(d), int(s)
    flagged = set() if sh == "-" else set(map(int, sh.split(",")))
    phi = nmod_poly([int(c) % 2 for c in fmpz_poly.cyclotomic(d).coeffs()], 2)
    t = (X + X.pow_mod(d - 1, phi)) % phi
    for q in qs:
        if (2 ** s - 1) % q:
            continue
        checked += 1
        if (t.pow_mod((2 ** s - 1) // q, phi) == ONE) != (q in flagged):
            bad += 1
            print("MISMATCH", d, q)
print(f"checked {checked} (d, q) pairs, {bad} mismatches")
