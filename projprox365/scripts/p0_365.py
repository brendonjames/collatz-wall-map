# Build 365 P0/E2: exact, term-by-term evaluation of the divisor-proximity height inequality on (P^(w-1), D),
# D = the w coordinate hyperplanes + the sum hyperplane, S = {2, 3, inf}, at {2,3}-unit points.
# Every quantity is a {2,3}-unit, so every log is exactly alpha*log2 + beta*log3 + (inf part as an exact integer log).
# We carry logs as exact triples: (c2, c3, N) meaning c2*log 2 + c3*log 3 + log N  (N a positive integer, 1 if absent).
import sys, json
from fractions import Fraction
def v(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
class L:   # exact log: c2 log2 + c3 log3 + sum of log(N_i) with integer multiplicities (kept as a dict)
    def __init__(s, c2=0, c3=0, N=None): s.c2, s.c3, s.N = Fraction(c2), Fraction(c3), dict(N or {})
    def __add__(s, o):
        N = dict(s.N)
        for k, m in o.N.items(): N[k] = N.get(k, 0) + m
        return L(s.c2 + o.c2, s.c3 + o.c3, {k: m for k, m in N.items() if m})
    def __neg__(s): return L(-s.c2, -s.c3, {k: -m for k, m in s.N.items()})
    def __sub__(s, o): return s + (-o)
    def scale(s, k): return L(s.c2 * k, s.c3 * k, {a: m * k for a, m in s.N.items()})
    def norm(s):
        # fold integers N into c2, c3 when they are {2,3}-units, so equal logs compare equal
        c2, c3, N = s.c2, s.c3, {}
        for a, m in s.N.items():
            x = a; e2 = v(x, 2); x >>= e2; e3 = v(x, 3); x //= 3 ** e3
            c2 += e2 * m; c3 += e3 * m
            if x != 1: N[x] = N.get(x, 0) + m
        return (c2, c3, tuple(sorted((k, m) for k, m in N.items() if m)))
def logabs(n): return L(N={abs(n): 1})
def logabs_p(n, p):   # log |n|_p = -v_p(n) log p
    return L(c2=-v(n, 2)) if p == 2 else L(c3=-v(n, 3))
def check(X, Ssum):
    """X: coordinates (positive {2,3}-units), with sum(X) == Ssum (a {2,3}-unit). Returns dict of exact terms."""
    assert sum(X) == Ssum
    w = len(X)
    # norms ||X||_v = max_i |X_i|_v
    ninf = logabs(max(X))
    n2 = max((logabs_p(x, 2) for x in X), key=lambda t: t.c2)     # max of 2^-v2
    n3 = max((logabs_p(x, 3) for x in X), key=lambda t: t.c3)
    # height: the coordinates are S-units, so only v in S contributes; ||X||_v = 1 elsewhere
    h = ninf + n2 + n3
    vals = list(X) + [Ssum]                                        # H_i(X) = X_i, H_sum(X) = sum
    m = L()
    for Hx in vals:
        m = m + (ninf - logabs(Hx)) + (n2 - logabs_p(Hx, 2)) + (n3 - logabs_p(Hx, 3))
    hK = h.scale(-w)                                               # canonical bundle of P^(w-1) is O(-w)
    lhs = m + hK
    return dict(w=w, h=h.norm(), m_is_wplus1_h=(m.norm() == h.scale(w + 1).norm()), lhs_is_h=(lhs.norm() == h.norm()),
                n2_is_1=(n2.norm() == L().norm()), n3_is_1=(n3.norm() == L().norm()))
if __name__ == '__main__':
    out = []; bad = 0
    def say(s): out.append(s); print(s, flush=True)
    cases = []
    # true #406 points: n = 0 (w = 1: 1 = 1), n = 2 (1 + 3 = 4), n = 8 (1 + 3 + 9 + 243 = 256)
    for n in (0, 2, 8):
        x, tr = 2 ** n, []
        while x: tr.append(x % 3); x //= 3
        assert all(t in (0, 1) for t in tr)
        cases.append((f'#406 n = {n}', [3 ** i for i, t in enumerate(tr) if t], 2 ** n))
    # synthetic mixed {2,3}-unit points with sum a power of 2
    import random
    rng = random.Random(365)
    for k in range(200):
        terms = [1] + [2 ** rng.randrange(0, 30) * 3 ** rng.randrange(0, 30) for _ in range(rng.randrange(1, 12))]
        s = sum(terms); n = s.bit_length()
        terms.append(2 ** n - s)                       # complete to 2^n with one more positive integer...
        if terms[-1] == 0: continue
        r = terms[-1]; e2 = v(r, 2); r2 = r >> e2; e3 = v(r2, 3)
        if r2 // 3 ** e3 != 1:                           # ...kept only when it is itself a {2,3}-unit
            continue
        cases.append((f'synthetic {k}', terms, 2 ** n))
    # greedy positive decompositions are checked in e1_365.py with this same function
    for name, X, S in cases:
        r = check(X, S)
        ok = r['m_is_wplus1_h'] and r['lhs_is_h'] and r['n2_is_1'] and r['n3_is_1']
        bad += not ok
        if name.startswith('#406') or not ok: say(f'{name}: w = {r["w"]}, h = {r["h"]}, ||X||_2 = ||X||_3 = 1: {r["n2_is_1"] and r["n3_is_1"]}, m_S = (w+1)h: {r["m_is_wplus1_h"]}, m_S + h_K = +1 h: {r["lhs_is_h"]}')
    say(f'checked {len(cases)} points ({len(cases) - 3} synthetic mixed-unit ones that close exactly to a power of 2): {bad} errors')
    open('/mnt/project-files/projprox365/raw/P0_identities.txt', 'w').write('\n'.join(out) + '\n')
