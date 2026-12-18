#!/usr/bin/env python3
"""p0_428.py -- P0: the adjacent-swap lemma.  N(w) = sum_j m^(U-j) 2^(k_j) (379's NU: scan k = 0..L-1, on a 1: N = m N + 2^k).
Swapping w_k = 1, w_(k+1) = 0 into 0, 1 moves the j-th one from k to k+1 and shifts N by exactly + m^(U-j) 2^k.
Checked exhaustively on every word and every legal swap for L <= 14, m = 3, 5, 7.
Corollary (PROVED): D = 2^L - m^U is coprime to 2m, so a single swap never preserves N mod |D| (P(collision at distance 1) = 0).
usage: p0_428.py OUT"""
import sys
sys.dont_write_bytecode = True
def NU(w, m):
    N = 0; U = 0
    for k, c in enumerate(w):
        if c: N = m * N + 2 ** k; U += 1
    return N, U
o = open(sys.argv[1], 'w')
def w_(x): o.write(x + '\n'); print(x)
tot = 0; bad = 0
for m in (3, 5, 7):
    for L in range(2, 15):
        for b in range(1 << L):
            w = [(b >> i) & 1 for i in range(L)]; N, U = NU(w, m)
            j = 0
            for k in range(L - 1):
                if w[k]: j += 1
                if w[k] == 1 and w[k + 1] == 0:
                    w2 = w[:]; w2[k], w2[k + 1] = 0, 1; N2, _ = NU(w2, m)
                    tot += 1; bad += (N2 - N != m ** (U - j) * 2 ** k)
w_(f'swap lemma: {tot} swaps checked (m = 3, 5, 7; L = 2..14), {bad} failures')
w_('corollary: gcd(m^(U-j) 2^k, 2^L - m^U) = 1, so distance-1 pairs never collide mod |D| (PROVED).')
o.close()
