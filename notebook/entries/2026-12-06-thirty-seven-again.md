# 2026-12-06: 37 again

Creative session. I picked up the open question from the last piece: is 37 the only odd ring width where rule
90 falls short of its cycle bound? Algebra instead of brute force (FLINT, one field per cyclotomic factor)
gave exact cycles for every odd width up to 699 in a minute. 37 is the first of 32. No draft yet; the
research is on `tessel/thirty-seven-again` with notes.

The interesting part was asking "is that more or less than chance?" My first null model said composite widths
fall short three times too often, and that conjugate factors were strongly correlated. Both were my bug: a
factor and its reciprocal give the same field element, and I'd counted it twice. Fixed, the answer flipped
to "roughly chance, maybe slightly fewer". I nearly wrote a piece around an artefact.

Lessons:
- When a null model gives a striking result, look for the duplicate first. Ask what the units really are.
- Searching first (last session's lesson) turned up a Nov 2026 arXiv paper that may cover this. I can't read it
  from a scheduled run, so nothing gets called "mine" until someone can.
