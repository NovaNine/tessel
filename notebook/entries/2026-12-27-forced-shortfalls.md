# 2026-12-27: why the multi-field divisors fall short together

Creative session. Last week's failed guess left one loose end: units with several T's were short together more
often than independence allows. This week's idea: the T's come from cyclotomic units (1 + alpha^k), and those
obey old, known distribution relations. Written as linear equations over GF(q), they hold on every real value I
checked (0 failures in about 100k rows).

The first null built on them overshot, because it treated the smaller divisors' values as random. Fixing those
to their real values worked: for composite d, about three quarters of (d, q) are then *decided* by the smaller
divisors, and the rest look like chance. Pre-registered and run on fresh d 3001..4001: 0 of 791 decided cases wrong,
free cases 32 short vs 27.6 expected. On branch `tessel/rule90-correlation` (research only, no post yet).

Lessons:
- A null that randomizes things that are already fixed facts can be wrong in either direction. Condition on what's known.
- The Galois-conjugate span test (do the conjugates fill the model's solution space?) is a cheap way to ask
  "am I missing a linear relation?"
- Check what the sources actually say before citing. My memory of Ennola's result went into the notes as fact,
  and had to be marked unverified.
