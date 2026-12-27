"""Do known relations among cyclotomic units explain why one Phi_d's T's are q-th powers together? (2026-12-27)

Background (NOTES.md, fourth pass): held out, units d with m >= 2 distinct T's were short (every T a q-th power)
more often than a null that treats the T's as independent. This script tests one mechanism.

Algebra (established facts; the application here is mine):
  Fix alpha, a primitive d-th root of unity in GF(2^S), S = ord_d(2). For e | d put alpha_e = alpha^(d/e) and
  u(e, k) = 1 + alpha_e^k for k in (Z/e)^*. Rule 90's multiplier on the factor holding alpha^k is
  T_k = alpha^k + alpha^-k = alpha^-k * u(d, k)^2. Let chi be a character of GF(2^S)^* of order q, written
  additively (values in Z/q); y(e, k) = chi(u(e, k)), a = chi(alpha). Then:
    (F) Frobenius:   y(e, 2k) = 2 y(e, k)                        since u(e, 2k) = u(e, k)^2 in characteristic 2.
    (P) parity:      y(e, -k) = y(e, k) - k (d/e) a             since 1 + x^-1 = x^-1 (1 + x).
    (D) distribution (from prod_{i<p} (1 - x zeta_p^i) = 1 - x^p, the relation behind cyclotomic units):
        for a prime p | e with e' = e/p > 1 and each k' in (Z/e')^*,
          sum over k in (Z/e)^*, k = k' (mod e') of y(e, k)  =  y(e', k') - [p does not divide e'] y(e', k'/p),
        and for e = p prime:  sum over k in (Z/p)^* of y(p, k) = chi(Phi_p(1)) = chi(p mod 2) = 0.
    (Z) subfields:   chi is trivial on GF(2^S_e)^* (S_e = ord_e(2)) iff v_q(2^S_e - 1) < v_q(2^S - 1);
                     then y(e, .) = 0. Likewise a = 0 unless v_q(d) = v_q(2^S - 1).
  x(k) = chi(T_k) = -k a + 2 y(d, k); d is short at q iff x(k) = 0 for every k.
  For odd q, (D) and (P) generate all relations among cyclotomic units up to 2-torsion (Bass; Ennola's extra
  relations have order 2), so they are the natural candidates. (F) is special to the prime above 2.

Relation-aware null: the vector of all y's (and a) is uniform over the solutions of (F), (P), (D), (Z) over GF(q).
Then P(short at q) = q^-(r2 - r1), with r1 = rank of the constraints and r2 = rank with x = 0 added (0 if
inconsistent). The independence null (holdout.py) is q^-m.

Usage:
  python3 relations.py check DMIN DMAX            verify (F),(P),(D) on the real y's and that the system agrees
                                                  with holdout.py's short flags (q in {3,5,7,31,73})
  python3 relations.py null DMIN DMAX [QMAX]      per-unit relation-aware P(short), written to rel_DMIN_DMAX.txt
"""
import sys
from math import gcd
from flint import nmod_poly, fmpz_poly

from holdout import primes_upto, ord2, suborder, kind, distinct_T, short_primes

X = nmod_poly([0, 1], 2)
ONE = nmod_poly([1], 2)


# ---------- small number theory ----------

def divisors(n):
    return [k for k in range(1, n + 1) if n % k == 0]


def prime_factors(n):
    out, k = [], 2
    while k * k <= n:
        if n % k == 0:
            out.append(k)
            while n % k == 0:
                n //= k
        k += 1
    return out + ([n] if n > 1 else [])


def units(n):
    return [k for k in range(1, n) if gcd(k, n) == 1]


def ordmod(n):
    """Multiplicative order of 2 mod odd n > 1."""
    k, x = 1, 2 % n
    while x != 1:
        k, x = k + 1, (2 * x) % n
    return k


def vq(n, q):
    v = 0
    while n % q == 0:
        n, v = n // q, v + 1
    return v


_VJ = {}


def v_q_mersenne(S, q, j):
    """v_q(2^S - 1) for odd prime q with ord_q(2) = j, by lifting the exponent: v_q(2^j - 1) + v_q(S / j)."""
    if S % j:
        return 0
    if q not in _VJ:
        _VJ[q] = vq(2 ** j - 1, q)
    return _VJ[q] + vq(S // j, q)


# ---------- the linear system over GF(q) ----------

class System:
    """Variables y(e, r) for orbit representatives r of <2> on (Z/e)^*, plus 'a'. Rows are dicts var -> coeff,
    with the key 1 for the constant term (rows mean sum = 0)."""

    def __init__(self, d, q):
        self.d, self.q = d, q
        self.S = ordmod(d)
        j = ord2(q)
        vS = v_q_mersenne(self.S, q, j)
        assert vS >= 1, "q must divide 2^S - 1"
        self.divs = [e for e in divisors(d) if e > 1]
        self.live = {e: v_q_mersenne(ordmod(e), q, j) >= vS for e in self.divs}   # (Z)
        self.a_live = vq(d, q) == vS
        # orbit representatives and the exponent i with k = 2^i r (mod e)
        self.rep = {}
        for e in self.divs:
            table, oe = {}, ordmod(e)
            for k in units(e):
                if k not in table:
                    x = k
                    for i in range(oe):
                        table[x] = (k, i)
                        x = (2 * x) % e
            self.rep[e] = table
        self.rows = []

    # expressions
    def y(self, e, k):
        if not self.live[e]:
            return {}
        r, i = self.rep[e][k % e]
        return {(e, r): pow(2, i, self.q)}

    def a(self, coeff=1):
        """chi(alpha), times coeff. If alpha is not a q-th power, scale chi so that chi(alpha) = 1 (a constant)."""
        c = coeff % self.q
        if not self.a_live or c == 0:
            return {}
        return {1: c}

    def add(self, *terms):
        row = {}
        for sign, expr in terms:
            for v, c in expr.items():
                row[v] = (row.get(v, 0) + sign * c) % self.q
        row = {v: c for v, c in row.items() if c}
        self.rows.append(row)

    def build(self):
        d, q = self.d, self.q
        for e in self.divs:
            for k in units(e):
                # (P): y(e,-k) - y(e,k) + k (d/e) a = 0
                self.add((1, self.y(e, -k)), (-1, self.y(e, k)), (1, self.a(k * (d // e))))
            for p in prime_factors(e):
                e2 = e // p
                if e2 == 1:
                    self.add(*[(1, self.y(e, k)) for k in units(e)])
                    continue
                pinv = pow(p, -1, e2) if e2 % p else None
                for k2 in units(e2):
                    terms = [(1, self.y(e, k)) for k in range(k2, e, e2) if gcd(k, e) == 1]
                    terms.append((-1, self.y(e2, k2)))
                    if pinv is not None:
                        terms.append((1, self.y(e2, k2 * pinv)))
                    self.add(*terms)
        return self

    def targets(self):
        """Rows x(k) = 0 for each orbit representative k of (Z/d)^*."""
        reps = sorted({r for r, _ in self.rep[self.d].values()})
        return [{v: c for v, c in self._sum([(-1, self.a(k)), (2, self.y(self.d, k))]).items() if c} for k in reps]

    def _sum(self, terms):
        row = {}
        for sign, expr in terms:
            for v, c in expr.items():
                row[v] = (row.get(v, 0) + sign * c) % self.q
        return row


def rank_mod(rows, q):
    """Rank of a list of sparse rows over GF(q), and whether the constant column (key 1) is in the span of the
    others (consistent). Returns (rank_without_constant, consistent)."""
    pivots = {}   # var -> normalized row
    consistent = True
    order = []
    for row in rows:
        row = dict(row)
        while True:
            vs = [v for v in row if v != 1 and row[v]]
            if not vs:
                if row.get(1, 0):
                    consistent = False
                break
            v = min(vs, key=str)
            if v in pivots:
                c = row[v]
                for w, cw in pivots[v].items():
                    row[w] = (row.get(w, 0) - c * cw) % q
                row = {w: cw for w, cw in row.items() if cw}
            else:
                inv = pow(row[v], -1, q)
                pivots[v] = {w: (cw * inv) % q for w, cw in row.items()}
                order.append(v)
                break
    return len(pivots), consistent


def p_short_rel(d, q):
    """Relation-aware null probability that every T of Phi_d is a q-th power."""
    sysm = System(d, q).build()
    r1, ok1 = rank_mod(sysm.rows, q)
    assert ok1, (d, q)
    r2, ok2 = rank_mod(sysm.rows + sysm.targets(), q)
    return 0.0 if not ok2 else float(q) ** -(r2 - r1)


# ---------- checking against the real field ----------

def real_values(d, q):
    """The real y(e, k) and a, via one irreducible factor F of Phi_d (alpha = x mod F), as discrete logs in Z/q."""
    phi = nmod_poly([int(c) % 2 for c in fmpz_poly.cyclotomic(d).coeffs()], 2)
    _, factors = phi.factor()
    F = factors[0][0]
    S = F.degree()
    n = (2 ** S - 1) // q
    w = None
    raw = {}
    for e in divisors(d):
        if e == 1:
            continue
        for k in units(e):
            raw[(e, k)] = (ONE + X.pow_mod(k * (d // e), F)).pow_mod(n, F)
    raw["a"] = X.pow_mod(n, F)
    for v in raw.values():
        if v != ONE:
            w = v
            break
    if w is None:
        return {key: 0 for key in raw}
    logs, p = {}, ONE
    for i in range(q):
        logs[str(p)] = i
        p = (p * w) % F
    return {key: logs[str(v)] for key, v in raw.items()}


def check(dmin, dmax, qs=(3, 5, 7, 31, 73)):
    bad = tested = agree = 0
    for d in range(dmin | 1, dmax + 1, 2):
        S = ordmod(d)
        s = suborder(d)
        for q in qs:
            if (2 ** S - 1) % q or (2 ** s - 1) % q:
                continue
            vals = real_values(d, q)
            sysm = System(d, q).build()
            a_val = vals["a"]
            # (Z) and normalization: the system sets chi(alpha) = 1 when alpha is not a q-th power.
            if sysm.a_live:
                assert a_val != 0, (d, q)
                scale = pow(a_val, -1, q)
            else:
                assert a_val == 0, (d, q)
                scale = 1
            def val(v):
                if v == 1:
                    return 1
                e, r = v
                return (vals[(e, r)] * scale) % q
            for e in sysm.divs:
                if not sysm.live[e]:
                    assert all(vals[(e, k)] == 0 for k in units(e)), ("Z fails", d, q, e)
            for row in sysm.rows:
                tested += 1
                if sum(c * val(v) for v, c in row.items()) % q:
                    bad += 1
                    print("relation fails", d, q, row)
            real_short = q in short_primes(d, s, [q])[0]
            sys_short = all(sum(c * val(v) for v, c in t.items()) % q == 0 for t in sysm.targets())
            agree += real_short == sys_short
            if real_short != sys_short:
                print("short flag mismatch", d, q, real_short, sys_short)
    print(f"checked {tested} relation rows on real values: {bad} failures; short-flag agreements: {agree}")


def null(dmin, dmax, qmax=100000):
    primes = [q for q in primes_upto(qmax) if q > 2]
    order = {q: ord2(q) for q in primes}
    out = open(f"rel_{dmin}_{dmax}.txt", "w")
    out.write("# d s kind m q:p_indep:p_rel ... (only q with p_rel != p_indep or q <= 127) | p_short_indep p_short_rel\n")
    for d in range(dmin | 1, dmax + 1, 2):
        if d < 3:
            continue
        s = suborder(d)
        m = len(distinct_T(d))
        qs = [q for q in primes if s % order[q] == 0]
        keep_i = keep_r = 1.0
        parts = []
        for q in qs:
            pi = float(q) ** -m
            pr = p_short_rel(d, q)
            keep_i *= 1 - pi
            keep_r *= 1 - pr
            if q <= 127 or abs(pr - pi) > 1e-15:
                parts.append(f"{q}:{pi:.4g}:{pr:.4g}")
        out.write(f"{d} {s} {kind(d, s)} {m} {' '.join(parts)} | {1 - keep_i:.6g} {1 - keep_r:.6g}\n")
        out.flush()
    out.close()


if __name__ == "__main__":
    cmd, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    if cmd == "check":
        check(lo, hi)
    else:
        null(lo, hi, int(sys.argv[4]) if len(sys.argv) > 4 else 100000)
