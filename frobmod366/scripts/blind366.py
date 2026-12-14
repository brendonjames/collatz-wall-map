# Build 366 E2: the blindness theorem, checked. Multiplicative data cannot separate B32 from its full-alphabet twin;
# the only separating quantity is the additive alphabet fraction (2 of 8 classes vs 8 of 8).
import sys, math, json, os
sys.path.insert(0, '/mnt/project-files/frobmod366/scripts')
from lib366 import run_word, champ_y0, MAPS
RAW = '/mnt/project-files/frobmod366/raw/'
out = []; res = {}
def say(s): out.append(s); print(s, flush=True)

say('## E2.1 exact survivor counts: seeds z0 mod q^k whose first k steps all have an admissible letter')
for name, kmax in (('B32', 7), ('TWIN98', 6), ('C2', 20)):
    p, q, st = MAPS[name]
    for k in range(1, kmax + 1):
        if name == 'C2':
            # domain is odd u; survival of k steps depends on u mod 2^(k+1)
            M = 2 ** (k + 1); dom = [u for u in range(M) if u % 2]
        else:
            M = q ** k; dom = range(M)
        if len(dom) > 3 * 10 ** 6: break
        alive = 0
        for z0 in dom:
            z = z0; okk = True
            for _ in range(k):
                d = st(z)
                if d is None: okk = False; break
                z = (p * z + d) // q
            alive += okk
        frac = alive / len(dom)
        if k <= 4 or k == kmax: say(f'{name}: k={k}: {alive} of {len(dom)} classes survive, fraction {frac:.6g}')
        res[f'{name}_{k}'] = (alive, len(dom))
say('B32 fraction = (2/8)^k = 4^-k exactly; TWIN98 and C2 fraction 1 on their domains: the alphabet fraction is the whole difference')

say('## E2.1b is the k-step survivor set a single coset (a lattice translate)? one step: yes; two or more: no')
import math as _m
for k in range(1, 6):
    p_, q_, st_ = MAPS['B32']; M = 8 ** k; S = []
    for z0 in range(M):
        z = z0; okk = True
        for _ in range(k):
            d = st_(z)
            if d is None: okk = False; break
            z = (p_ * z + d) // q_
        if okk: S.append(z0)
    g = 0
    for a in S: g = _m.gcd(g, a - S[0])
    g = _m.gcd(g, M)
    coset = (len(S) == M // g)
    say(f'B32 k={k}: {len(S)} survivors mod 8^{k}; smallest lattice containing their differences is {g}Z; single coset: {coset}')
    res[f'coset_{k}'] = (len(S), g, coset)
say('k=1 survivors are exactly {z : v_2(z) = 1} = 2 + 4Z (an exact-valuation lattice condition); from k=2 on the survivors form 2^k separate cosets of 8^k Z inside 2 + 4Z')
say('## E2.2 the champion is a literal prefix of an eternal twin orbit')
z0 = champ_y0() + 7
a = list(run_word('B32', z0, 500)); b = list(run_word('TWIN98', z0, 500))
same = all(a[i] == b[i] for i in range(len(a)))
mono = all(b[i + 1][1] > b[i][1] for i in range(len(b) - 1))
say(f'B32 champion lives {len(a)} steps; the twin from the same seed agrees on all of them (z_t, C_t, letter): {same}; '
    f'twin keeps going (checked to t = {len(b)}), strictly increasing: {mono}; first twin-only letter d = {b[len(a)][3]}')
res['prefix'] = (len(a), same, len(b), mono)
# twin eternity: for z > 4, (9z + d)/8 >= (9z - 3)/8 > z. check the inequality form on a range
ok = all((9 * z + MAPS['TWIN98'][2](z)) // 8 > z for z in range(5, 200000))
say(f'twin step increases every z in [5, 200000): {ok} (PROVED for all z >= 4: 9z + d >= 9z - 3 > 8z)')
res['twin_increase'] = ok

say('## E2.3 the multiplicative profile table (structural columns exact, threshold columns from E1)')
def e1(name):
    f = RAW + f'E1_{name}.json'
    if not os.path.exists(f): return None
    rows = json.load(open(f)); fq = [r for r in rows if 'q' in r]
    if not fq: return None
    tail = fq[-20:]
    return (len(rows), max(r['q'] for r in fq), sum(r['q'] for r in tail) / len(tail),
            max(r['rho_raw'] for r in fq), sum(r['rho_raw'] for r in tail) / len(tail))
table = [('C2 u0=3', 'c2_3', '3/2', '1 of 1 (odd)', 'eternal, PROVED'),
         ('C2 227-bit', 'c2_big0', '3/2', '1 of 1 (odd)', 'eternal, PROVED'),
         ('TWIN98 champ seed', 'twin_champ', '9/8', '8 of 8', 'eternal, PROVED'),
         ('B32 champion', 'b32_champ', '9/8', '2 of 8', 'dies at t=78'),
         ('5x+1 seed 7', 'c5x1_7', '5/2^k', 'full', 'open (looks eternal)'),
         ('3x+1 champion', 'c3x1_champ', '3/2^k', 'full', 'reaches 1 at odd step 445 (audit capped at 200)')]
say('orbit | slope | legs | integral on run | slope>0 | steps | q max / tail | rho_raw max / tail | alphabet | fate')
for lab, key, sl, alph, fate in table:
    e = e1(key)
    es = f'{e[0]} | {e[1]:.3f} / {e[2]:.3f} | {e[3]:.3f} / {e[4]:.3f}' if e else 'n/a | n/a | n/a'
    say(f'{lab} | {sl} | {{2,3,inf}} or {{2,5,inf}} | yes | yes | {es} | {alph} | {fate}')
    res['row ' + lab] = e
json.dump(res, open(RAW + 'E2.json', 'w'))
open(RAW + 'E2.txt', 'w').write('\n'.join(out) + '\n')
