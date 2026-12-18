# Build 519 P0: the universal relay invariants on every integer-preserving 9/8 relay (e3, e7) with e3 = 5 mod 8, e7 = 1 mod 8.
# (a) e7 - e3 = 4 mod 8, so v2(e7 - e3) = 2.  (b) D_t / 8^t = -(e7 - e3) 9^-(t+1) = 4 mod 8.  (c) the general carry-relay identity
#     y_t + e3 = 9^t (r - S_t) / 8^t  (mod 2^(3K-1-3t)),  S_t = r0 + sum_{i<t} eps_i D_i,  r0 = -e3,
# checked exactly on random corners of every relay in a grid, including the five (+,+) class representatives and some (+,-) relays.
# (d) the corner count: exactly 2^(K-1) corners mod 2^(3K-1), so the counting forecast for the least corner is 2^(2K) on every relay.
import os, random, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
random.seed(519); out = []; res = {}
GRID = [(e3, e7) for e3 in (-11, -3, 5, 13, 21, 29) for e7 in (-15, -7, 1, 9, 17, 25)]
def v2(x): return (x & -x).bit_length() - 1
for e3, e7 in GRID:
    K = 14; n = 3*K - 1; M = 1 << n
    D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]; r0 = (-e3) % M
    a = v2(e7 - e3) == 2
    b = all((D[t] >> (3*t)) % 8 == 4 and D[t] % (8**t) == 0 for t in range(K - 1))
    bad = 0
    for _ in range(300):
        eps = [random.getrandbits(1) for _ in range(K - 1)]
        r = (r0 + sum(D[t] for t in range(K - 1) if eps[t])) % M
        y = r; S = r0
        for t in range(K - 1):
            m2 = 1 << (n - 3*t); X = (r - S) % M
            if X % 8**t or (y + e3) % m2 != (pow(9, t) * (X // 8**t)) % m2: bad += 1
            if (y % 8 == 7) != bool(eps[t]): bad += 1
            if eps[t]: S += D[t]
            y = (9*y + (e7 if y % 8 == 7 else e3)) // 8
    # corner count at K = 10 by lifting
    Kc = 10; cur = [3]
    for t in range(1, Kc):
        mod = 4 if t == 1 else 1 << (3*t - 1); nxt = []
        for a0 in cur:
            for j in range((1 << (3*t + 2)) // mod):
                yy = a0 + j*mod; ok = True; z = yy
                for s in range(t + 1):
                    if z % 4 != 3: ok = False; break
                    z = (9*z + (e7 if z % 8 == 7 else e3)) // 8
                if ok: nxt.append(yy)
        cur = nxt
    res[f'{e3},{e7}'] = dict(v2=a, D=b, carry_bad=bad, corners10=len(cur))
    out.append(f'relay ({e3:+d}, {e7:+d}): v2(e7-e3) = {v2(e7 - e3)};  D_t/8^t = 4 mod 8 for t < 13: {b};  carry identity violations {bad}/3900;  corners at K = 10: {len(cur)} (2^9 = 512)')
txt = ['Build 519 P0: universal invariants of every integer-preserving 9/8 relay (e3 = 5 mod 8, e7 = 1 mod 8)', ''] + out
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(txt) + '\n'); json.dump(res, open(os.path.join(RAW, 'P0.json'), 'w'), indent=1); print('\n'.join(txt[-8:]))
