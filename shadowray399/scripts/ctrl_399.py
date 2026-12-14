"""Build 399 controls for E1.
(1) cone-lens recall: genuine T = 2^n mod 3^L - 1 for n = 8 + R t (random lifts t) must pass the 2-part test and every lens of e1cone_399;
    random T must almost always die (selectivity check).
(2) bound validity on planted numbers: random Y in C3 whose low 13 trits equal 256's (Y = 256 mod 3^13, digits 0/1, Y > (3^13-1)/2-ish),
    D = trit length, Z = zero set below D: |Z| >= 9 + S3*(Q_e - A_L), A_L = (Y - 256) mod 3^L - 1, for L in 12, 24, 36, 72 (must never fail).
(3) base 4 (commensurable, structural): 4^m has base-4 digits 1 0 0 ... 0, so its 0/1 zero count is D - 1; the same carry-drop map in base 4,
    |Z| >= S4*(((4^D - 1)/3 - 4^m) mod 4^L - 1), must never exceed D - 1 (no false floor), m <= 400, L = 6, 12."""
import sys, random
import numpy as np
from sympy import n_order
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/carryjump371/scripts')
from lib341 import factor_3L, S3
from math import gcd
RAW = '/mnt/project-files/shadowray399/raw'
R = 1596218129234820
out = []; say = lambda s: (out.append(s), print(s, flush=True))
rng = random.Random(3990)
def lensset(L):
    F = factor_3L(L); M = 3 ** L - 1; v = F.get(2, 0); lens = []
    for p in F:
        if p == 2 or p >= 2 ** 40: continue
        o = n_order(2, p); h = o // gcd(o, R)
        if h > 2 * 10 ** 6: continue
        g = pow(2, R, p); H = set(); x = 256 % p
        for i in range(h): H.add(x); x = x * g % p
        lens.append((p, H))
    return M, v, lens
def passes(T, M, v, lens):
    if v and T % (2 ** v): return False
    return all(T % p in H for p, H in lens)
for L in (84, 90, 108, 144):
    M, v, lens = lensset(L)
    rec = sum(passes(pow(2, 8 + R * rng.randrange(1, 10 ** 30), M), M, v, lens) for _ in range(300))
    fal = sum(passes(rng.randrange(M), M, v, lens) for _ in range(3000))
    say(f'(1) L = {L}: genuine lifts passing all lenses {rec}/300 (must be 300); random residues passing {fal}/3000')
    assert rec == 300
def S3star(x, M):
    r = x % M; return S3(M if r == 0 else r)
viol = 0; tight = 0; tot = 0; zero_up = 0; zero_viol_star = 0; zero_viol_plain = 0
for _ in range(3000):
    D = rng.randint(30, 200)
    digs = [1, 1, 1, 0, 0, 1] + [0] * 7 + [rng.random() < 0.8 for _ in range(13, D - 1)] + [1]
    Y = sum(int(d) * 3 ** i for i, d in enumerate(digs)); assert Y % 3 ** 13 == 256
    Z = sum(1 for d in digs if not d);
    for L in (12, 24, 36, 72):
        M = 3 ** L - 1; e = (D - 13) % (2 * L); Q = (3 ** 13 * ((3 ** e - 1) // 2)) % M; A = (Y - 256) % M
        if Z == 9:   # Sigma_up = 0: the positivity hypothesis fails; carry-drop to [1, M] must NOT be used (plain rep [0, M) instead)
            zero_up += 1; zero_viol_star += 9 + S3star(Q - A, M) > Z; zero_viol_plain += 9 + S3((Q - A) % M) > Z; continue
        b = 9 + S3star(Q - A, M); tot += 1; viol += b > Z; tight += b == Z
say(f'(2) planted Y in C3 with 256 low trits and Sigma_up > 0: {tot} (Y, L) checks; bound > true zero count: {viol} (must be 0); bound exact: {tight}')
say(f'(2b) lethal hypothesis check: {zero_up} (Y, L) checks with Sigma_up = 0 (Y = 256 padded with ones): carry-drop bound overshoots in {zero_viol_star} '
    f'(it must: positivity is load-bearing), plain [0, M) bound overshoots in {zero_viol_plain} (must be 0)')
assert zero_viol_plain == 0 and zero_viol_star == zero_up
assert viol == 0
def S4(x):
    s = 0
    while x: x, d = divmod(x, 4); s += d
    return s
bad = 0; chk = 0
for m in range(1, 401):
    x = 4 ** m; D = m + 1
    for L in (6, 12):
        M = 4 ** L - 1; r = ((4 ** D - 1) // 3 - x) % M; b = S4(M if r == 0 else r); chk += 1; bad += b > D - 1
say(f'(3) base 4: {chk} (m, L) checks of the base-4 carry-drop floor against the true count D - 1: false floors {bad} (must be 0)')
assert bad == 0
open(f'{RAW}/CTRL_E1.txt', 'w').write('\n'.join(out) + '\n')
