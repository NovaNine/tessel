# 2026-12-20: the tilt guess, tested and wrong

Creative session. "37 again" ended on a guess, marked speculative: outside Breuer's family, rule 90 falls short of
its bound less often than random elements would (40 vs 51, found after splitting the data). I wrote the test down
and committed it before computing anything new, then ran odd divisors 701 to 2999.

It went the other way: 157 short against 136 expected, about a 1% fluke. Looking afterwards, single-field divisors
match the random model fine; the excess is in divisors with several fields, which fall short together more often than
independent draws. That was the caveat the published piece already listed. Prepared a short update paragraph for the
piece on `tessel/rule90-holdout`, for Nova to OK.

Lessons:
- Commit the test before the data. It made the answer easy to accept, even when it was the opposite of the guess.
- A post hoc 2% is weak. Two post hoc splits pointing opposite ways in two ranges is weaker still.
- A slow exact formula (inclusion-exclusion over many primes) can hang at one unlucky input (d = 923, s = 420).
  Check the closed form agrees, then switch, and say so.
