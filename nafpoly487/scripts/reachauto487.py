#!/usr/bin/env python3
"""reachauto487.py -- exact masked reach mod 2^n + 1 for EVERY even n, via a carry automaton (library + CLI).
Question: how many residues v mod F = 2^n + 1 are sums of exactly r powers of 2 (exponents mod 2n) whose number of odd
exponents lies in MASK?  Since 2^(x+n) = -2^x and n is even, a term is a signed power at position x mod n, and its parity
is the parity of that position.
Carry lemma (proved in build487.md): sum_i d_i 2^i == 0 (mod 2^n + 1) iff integers c_0..c_{n-1} exist with
  d_0 = 2 c_0 + c_{n-1},  d_i = 2 c_i - c_{i-1}  (i >= 1).
With d_i = (#plus terms at i) - (#minus terms at i) - b_i (b = n-bit binary word of v in [0, 2^n)) every |d_i| <= r + 1,
so every |c_i| <= r + 1 and |k| = |c_{n-1}| <= r.  'v reachable' is accepted by a finite nondeterministic automaton that
reads b two bits at a time, state (k, c, terms used, odd terms used); start c_{-1} = -k; accept iff c_{n-1} = k, terms = r,
odd count in MASK.  Determinise (subset construction), drop states that cannot reach acceptance, minimise.
Then #accepted n-bit words = s M^m 1_acc (n = 2m) exactly, for every m.  Residue 2^n == -1 is added separately: it is
reachable iff 1 is (negation keeps every mask); 1's word is (1,0)(0,0)^(m-1).
CLI: reachauto487.py r MASK NMAX  -> prints values"""
import sys, itertools
sys.dont_write_bytecode = True
def build(r, MASK):
    CB = r + 1
    def step(state, bit, par):
        k, c, t, o = state; res = []
        for p in range(r - t + 1):
            for q in range(r - t - p + 1):
                x = p - q - bit + c
                if x % 2: continue
                c2 = x // 2
                if abs(c2) > CB: continue
                res.append((k, c2, t + p + q, o + (p + q) * par))
        return res
    starts = frozenset((k, -k, 0, 0) for k in range(-r, r + 1))
    acc = lambda S: any(c == k and t == r and (MASK >> o) & 1 for (k, c, t, o) in S)
    idx = {starts: 0}; Q = [starts]; trans = []; i = 0
    while i < len(Q):
        S = Q[i]; row = []
        for b0, b1 in itertools.product((0, 1), repeat=2):   # symbol index 2*b0 + b1
            S1 = set()
            for s in S: S1.update(step(s, b0, 0))
            S2 = set()
            for s in S1: S2.update(step(s, b1, 1))
            S2 = frozenset(S2)
            if S2 not in idx: idx[S2] = len(Q); Q.append(S2)
            row.append(idx[S2])
        trans.append(row); i += 1
    A = [acc(S) for S in Q]
    return trans, A
def minimise(trans, A):
    n = len(trans)
    # co-accessible states (can reach acceptance); the rest merge into one dead class
    rev = [[] for _ in range(n)]
    for s in range(n):
        for t in trans[s]: rev[t].append(s)
    good = set(s for s in range(n) if A[s]); stack = list(good)
    while stack:
        t = stack.pop()
        for s in rev[t]:
            if s not in good: good.add(s); stack.append(s)
    cls = [(1 if A[s] else 0) if s in good else 2 for s in range(n)]
    while True:
        sig = {}; new = []
        for s in range(n):
            key = (cls[s], tuple(cls[t] for t in trans[s])); new.append(sig.setdefault(key, len(sig)))
        if len(sig) == len(set(cls)): break
        cls = new
    k = max(cls) + 1; T = [None] * k; AA = [False] * k
    for s in range(n): T[cls[s]] = [cls[t] for t in trans[s]]; AA[cls[s]] = A[s]
    return T, AA, cls[0]
def values(T, AA, s0, mmax):
    """exact A(m) for m = 1..mmax (Python ints) plus the indicator for the residue -1"""
    k = len(T); vec = [0] * k; vec[s0] = 1; out = {}
    one = T[s0][2]
    for m in range(1, mmax + 1):
        nv = [0] * k
        for s, c in enumerate(vec):
            if c:
                for t in T[s]: nv[t] += c
        vec = nv
        if m > 1: one = T[one][0]
        out[2 * m] = sum(c for s, c in enumerate(vec) if AA[s]) + (1 if AA[one] else 0)
    return out
if __name__ == '__main__':
    r, MASK, NMAX = map(int, sys.argv[1:4])
    tr, A = build(r, MASK); T, AA, s0 = minimise(tr, A)
    print(f'r={r} mask={MASK}: subset DFA {len(tr)} states, minimal {len(T)}')
    print(values(T, AA, s0, NMAX // 2))
