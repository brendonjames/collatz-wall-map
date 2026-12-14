"""Build 399 E1: mirror carry-drop on the 2^8 shadow ray.
On the ray n = 8 mod R (R = lcm(o72, o78) = 2^2 3^12 5 7 13^2 37 47 73) the low 13 trits of 2^n equal 256's, so with
N' = 2^n - 256 > 0 and D the trit length:
   Sigma_up = sum_{z in Z, z >= 13} 3^z = 3^13 (3^(D-13) - 1)/2 - N'        (exact; 9 zeros {3,4,6..12} below 13)
Fold exponents mod L: Sigma_up = 3^13 (3^e - 1)/2 - A_L mod 3^L - 1,  e = D - 13 mod 2L,  A_L = N' mod 3^L - 1.
Sigma_up > 0 (else |Z| = 9 < 11, contradicting floors368), so carry-drop to [1, 3^L - 1] (P0.4) gives
   |Z| >= 9 + S3*(Q_e - A_L),   S3*(x) = S3 of the representative in [1, 3^L - 1]   (PROVED for each L; any L at once: take the max).
Part A (exact joint ray, every A_L = 0): S3*(Q_e) = e for 1 <= e < 2L and 2L at e = 0 (checked exactly) => floor 10, and the
        co-weight <= 11 cone is D = 14, 15 mod Lambda = lcm(2L).
Part B (lifts, A_L != 0): sampled lifts n = 8 + R t per L, floor = 9 + min_D max(e72*, e78*, S3*(Q_e - A_L)) over D mod lcm(144, 156, 2L).
Part C (2-adic break at L = 128): on the sub-ray n = 8 mod lcm(R, o'_128) the odd part of A vanishes but A = -256 mod 512 never does:
        A_128 is one fixed number A*, so the floor of the whole sub-ray is one exact computation."""
import sys, json, time, random
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/carryjump371/scripts')
from lib341 import lcm, S3
RAW = '/mnt/project-files/shadowray399/raw'
B12 = 3 ** 12
_t = np.zeros(B12, dtype=np.int64)
for i in range(1, B12): _t[i] = _t[i // 3] + i % 3
TAB = _t.tolist()
def S3f(x):
    s = 0
    while x: x, r = divmod(x, B12); s += TAB[r]
    return s
def S3star(x, M):
    r = x % M; return S3f(M if r == 0 else r)
out = []; say = lambda s: (out.append(s), print(s, flush=True))
R = 1596218129234820
orders = {int(k): v for k, v in json.load(open(f'{RAW}/orders399.json')).items()}
LS = [72, 78, 84, 90, 96, 108, 120, 144]
P13 = 3 ** 13
Q = {}
for L in LS + [128]:
    M = 3 ** L - 1; Q[L] = [(P13 * ((3 ** e - 1) // 2)) % M for e in range(2 * L)]
# Part A
for L in LS:
    M = 3 ** L - 1; s = [S3star(q, M) for q in Q[L]]
    assert s == [2 * L] + list(range(1, 2 * L)), L
Lam = 1
for L in LS: Lam = lcm(Lam, 2 * L)
say(f'A  PROVED (exact check every L in {LS}): on the exact joint ray S3*(Q_e) = e for 1 <= e < 2L, = 2L at e = 0.')
say(f'A  joint floor = 9 + min_D max_L e_L* = 10 (D = 14 mod Lambda); Lambda = lcm(2L) = {Lam}; co-weight <= 11 cone on the exact ray: D = 14, 15 mod {Lam} '
    f'(density 2/{Lam}); co-weight <= 10 needs D = 14 mod {Lam}; the true n = 8 sits at e = D - 13 < 0 (D = 6, 15 not on the n > 8 ray)')
for s in (10, 11, 12, 13):
    say(f'A  exact-ray cone |Z| <= {s}: D - 13 mod 2L in 1..{s-9} for every L  =>  {s-9} residues of D mod {Lam}')
# Part B
def emap(L, Dm):
    D = np.arange(Dm); e = (D - 13) % (2 * L); e[e == 0] = 2 * L; return e
rng = random.Random(399)
NS = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
summary = {}
for L in LS[2:]:
    t0 = time.time(); M = 3 ** L - 1; lifts = orders[L]['lifts']; Dm = lcm(lcm(144, 156), 2 * L)
    base = np.maximum(emap(72, Dm), emap(78, Dm)); eidx = (np.arange(Dm) - 13) % (2 * L)
    g = pow(2, R, M); hist = {}; histL = {}; low = []
    for _ in range(NS):
        tt = rng.randrange(1, lifts)
        n8 = R * tt; A = (256 * pow(2, n8, M) - 256) % M
        if A == 0: continue
        B = np.array([S3star(q - A, M) for q in Q[L]], dtype=np.int64)
        f = 9 + int(np.maximum(base, B[eidx]).min()); fL = 9 + int(B.min())
        hist[f] = hist.get(f, 0) + 1; histL[fL] = histL.get(fL, 0) + 1
        if len(low) < 5 or f < low[-1][0]: low = sorted(low + [(f, tt)])[:5]
    summary[L] = dict(hist=hist, histL=histL, low=low, lifts=lifts)
    say(f'B  L = {L}: {NS} sampled lifts of {lifts} (MEASURED); joint floor (with 72, 78) histogram {dict(sorted(hist.items()))}; '
        f'L-map alone {dict(sorted(histL.items()))}; lowest (floor, t) {low[:3]}  [{time.time()-t0:.0f}s]')
# Part C
L = 128; M = 3 ** L - 1; Mo = M >> 9
Astar = None
for a in range(0, M, Mo):   # CRT: A = 0 mod odd part, A = -256 mod 512
    if (a + 256) % 512 == 0: Astar = a; break
assert Astar % Mo == 0 and (Astar + 256) % 512 == 0
n_chk = 8 + lcm(R, orders[128]['oL']); assert (pow(2, n_chk, M) - 256) % M == Astar
B = np.array([S3star(q - Astar, M) for q in Q[128]], dtype=np.int64)
Dm = lcm(lcm(144, 156), 256); base = np.maximum(emap(72, Dm), emap(78, Dm)); eidx = (np.arange(Dm) - 13) % 256
J = np.maximum(base, B[eidx]); fj = 9 + int(J.min())
say(f'C  L = 128: A* = CRT(0 mod odd part, -256 mod 512) = (odd part) x {Astar // Mo}; checked equal to 2^n - 256 mod 3^128-1 at n = 8 + lcm(R, o_128). '
    f'L-map alone: min S3*(Q_e - A*) = {int(B.min())} (floor {9 + int(B.min())}), at e = {[int(e) for e in np.nonzero(B == B.min())[0][:6]]}; '
    f'joint with 72, 78: floor {fj} at D mod {Dm} = {[int(x) for x in np.nonzero(J == J.min())[0][:6]]}  (COMPUTER-ASSISTED, exact)')
say(f'C  S3*(Q_e - A*) for e = 0..15: {B[:16].tolist()}; max over e {int(B.max())}')
json.dump(dict(summary={str(k): v for k, v in summary.items()}, Lambda=Lam), open(f'{RAW}/E1.json', 'w'))
open(f'{RAW}/E1.txt', 'w').write('\n'.join(out) + '\n')
