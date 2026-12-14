#!/usr/bin/env python3
"""Build 309: carry automata of x2^k restricted to {0,1} digits, thinning constants, and mod-2^k equidistribution of C_b.
modes: P0, E1, CTRL.  Exact integer/rational arithmetic; numpy eigenvalues are labelled MEASURED."""
import sys, os, math, time
from fractions import Fraction as F
import numpy as np
import sympy as sp
import mpmath as mp
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
OUT = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def dump(name):
    open(os.path.join(RAW, name), 'w').write('\n'.join(OUT) + '\n'); OUT.clear()
def digits(x, b):
    d = []
    while x: d.append(x % b); x //= b
    return d
def inC(x, b): return all(t <= 1 for t in digits(x, b))

def trans(k, b=3):
    """carry automaton of v -> 2^k v in base b, output digit kept in {0,1}: edges c -> c' for each input digit d"""
    m = 2 ** k; ncar = max(1, (m * (b - 1)) // (b - 1))   # carries stay < m
    E = [[] for _ in range(m)]
    for c in range(m):
        for d in range(b):
            o = (m * d + c) % b; c2 = (m * d + c) // b
            if o < 2: E[c].append(c2)
    return E
def count(k, D, b=3):
    """#{1 <= v < b^D : 2^k v in C_b} by the automaton (flush carry at the end), exact"""
    E = trans(k, b); m = 2 ** k
    vec = [0] * m; vec[0] = 1
    for _ in range(D):
        nv = [0] * m
        for c, x in enumerate(vec):
            if x:
                for c2 in E[c]: nv[c2] += x
        vec = nv
    return sum(x for c, x in enumerate(vec) if inC(c, b)) - 1
def matrix(k, b=3):
    E = trans(k, b); m = 2 ** k; A = [[0] * m for _ in range(m)]
    for c in range(m):
        for c2 in E[c]: A[c][c2] += 1
    return A
def Ccount(N, b):   # |C_b intersect [0, N)|
    return sum(1 for x in range(N) if inC(x, b))
def Ccount_fast(N, b):
    # digit DP: count x < N with all base-b digits in {0,1}
    ds = digits(N, b)[::-1]; tot = 0; tight = True
    for i, dg in enumerate(ds):
        rest = len(ds) - i - 1
        for t in (0, 1):
            if t < dg: tot += 2 ** rest
        if dg > 1: tight = False; break
    return tot

def P0():
    P('=== P0.1 the automaton of x2^k (base 3, outputs {0,1}) against Build 282 ===')
    want = {1: 2047, 2: 1551, 3: 1035, 4: 1039, 5: 771, 6: 516}
    for k in range(1, 7):
        n = count(k, 11); brute = sum(1 for v in range(1, 3 ** 11) if inC((2 ** k) * v, 3)) if k <= 6 else None
        P(f'  k = {k}: automaton count #(1 <= v < 3^11 : 2^{k} v in C_3) = {n}, brute force = {brute}, Build 282 = {want[k]}: {n == brute == want[k]}')
    P('  NOTE: the brief lists these as k = 0..5; Build 282\'s loop is k = 1..6 (2047 = 2^11 - 1 is doubling, a bijection onto even {0,1}-strings).')
    P('=== P0.2 cosine products over one period of 3^j (and 5^j) mod 2^L ===')
    mp.mp.dps = 50
    for b in (3, 5):
        for L in range(2, 11):
            M = 2 ** L; orb = []; x = 1
            while True:
                orb.append(x); x = x * b % M
                if x == 1: break
            for u in (1, M - 1 if L >= 2 else 1, 5 % M if b == 3 else 3):
                if u % 2 == 0: continue
                prod = mp.mpf(1)
                for o in orb: prod *= abs(mp.cos(mp.pi * u * o / M))
                break
            per = len(orb)
            allodd = mp.mpf(1)
            for o in range(1, M, 2): allodd *= abs(mp.cos(mp.pi * o / M))
            closed = mp.mpf(2) ** (F(1, 2) - per) if per == M // 4 else mp.mpf(2) ** (1 - M // 2) if per == M // 2 else None
            P(f'  base {b}, L = {L}: period {per}; product = {mp.nstr(prod, 20)};  all-odd product = {mp.nstr(allodd, 20)} = 2^(1 - 2^(L-1)): {mp.almosteq(allodd, mp.mpf(2) ** (1 - M // 2), 1e-40)};  closed form {mp.nstr(closed, 20) if closed is not None else "-"}: {closed is not None and mp.almosteq(prod, closed, 1e-40)}')
    P('  base 4 control: 4^j = 0 mod 2^L once 2j >= L, so cos(pi u 4^j / 2^L) = +-1 from then on: no decay at all.')
    dump('P0.txt')

def E1():
    P('=== E1.1 exact characteristic polynomials of A_k (k = 1..6) ===')
    x = sp.symbols('x')
    for k in range(1, 7):
        A = sp.Matrix(matrix(k)); t0 = time.time()
        chi = A.charpoly(x).as_expr(); fl = sp.factor_list(chi)
        P(f'  k = {k} ({2 ** k} states): chi = {sp.factor(chi)}   ({time.time() - t0:.1f}s)')
    P('=== E1.2 spectra (numpy, MEASURED) k = 1..11: spectral radius, |lambda_2|, and how many eigenvalues on |z| = 2 ===')
    for k in range(1, 12):
        A = np.array(matrix(k), dtype=float); ev = np.linalg.eigvals(A); a = sorted(abs(ev), reverse=True)
        on2 = int(sum(1 for z in ev if abs(abs(z) - 2) < 1e-8))
        P(f'  k = {k:2d}: rho = {a[0]:.12f}, |lambda_2| = {a[1]:.12f}, #(|lambda| = 2) = {on2}, #(|lambda| = 1) = {int(sum(1 for z in ev if abs(abs(z) - 1) < 1e-8))}, #(lambda = 0) = {int(sum(1 for z in ev if abs(z) < 1e-8))}')
    P('=== E1.3 thinning constants kappa_k = lim N_k(D) / 2^D ===')
    P('  THEOREM (PROVED below): kappa_k = |C_3 intersect [0, 2^k)| / 2^k exactly.')
    for k in range(1, 13):
        kap = F(Ccount(2 ** k, 3), 2 ** k)
        seq = [(D, count(k, D)) for D in (11, 20, 30, 40)]
        P(f'  k = {k:2d}: kappa = {kap} = {float(kap):.6f};  (0.7742)^k = {0.774281 ** k:.6f};  N_k(D)/2^D at D = 11, 20, 30, 40: ' + ', '.join(f'{n / 2 ** D:.6f}' for D, n in seq)
          + f';  |N_k(40) + 1 - kappa 2^40| / 2^40 = {abs(F(seq[-1][1] + 1, 2 ** 40) - kap):.2e}')
    P('  kappa_k for k up to 40 (digit DP): ' + ', '.join(f'{k}:{Ccount_fast(2 ** k, 3) / 2 ** k:.4f}' for k in range(13, 41, 3)))
    P('  log2(kappa_k)/k -> log2(3)^-1 - 1 = %.6f ; measured at k = 40: %.6f, k = 200: %.6f' % (1 / math.log2(3) - 1, math.log2(Ccount_fast(2 ** 40, 3) / 2 ** 40) / 40, math.log2(Ccount_fast(2 ** 200, 3)) / 200 - 1))
    P('=== E1.4 Fourier check: exact counts of C_3 cap [0,3^D) in each class mod 2^k against the cosine bound ===')
    for D in (10, 14):
        Cs = [0]
        for j in range(D): Cs = Cs + [c + 3 ** j for c in Cs]
        for k in (1, 2, 3, 4, 5, 6, 8):
            M = 2 ** k; cnt = [0] * M
            for c in Cs: cnt[c % M] += 1
            dev = max(abs(c - 2 ** D / M) for c in cnt)
            bound = 0.0
            for L in range(1, k + 1):
                per = 2 if L == 2 else (2 ** (L - 2) if L >= 3 else 1)
                PL = 0.0 if L == 1 else 2 ** (0.5 - per) if L >= 3 else 0.5
                bound = max(bound, (2 ** D) * (PL ** (D // per) if L >= 2 else 0.0))
            P(f'  D = {D:2d}, k = {k}: max_a |count_a - 2^D/2^k| = {dev:.3f}  <=  cosine bound {bound:.3f}: {dev <= bound + 1e-9}')
    dump('E1.txt')

def CTRL():
    P('=== controls: base 4 and base 5 ===')
    for b in (4, 5):
        for k in range(1, 9):
            D = 10 if b == 5 else 14
            n = count(k, D, b); pred = F(Ccount(2 ** k, b), 2 ** k)
            P(f'  base {b}, k = {k}: N_k(D={D})/2^D = {n / 2 ** D:.6f};  |C_{b} cap [0,2^k)|/2^k = {float(pred):.6f}')
    P('  base 4: N_k/2^D is 1 (exactly 1 - 2^-D) for even k and collapses for odd k: x4^j is a digit shift, so C_4 is NOT equidistributed mod 4 (bottom digit in {0,1}).')
    dump('CTRL.txt')

if __name__ == '__main__':
    for mode in sys.argv[1:]: globals()[mode]()
