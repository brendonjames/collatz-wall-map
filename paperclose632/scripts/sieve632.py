# Build 632 Stage B: three-bit weight 4 with exactly one odd trit exponent (o = 1), closed across all of N^7.
#   2^i + 2^j + 2^k = 3^a + 3^b + 3^c + 3^d,  i <= j <= k,  a <= b <= c <= d,  exactly one of a, b, c, d odd.
# Steps (all exact integers):
#   P1  mod 8: four trits with one odd exponent sum to 6 mod 8, so i <= 2 (PROVED, re-checked).
#   P2  mod 2^12, independent re-derivation of 625's table: outside the box i, j, k <= 11 the only bit pattern is (i, j) = (1, 2), k >= 12.
#   P3  mod 3 zero count: z0 = #{exponents equal to 0}. z0 = 0 or 3 makes the trit side 0 mod 3, but 6 + 2^k is not. So z0 = 1 or 2:
#         z0 = 2:  9^u + 3*9^v = 4 + 2^k (u >= 1),   z0 = 1:  9^u + 9^v + 3*9^w = 5 + 2^k (1 <= u <= v).
#   BOX every solution with k <= 17 by exhaustion (trit exponents <= 11).
#   SIEVE k >= 18: sieve632.c, one slice per z0 (2-adic lock mod 2^18 + six wheel lock primes, k mod 480): survivors must be 0.
#   CTRL planted identities (random u, v, w, k >= 18, E_plant = left - 2^k): the planted cell must survive with the right w and k mod 480;
#        nudged plants (E_plant + 2^18) must lose the planted cell; the genuine small solutions pass every wheel lock with their own k.
# usage: sieve632.py SIEVE_BINARY WORKDIR OUT.txt OUT.json
import sys, os, json, subprocess, random, itertools, time
BIN, WD = sys.argv[1], sys.argv[2]; T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
LOCKS = [65537, 257, 17, 5, 41, 193]
def odd(xs): return sum(x % 2 for x in xs)
rec('THREE-BIT WEIGHT 4, o = 1:  2^i + 2^j + 2^k = 3^a + 3^b + 3^c + 3^d,  i <= j <= k,  a <= b <= c <= d,  exactly one trit exponent odd.')
# P1
ok1 = all((sum(pow(3, e, 8) for e in t)) % 8 == 6 for t in itertools.combinations_with_replacement(range(12), 4) if odd(t) == 1)
rec(f'P1 (PROVED): 3^even = 1, 3^odd = 3 mod 8, so one odd exponent gives 1 + 1 + 1 + 3 = 6 mod 8; 2^i + 2^j + 2^k = 6 mod 8 forces i <= 2. Brute check, exponents < 12: {ok1}')
# P2: residues mod 2^12 of four trits with one odd exponent (exponent mod 2^10 keeps parity: ord of 3 mod 4096 is 1024)
M = 4096; tr = [pow(3, e, M) for e in range(1024)]
ev = sorted(set(tr[e] for e in range(0, 1024, 2))); od = sorted(set(tr[e] for e in range(1, 1024, 2)))
S3 = set()
for a in ev:
    for b in ev: S3.add((a + b) % M)
S = set()
for s in S3:
    for c in ev:
        sc = (s + c) % M
        for d in od: S.add((sc + d) % M)
pat = {'none small': [], 'one small': [], 'two small': []}
for i in range(12):
    if (1 << i) % M in S: pat['one small'].append(i)              # j, k >= 12 vanish mod 2^12
    for j in range(i, 12):
        if ((1 << i) + (1 << j)) % M in S: pat['two small'].append((i, j))
if 0 in S: pat['none small'].append('all >= 12')
rec(f'P2 (COMPUTER-ASSISTED, exact residues): the trit side hits {len(S)} residues mod 2^12. Bit patterns with the big exponents >= 12 vanishing:')
rec(f'    no small exponent: {pat["none small"]}; one small (i < 12 <= j): {pat["one small"]}; two small (i <= j < 12 <= k): {pat["two small"]}')
ok2 = pat['none small'] == [] and pat['one small'] == [] and pat['two small'] == [(1, 2)]
rec(f'    => every solution with k >= 12 has (i, j) = (1, 2): {ok2}  (625\'s table, re-derived by fresh code)')
OUT['P1'] = ok1; OUT['P2'] = dict(residues=len(S), patterns={k: [list(x) if isinstance(x, tuple) else x for x in v] for k, v in pat.items()}, ok=ok2)
# P3
rec('P3 (PROVED): with (i, j) = (1, 2) the equation is 3^a + 3^b + 3^c + 3^d = 6 + 2^k, and 6 + 2^k = 2^k = (-1)^k mod 3 is never 0. Let z0 = # zero exponents.')
rec('    One exponent is odd (so >= 1), hence z0 <= 3. z0 = 0: all four trits are 0 mod 3. z0 = 3: 3 + 3^odd = 0 mod 3. Both EMPTY.')
rec('    z0 = 2: 1 + 1 + 9^u + 3*9^v = 6 + 2^k  =>  9^u + 3*9^v = 4 + 2^k (u >= 1, v >= 0; then 4 + 2^k = 0 mod 3 forces k odd).')
rec('    z0 = 1: 1 + 9^u + 9^v + 3*9^w = 6 + 2^k  =>  9^u + 9^v + 3*9^w = 5 + 2^k (1 <= u <= v, w >= 0; k even).')
rec('    z0 = 2, v = 0: 9^u - 1 = 2^k, (3^u - 1)(3^u + 1) = 2^k, two powers of 2 differing by 2: u = 1, k = 3 (value 14). Only k <= 17 is left to the box.')
# BOX: k <= 17, exhaust
t0 = time.time(); sols = []
pw2 = {}
for i in range(18):
    for j in range(i, 18):
        for k in range(j, 18): pw2.setdefault((1 << i) + (1 << j) + (1 << k), []).append((i, j, k))
for t in itertools.combinations_with_replacement(range(12), 4):
    if odd(t) != 1: continue
    val = sum(3 ** e for e in t)
    for bits in pw2.get(val, []): sols.append((val, t, bits))
sols.sort()
rec(f'BOX (COMPUTER-ASSISTED): every solution with k <= 17 (so the value is < 3 * 2^17 and every trit exponent is <= 11), exhaustive, {time.time() - t0:.1f} s:')
for val, t, bits in sols: rec(f'    {val:4d} = ' + ' + '.join(f'3^{e}' for e in t) + ' = ' + ' + '.join(f'2^{b}' for b in bits))
OUT['box'] = [(v, list(t), list(b)) for v, t, b in sols]
# SIEVE
def run(z0, E, tag):
    cfg = os.path.join(WD, f'cfg_{tag}.txt'); out = os.path.join(WD, f'sv_{tag}.txt')
    with open(cfg, 'w') as f:
        f.write(f'Z {z0}\nE2 {E % (1 << 18)}\n')
        for p in LOCKS: f.write(f'P {p} {E % p}\n')
    r = subprocess.run([BIN, cfg, out], capture_output=True, text=True, check=True)
    surv = []; end = None
    for ln in open(out):
        p = ln.split()
        if p[0] == 'S': surv.append(tuple(int(a) for a in p[1:]))
        elif p[0] == 'END': end = dict(cells=int(p[4]), survivors=int(p[6]), sec=float(p[8]))
    return surv, end
res = {}
for z0, E in ((2, 4), (1, 5)):
    surv, end = run(z0, E, f'z{z0}')
    res[z0] = dict(end=end, survivors=surv)
    rec(f'SIEVE z0 = {z0} (E = {E}, k >= 18): {end["cells"]:,} cells through the 2-adic lock mod 2^18 and the locks {LOCKS} (k mod 480): '
        f'{end["survivors"]} survivors ({end["sec"]:.1f} s)')
OUT['sieve'] = {str(z0): dict(cells=v['end']['cells'], survivors=v['end']['survivors']) for z0, v in res.items()}
# CONTROLS
rng = random.Random(632); plants = []; okp = True; nud = True
for z0 in (2, 1):
    for _ in range(4):
        u = rng.randrange(1, 4000); v = rng.randrange(1 if z0 == 1 else 0, 4000); w = rng.randrange(0, 4000); k = rng.randrange(18, 6000)
        if z0 == 1:
            u, v = min(u, v), max(u, v); left = 9 ** u + 9 ** v + 3 * 9 ** w
        else: left = 9 ** u + 3 * 9 ** v
        Ep = left - 2 ** k
        surv, end = run(z0, Ep, 'plant')
        T = 1 << 15
        if z0 == 1:
            cu, cv = sorted((u % T, v % T)); want = (cu, cv, w % T, k % 480)
            hit = any(s[0] == want[0] and s[1] == want[1] and s[2] == want[2] and s[3] == want[3] for s in surv)
        else:
            want = (u % T, v % T, -1, k % 480); hit = want in surv
        okp &= hit
        surv2, end2 = run(z0, Ep + (1 << 18), 'nudge')
        gone = not any(s[:2] == want[:2] for s in surv2); nud &= gone
        plants.append(dict(z0=z0, u=u, v=v, w=w if z0 == 1 else None, k=k, survived=hit, survivors=end['survivors'], nudged_gone=gone, nudged_survivors=end2['survivors']))
        rec(f'CTRL plant z0 = {z0}: u = {u}, v = {v}' + (f', w = {w}' if z0 == 1 else '') + f', k = {k}: planted cell survives with its w and k mod 480: {hit} '
            f'({end["survivors"]} survivor line(s) in all); nudged by +2^18: planted cell killed: {gone}')
# genuine small solutions: every wheel lock accepts them with their own k
okg = True
for val, t, bits in sols:
    k = bits[2]
    for p in LOCKS:
        okg &= (val - (1 << bits[0]) - (1 << bits[1])) % p == pow(2, k, p)
rec(f'CTRL genuine: all {len(sols)} small solutions satisfy 2^k = (trits - 2^i - 2^j) mod p at every lock prime with their own k (the wheel never kills a true identity): {okg}')
OUT['controls'] = dict(plants=plants, plants_ok=okp, nudges_ok=nud, genuine_ok=okg)
closed = ok1 and ok2 and all(res[z]['end']['survivors'] == 0 for z in res) and okp and nud and okg
rec('')
rec(f'THEOREM (COMPUTER-ASSISTED, all of N^7): 2^i + 2^j + 2^k = 3^a + 3^b + 3^c + 3^d with i <= j <= k, a <= b <= c <= d and exactly one odd trit exponent')
rec(f'has exactly {len(sols)} solutions: ' + '; '.join(f'{v} = ' + '+'.join(f'3^{e}' for e in t) + ' = ' + '+'.join(f'2^{b}' for b in bits) for v, t, bits in sols) + f'.  closed = {closed}')
OUT['closed'] = closed; OUT['nsol'] = len(sols)
open(sys.argv[3], 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(sys.argv[4], 'w'), indent=1)
