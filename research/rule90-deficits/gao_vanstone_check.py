"""Compare Gao & Vanstone (Math. Comp. 64, 1995), Table 1, with our rule 90 deficits.

Their table gives the index (2^n - 1)/ord(alpha) of alpha = gamma + gamma^-1, gamma a primitive (2n+1)-th
root of unity, for n <= 1200 where Construction II applies. On a ring of prime width p = 2n + 1 that is
rule 90's step, so their index should equal our deficit. Table transcribed from the authors' copy
(math.clemson.edu/~sgao/papers/GV95.pdf) via pdftotext, as "n:index" pairs; "?" marks their
incomplete factorizations.
Usage: python3 gao_vanstone_check.py   (reads gao_vanstone_table1.txt and out_699.txt)
"""
from pathlib import Path

here = Path(__file__).parent
gv = dict(tok.split(":") for tok in (here / "gao_vanstone_table1.txt").read_text().split())
ours = {}
for line in (here / "out_699.txt").read_text().splitlines():
    if line[:1].isdigit():
        width, s, deficit = (int(x) for x in line.split()[:3])
        ours[width] = (s, deficit)

checked, mismatches = 0, []
for n_str, index in gv.items():
    n = int(n_str)
    width = 2 * n + 1
    if width not in ours:
        continue
    checked += 1
    s, deficit = ours[width]
    if s != n or str(deficit) != index.rstrip("?"):
        mismatches.append((n, width, index, s, deficit))
print(f"{checked} table entries with width <= 699; mismatches: {mismatches or 'none'}")
