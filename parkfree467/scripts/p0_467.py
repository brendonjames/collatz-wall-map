#!/usr/bin/env python3
"""Build 467 P0: the 9/8 relay mirror and the mod-4 tank law, checked tape by tape.
Relay T: z = 3 mod 8 -> (9z + 5)/8, z = 7 mod 8 -> (9z + 9)/8.  sigma(z) = -14 - z swaps the two letters and commutes with T.
For a tape t in {3,7}^B: m_t = the unique start in [0, 8^B), C_t = T^B(m_t).  Mirror tape t' (3 <-> 7).
Claims checked for every tape, B = 1..16:
  (a) generic tapes (m_t <= 8^B - 14): m_t' = 8^B - 14 - m_t and C_t' = 9^B - 14 - C_t;
  (b) the only other tapes are all-3 (m = 8^B - 5, C = 9^B - 5) and all-7 (m = 8^B - 9, C = 9^B - 9), for B >= 2;
  (c) hence n0 - n3 = 2 and n1 = n2 mod 4, i.e. counts = 2^(B-2) + (x+1, -x, -x, x-1);
  (d) the general mirror law for ANY modulus M: n_r - n_(9^B - 14 - r) = [r = 9^B-5] + [r = 9^B-9] - [r = -5] - [r = -9]  (mod M).
Writes raw/P0_mirror.txt."""
import sys, os, itertools
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
out = open(os.path.join(RAW, 'P0_mirror.txt'), 'w')
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
def T(z):
    r = z % 8
    if r == 3: return (9 * z + 5) // 8
    if r == 7: return (9 * z + 9) // 8
    return None
def start(tape):
    """smallest m >= 0 following the tape, built digit by digit (m mod 8^k)"""
    m = 0; C = 0; P8 = 1; P9 = 1
    for d in tape:
        # current: m mod 8^k fixed, C = T^k(m); choose next base-8 digit b of m so that C + 9^k b = d mod 8
        for b in range(8):
            if (C + P9 * b) % 8 == d: break
        m += P8 * b; C = T(C + P9 * b); P8 *= 8; P9 *= 9
    return m, C
# sigma commutes with T
ok_comm = all(T(-14 - z) == -14 - T(z) for z in range(-500, 500) if z % 8 in (3, 7))
P(f'sigma(z) = -14 - z commutes with T on every legal z in [-500, 500): {ok_comm}; fixed point -7 (illegal residue 1)')
P(f'negative fixed points: T(-5) = {T(-5)}, T(-9) = {T(-9)}; legal z in [-13, -1]: {[z for z in range(-13, 0) if z % 8 in (3, 7)]}')
allok = True
for B in range(1, 17):
    tapes = list(itertools.product((3, 7), repeat=B))
    data = {t: start(t) for t in tapes}
    gen_ok = True; edge = []
    for t, (m, C) in data.items():
        assert 0 <= m < 8 ** B
        tm = tuple(10 - d for d in t); mm, CC = data[tm]
        if m <= 8 ** B - 14:
            gen_ok &= (mm == 8 ** B - 14 - m and CC == 9 ** B - 14 - C)
        else: edge.append((t, m - 8 ** B, C - 9 ** B))
    n = [0] * 4
    for m, C in data.values(): n[C % 4] += 1
    law = B >= 2 and n[0] - n[3] == 2 and n[1] == n[2]
    x = n[0] - 2 ** (B - 2) - 1 if B >= 2 else None
    # general modulus law, M = 8, 16, 9*8
    gl = True
    for M in (8, 16, 72, 81):
        cnt = [0] * M
        for m, C in data.values(): cnt[C % M] += 1
        for r in range(M):
            rhs = int(r == (9 ** B - 5) % M) + int(r == (9 ** B - 9) % M) - int(r == (-5) % M) - int(r == (-9) % M)
            gl &= (cnt[r] - cnt[(9 ** B - 14 - r) % M] == rhs)
    edges_ok = (B == 1) or sorted((e[1], e[2]) for e in edge) == [(-9, -9), (-5, -5)]
    if B >= 2: allok &= gen_ok and edges_ok and law and gl
    P(f'B={B:2d}: generic mirror ok {gen_ok}; edge tapes (m - 8^B, C - 9^B): {[(e[1], e[2]) for e in edge]}; counts mod 4 {n}; '
      f'law n0-n3=2 & n1=n2: {law}; x_B = {x}; general mirror law mod 8/16/72/81: {gl}')
P(f'ALL CHECKS (B = 2..16; B = 1 is the stated exception: its edge set also holds m = 8 - 1): {allok}')
