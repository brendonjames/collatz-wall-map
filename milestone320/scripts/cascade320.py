# Exact "prime relay" engine for equations of the shape   C1 * (2^u + s1) = C2 * (q^v + s2)   (s = +1 or -1, u, v >= 1 unknown)
# where every prime p not dividing 2*q*C1*C2 must divide both sides or neither.
# State: u lies in a set of residues mod Lu, v in a set of residues mod Lv (exact, no sampling).
# A deduction uses one prime p: if every allowed u gives the same answer to "p | 2^u + s1", then v must give that same
# answer to "p | q^v + s2" (and vice versa). Each deduction is a finite, hand-checkable statement. Empty set = contradiction.
from math import gcd
from sympy import n_order, primerange
def lcm(a, b): return a * b // gcd(a, b)
def lift(S, L, M):          # residues mod L -> residues mod lcm(L, M)
    N = lcm(L, M); return {r + k * L for r in S for k in range(N // L)}, N
def ind(base, r, s, p):     # is p | base^r + s ?
    return (pow(base, r, p) + s) % p == 0
class Relay:
    def __init__(s, q, s1, s2, U, Lu, V, Lv, bad=(), cap=3_000_000):
        s.q, s.s1, s.s2 = q, s1, s2; s.U, s.Lu, s.V, s.Lv = set(U), Lu, set(V), Lv; s.bad = set(bad) | {2, q}; s.cap = cap; s.log = []
    def step(s, p):
        if p in s.bad: return False
        e2, eq = n_order(2, p), n_order(s.q, p)
        changed = False
        for side in (0, 1):
            if side == 0: A, LA, eA, bA, sA, B, LB, eB, bB, sB = s.U, s.Lu, e2, 2, s.s1, s.V, s.Lv, eq, s.q, s.s2
            else:         A, LA, eA, bA, sA, B, LB, eB, bB, sB = s.V, s.Lv, eq, s.q, s.s2, s.U, s.Lu, e2, 2, s.s1
            vals = {ind(bA, r, sA, p) for r in A} if LA % eA == 0 else None
            if vals is None or len(vals) != 1: continue
            want = vals.pop()
            NB = lcm(LB, eB)
            if (NB // LB) * len(B) > s.cap: continue
            B2, NB = lift(B, LB, eB); B2 = {r for r in B2 if ind(bB, r, sB, p) == want}
            # compress: if B2 is a union of full classes mod a smaller modulus, keep it as is (exactness first)
            if len(B2) != len(B) * (NB // LB):
                s.log.append((p, 'u->v' if side == 0 else 'v->u', want, e2, eq, NB, len(B2)))
                if side == 0: s.V, s.Lv = B2, NB
                else: s.U, s.Lu = B2, NB
                changed = True
                if not B2: return True
        return changed
    def run(s, primes, rounds=6):
        for _ in range(rounds):
            any_ch = False
            for p in primes:
                if s.step(p): any_ch = True
                if not s.U or not s.V: return 'CONTRADICTION'
            if not any_ch: break
        return f'open: u in {len(s.U)} classes mod {s.Lu}, v in {len(s.V)} classes mod {s.Lv}'
def smooth_primes(bound, maxord):
    out = []
    for p in primerange(3, bound):
        out.append(p)
    return out
