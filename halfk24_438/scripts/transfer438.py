#!/usr/bin/env python3
"""Build 438 E1a: the 1.4802 prefactor from a finite cell-state transfer approximation.
Cell state of a node (r, m): relative top x = B/D (bottom pinned at 0, half-open). Letter 0: x' = min(3x, 1)/2; letter 1
legal iff 3x > 1, then x' = (3x - 1)/2.  N_n(x) = # legal letter words of length n from x; C(x) = lim N_n(x) / (3/2)^n.
Fair-coin tree from a node in state x (free child's letter a coin, paid child's the other): its weight generating function
is Psi_x(rho) = sum_n ((1 + rho)/2)^n N_n(x), so [rho^j] Psi_x -> 4 C(x) 3^j.
Approximation A(K0): every integer of weight <= K0 follows its TRUE letters (exact tree); every birth of weight K0 + 1 and
everything below it follows fair coins from the birth's exact cell state.  Then nodes(K)/(4 3^(K-1)) -> P(K0) =
3^-K0 * sum over alive births of weight K0 + 1 of C(x_birth).  A(0) is the pure coin model from the root, P = C(1/4).
usage: transfer438.py K0max NDEPTH"""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
sys.setrecursionlimit(100000)
K0MAX, ND = int(sys.argv[1]), int(sys.argv[2])
memo = {}
def N(x, n):
    if n == 0: return 1
    v = memo.get((x, n))
    if v is not None: return v
    v = N(min(3 * x, Fr(1)) / 2, n - 1)
    if 3 * x > 1: v += N((3 * x - 1) / 2, n - 1)
    memo[(x, n)] = v; return v
Cm = {}
def C(x):
    if x not in Cm: Cm[x] = (Fr(N(x, ND)) / Fr(3, 2) ** ND, Fr(N(x, ND - 6)) / Fr(3, 2) ** (ND - 6))
    return Cm[x]
def walk(k, B, t):
    """run from state (k, B) at step t to death; return T and the list of states (k_s, B_s) for s = t..T-1"""
    st = []
    while True:
        D = 1 << (t + 1); e = k & 1; st.append((k, B))
        if e and 3 * B <= D: return t + 1, st
        B = min(3 * B - (D if e else 0), D); k = (3 * k + e) >> 1; t += 1
births = {K: [] for K in range(1, K0MAX + 2)}; nodes = {K: 0 for K in range(1, K0MAX + 1)}
def dfs(r, w, k, B, t, tb):
    """integer r of weight w, state (k, B) at step t (t = tb + 1 for children, 0 for the root)"""
    T, st = walk(k, B, t)
    for m in range(tb + 1, T):            # nodes (r, m), m in (tb, T-1]
        nodes[w] += 1
        km, Bm = st[m - t]; D = 1 << (m + 1)
        kc = km + 3 ** m; e = kc & 1      # paid child r + 2^m: letter at step m
        if e and 3 * Bm <= D: continue    # born dead
        Bc = min(3 * Bm - (D if e else 0), D)
        births[w + 1].append(Fr(Bc, 2 * D))
        if w < K0MAX: dfs(r + (1 << m), w + 1, (3 * kc + e) >> 1, Bc, m + 1, m)
dfs(1, 1, 1, 1, 0, 0)
print(f"== transfer approximation, C(x) from N_{ND}(x)/(3/2)^{ND} (and depth {ND - 6} for a convergence bar)")
print("exact node counts (must equal 387):", [nodes[K] for K in range(1, K0MAX + 1)])
c0 = C(Fr(1, 4))
print(f"A(0) pure coin model from the root (state x = 1/4 after the first letter): P = C(1/4) = {float(c0[0]):.6f}   C(1/2) = {float(C(Fr(1,2))[0]):.8f} (= c_open)")
for K0 in range(1, K0MAX + 1):
    b = births[K0 + 1]
    P = sum(C(x)[0] for x in b) / 3 ** K0; P2 = sum(C(x)[1] for x in b) / 3 ** K0
    xs = len(set(b))
    print(f"A({K0}): births of weight {K0 + 1}: {len(b)} ({xs} distinct cell states)  P = {float(P):.6f}  (depth {ND - 6}: {float(P2):.6f})  "
          f"exact ratio nodes({K0})/(4 3^{K0 - 1}) = {nodes[K0] / (4 * 3 ** (K0 - 1)):.4f}")
print("387/388 target: 1.4802 (flat for K = 15..22)")
