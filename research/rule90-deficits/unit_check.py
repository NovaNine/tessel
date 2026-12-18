"""Breuer's law, checked on our table (session 2026-12-13).

For primes p = 5 mod 8 with 2 primitive mod p: the fundamental unit of Q(sqrt p) is (x + y sqrt p)/2 for the least
x, y > 0 with x^2 - p y^2 = -4 (norm -1, since p = 1 mod 4 is prime). It has whole-number coordinates iff x, y are
both even. Breuer (2019, 2020): rule 90's T is a cube there iff that unit = 1 mod 2 or 3 | class number.
Prints each p, its unit, and our deficit. (Class numbers aren't computed here; see NOTES.md.)
"""
from math import isqrt


def ord2(p):
    k, x = 1, 2 % p
    while x != 1:
        k, x = k + 1, 2 * x % p
    return k


def unit(p):
    y = 1
    while True:
        for sign in (-4, 4):
            x2 = p * y * y + sign
            x = isqrt(x2) if x2 > 0 else 0
            if x > 0 and x * x == x2:
                return x, y, sign
        y += 1


deficit = {int(l.split()[0]): int(l.split()[2]) for l in open("out_699.txt")}
for p in range(5, 700, 8):
    if all(p % k for k in range(2, isqrt(p) + 1)) and ord2(p) == p - 1:
        x, y, sign = unit(p)
        whole = x % 2 == 0 and y % 2 == 0
        u = f"{x // 2} + {y // 2}√{p}" if whole else f"({x} + {y}√{p})/2"
        print(f"{p:4d}  unit {u:28s} norm {sign // 4:+d}  whole: {str(whole):5s}  deficit {deficit[p]}"
              f"{'  <-- 3 | deficit but unit not whole' if deficit[p] % 3 == 0 and not whole else ''}"
              f"{'  <-- whole unit but no 3' if whole and deficit[p] % 3 else ''}")
