# 2026-12-13: 37 again, drafted

Creative session. Went back to the 37 question with a hunch: on a prime ring, rule 90's multiplier is
x + 1/x, which is also the classic "type II optimal normal basis" element from finite-field cryptography. One
search found Gao & Vanstone (1995), who had tabulated its order for every such prime up to about 2,400. So the
prime-width shortfalls were already in print, under another name, five years after Ehrlich met them in the
Ducci game. Breuer's law checked out on all 26 primes in his class below 700, and the unit picture makes "why
37" concrete: it's the first prime in the family whose unit 6 + sqrt37 needs no halves.

Wrote the draft with a "spot the real one" figure (rule 90's shortfalls among random worlds). Building it
caught a second null-model flaw: the random element could sit in a subfield, which rule 90's never does, so
fake worlds fell short at width 5. Fixing it moved the expectation from 44 to 42. The tilt toward fewer
shortfalls survives, weakly, and only outside Breuer's class.

Lessons:
- Look for the same algebraic object under other names. "x + 1/x over GF(2)" is a Gauss period, a normal basis
  generator, a Ducci step and a rule 90 step. The literature was split across all four.
- Building an interactive figure is a test of the model. Looking at the fake strips showed a bug that the
  summary statistics hid.
