#!/usr/bin/env python3
"""Build 378 P0: the top-monomial parity of the skew digits of T_m(x) = x/2 (even), (m x + 1)/2 (odd).
N_t = #{0 <= x < 2^t : T_m^t(x) odd};  the coefficient of b_0...b_{t-1} in eps_t is N_t mod 2.
Reduction (PROVED in build378.md):  N_t = F_t (mod 2),  F_t = #{0 <= u < 2^(t-1) : floor((m u + (m+1)/2) / 2^(t-1)) odd}.
F_t is computed exactly by counting an arithmetic progression in each block [j 2^(t-1), (j+1) 2^(t-1)), j odd.
usage: degree378.py OUTFILE"""
import sys
import numpy as np

def F(m, t):
    if t == 0: return None
    L = 1 << (t - 1); c = (m + 1) // 2
    # y = c + m u, u in [0, L): y in [c, c + m (L - 1)]
    tot = 0
    for j in range(1, m + 1, 2):
        A, B = j * L, (j + 1) * L            # count y = c mod m, c <= y <= c + m(L-1), y in [A, B)
        lo = max(A, c); hi = min(B - 1, c + m * (L - 1))
        if lo > hi: continue
        # number of y in [lo, hi] with y = c (mod m)
        cnt = (hi - c) // m - (lo - 1 - c) // m
        tot += cnt
    return tot

def N_direct(m, t):
    """exact count via modular reduction: T^s(x) mod 2^(t+1-s) suffices to get T^t(x) mod 2"""
    x = np.arange(1 << t, dtype=np.int64)
    z = x.copy()
    for s in range(t):
        mod = 1 << (t + 1 - s)
        z = z % mod
        odd = (z & 1) == 1
        z = np.where(odd, (m * z + 1) // 2, z // 2)
    return int(((z & 1) == 1).sum())

def main(fn):
    out = open(fn, 'w'); P = lambda *a: print(*a, file=out)
    ms = [1, 3, 5, 7, 9, 11, 13, 15]
    P('# P0.1 cross-check: N_t mod 2 (direct, all x < 2^t) vs F_t mod 2 (closed count), t = 1..20')
    bad = 0
    for m in ms:
        row = []
        for t in range(1, 21):
            n = N_direct(m, t); f = F(m, t)
            if n % 2 != f % 2: bad += 1
            row.append(str(n % 2))
        P('m=%2d  N_t mod 2, t=1..20: %s' % (m, ' '.join(row)))
    P('mismatches N_t vs F_t (mod 2): %d of %d' % (bad, len(ms) * 20))
    P('')
    P('# P0.2 F_t mod 2 for t = 1..120, and its period in t (compared with ord_m(2))')
    for m in ms + [17, 19, 21, 23, 25, 27, 29, 31, 33, 63, 65, 127]:
        seq = [F(m, t) % 2 for t in range(1, 241)]
        o = 1
        if m > 1:
            while pow(2, o, m) != 1: o += 1
        # period of the tail t >= 3
        per = None
        for p_ in range(1, 120):
            if all(seq[i] == seq[i + p_] for i in range(4, 240 - p_)): per = p_; break
        zeros = [t for t in range(1, 121) if seq[t - 1] == 0]
        P('m=%3d ord_m(2)=%3d  period=%s  F_t even (top monomial OFF) at t <= 120: %s' %
          (m, o if m > 1 else 1, per, zeros if len(zeros) <= 40 else (str(zeros[:40]) + ' ... (%d total)' % len(zeros))))
        if m <= 15:
            P('        first 40: ' + ''.join(map(str, seq[:40])))
    P('')
    P('# P0.3 exact F_t for m = 3 and m = 5 (t = 1..16), with the predicted closed forms')
    for m in (3, 5):
        P('m=%d: ' % m + ' '.join('%d' % F(m, t) for t in range(1, 17)))
    # m = 3: F_t = #{z = 2 mod 3 in [2^(t-1), 2^t)} = round(2^(t-1)/3) or similar; verify (2^(t-1) + e)/3
    ok3 = all(F(3, t) == (2 ** (t - 1) + (1 if t % 2 == 1 else 2)) // 3 for t in range(2, 200))
    P('m=3 closed form F_t = floor((2^(t-1) + (1 if t odd else 2)) / 3) for 2 <= t < 200: %s' % ok3)
    out.close()

if __name__ == '__main__':
    main(sys.argv[1])
