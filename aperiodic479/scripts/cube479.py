# Build 479 P0/E2: the projected-hypercube law for F_K and the ghost lattice identity, checked exactly (Python big ints).
# r_w = 9^-(K-1) (3*8^(K-1) - C_w) mod M, M = 2^(3K-1), C_w = sum_t e_t 9^(K-2-t) 8^t  (475's closed form)
# => r_w = r_0 + sum_j eps_j D_j  (mod M),  D_j = -(e7 - e3) 8^j 9^-(j+1) mod M,  eps_j = 1 iff letter j is L'.
# Also: for every K-letter word w, the least u >= 0 following w for K steps satisfies 9^K u + C'_w = 8^K u_K with
#       (9^K - 8^K) u + C'_w = 8^K (u_K - u),  i.e.  u = y*_w mod 8^K (2-adically), y*_w = -C'_w/(9^K - 8^K) in [-max e, -min e].
import sys, os, json
from fractions import Fraction as Fr
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
def step(y, e3, e7): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freelen(y, e3, e7, cap):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
def classes(e3, e7, K):
    lev = [3]
    for k in range(1, K):
        mod = 1 << (3*k - 1); lev = [r + a*mod for r in lev for a in range(8) if freelen(r + a*mod, e3, e7, k + 1) == k + 1]
    return lev
out = {}; L = []
def p(s): L.append(s); print(s)
RELAYS = {'B32 (+5,+9)': (5, 9), 'gap12 (+5,+17)': (5, 17), '(+5,+1)': (5, 1), 'B32P (+5,-7)': (5, -7)}
p('Build 479 cube law: F_K = { r_0 + sum_j eps_j D_j mod 2^(3K-1) : eps in {0,1}^(K-1) },  D_j = -(e7-e3) 8^j 9^-(j+1)')
for name, (e3, e7) in RELAYS.items():
    ok = tot = 0; dsum = True; ghostpair = True
    for K in range(2, 13):
        M = 1 << (3*K - 1); D = [(-(e7 - e3) * 8**j * pow(9, -(j + 1), M)) % M for j in range(K - 1)]
        inv = pow(9, -(K - 1), M)
        C0 = sum(e3 * 9**(K - 2 - t) * 8**t for t in range(K - 1)); r0 = (inv * (3 * 8**(K - 1) - C0)) % M
        cube = set()
        for mask in range(1 << (K - 1)):
            cube.add((r0 + sum(D[j] for j in range(K - 1) if mask >> j & 1)) % M)
        real = set(classes(e3, e7, K)); tot += 1; ok += cube == real
        dsum &= (sum(D) - (-(e7 - e3))) % (8**(K - 1)) == 0
        ghostpair &= ((M - e3) % M in real) and ((M - e7) % M in real)
    p(f'  {name}: cube set == F_K for K = 2..12: {ok}/{tot};  sum_j D_j = -(e7-e3) mod 8^(K-1): {dsum};  classes of -e3 and -e7 both in F_K: {ghostpair}')
    out[name] = dict(cube=[ok, tot], dsum=dsum, ghostpair=ghostpair)
p('')
p('Ghost lattice identity on K-letter words: least u in [0, 8^K) following w for K steps; check 9^K u + C_w = 8^K u_K, u = y*_w mod 8^K, y*_w in hull')
for name, (e3, e7) in RELAYS.items():
    good = tot = 0; hull = True
    for K in range(1, 12):
        for mask in range(1 << K):
            w = [(mask >> t) & 1 for t in range(K)]
            Cw = sum((e7 if w[t] else e3) * 9**(K - 1 - t) * 8**t for t in range(K))
            ys = Fr(-Cw, 9**K - 8**K)
            hull &= min(-e3, -e7) <= ys <= max(-e3, -e7)
            # least u >= 0 following w: u = ys mod 8^K (2-adic reduction of the rational ys; denominator odd)
            den = 9**K - 8**K; u = (-Cw * pow(den, -1, 8**K)) % 8**K
            y = u; okw = True
            for t in range(K):
                if y % 8 != (7 if w[t] else 3): okw = False; break
                y = step(y, e3, e7)
            tot += 1; good += okw and (9**K * u + Cw) == 8**K * y and ((den * u + Cw) % 8**K == 0) and Fr(y) == Fr(9, 8)**K * (u - ys) + ys
    p(f'  {name}: identity + least-rep formula hold on {good}/{tot} words (K <= 11); every y*_w in [min(-e), max(-e)]: {hull}')
    out[name]['ghost_identity'] = [good, tot]; out[name]['hull'] = hull
json.dump(out, open(os.path.join(RAW, 'cube.json'), 'w'), indent=1)
open(os.path.join(RAW, 'cube.txt'), 'w').write('\n'.join(L) + '\n')
