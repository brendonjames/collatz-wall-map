#!/usr/bin/env python3
"""Build 498 E2: 15x+1's survival excess, two decisive tests (469's suggestion).
Engine (434/469, exact big ints via gmpy2): self-encoding residue x mod 2^n carries Y = T^n(x) and U = #odd steps; it splits
iff Y is even; child b: Y' = T(Y + b m^U), U' = U + b.  Line nodes = residues of the rational self-encoding points
0, 2^k c, 2^k d (c = -1/(2^(j-1)-1), d = (2^(j-1)-1)/(2^j-1), m = 2^j - 1); every other node belongs to the foliage subtree
of the root it fell off a line at.
(a) matched-depth survival: a * P(root born at depth j survives to j + a), pooled over j in [J0, J1], next to 434's early pool.
(b) three-generation splitter law: is the number of splitting great-grandchildren of a splitter fixed by
    (Y mod 16, m^U mod 16)?  (checked on lifts), its fair-coin mean, and the mean weighted by the measured state shares.
usage: e2_498.py m NMAX J0 J1 OUT"""
import sys, os, json
from fractions import Fraction
from collections import defaultdict, Counter
sys.dont_write_bytecode = True
import gmpy2
from gmpy2 import mpz
m = int(sys.argv[1]); NMAX = int(sys.argv[2]); J0 = int(sys.argv[3]); J1 = int(sys.argv[4]); OUTF = sys.argv[5]
j_ = m.bit_length(); assert m == 2 ** j_ - 1
cores = [Fraction(-1, 2 ** (j_ - 1) - 1), Fraction(2 ** (j_ - 1) - 1, 2 ** j_ - 1)]
MOD = 1 << (NMAX + 1)
def res(c): return (c.numerator * pow(c.denominator, -1, MOD)) % MOD
fam = {0}
for c in cores:
    r = res(c)
    for k in range(NMAX + 1): fam.add((r << k) % MOD)
famL = sorted(fam)
LN = {n: {f % (1 << n) for f in famL} for n in range(1, NMAX + 2)}
MP = [mpz(m) ** u for u in range(NMAX + 2)]
def T(y): return (m * y + 1) >> 1 if y & 1 else y >> 1
out = []
def P(s): print(s, flush=True); out.append(s)
# level 1: x = 0 (Y = 0, U = 0, line) and x = 1 (Y = T(1), U = 1)
lvl = [(mpz(0), mpz(0), 0, -1), (mpz(1), T(mpz(1)), 1, -1 if 1 in LN[1] else 0)]
born = Counter(); last = {}; birth = {}; nid = 0
size = defaultdict(Counter)   # age -> total nodes over matched roots (j in [J0, J1])
S = {}; share = defaultdict(Counter); Fix = {}
for n in range(1, NMAX + 1):
    Fix[n] = len(lvl); sp = 0
    for x, Y, U, rid in lvl:
        if rid >= 0:
            last[rid] = n
            jb = birth[rid]
            if J0 <= jb <= J1 and n - jb <= 160: size[n - jb][0] += 1
        if not (Y & 1):
            sp += 1
            if n >= 96: share[(n // 32) * 32][(int(Y % 16), int(MP[U] % 16))] += 1
    S[n] = sp
    if n == NMAX: break
    nxt = []
    for x, Y, U, rid in lvl:
        if Y & 1: continue
        for b in (0, 1):
            xc = x + (b << n); Yc = T(Y + b * MP[U]); Uc = U + b
            if rid == -1:
                if int(xc) in LN[n + 1]: nxt.append((xc, Yc, Uc, -1))
                else:
                    nid += 1; born[n + 1] += 1; birth[nid] = n + 1; nxt.append((xc, Yc, Uc, nid))
            else: nxt.append((xc, Yc, Uc, rid))
    lvl = nxt
P(f'm = {m}: depth {NMAX}, Fix({NMAX}) = {Fix[NMAX]}, splitters S({NMAX}) = {S[NMAX]}, roots born {sum(born.values())}')
def surv(jlo, jhi, a):
    tot = al = 0
    for rid, j in birth.items():
        if jlo <= j <= jhi and j + a <= NMAX:
            tot += 1; al += last.get(rid, j) >= j + a
    return tot, al
res_a = {}
for label, jlo, jhi in (('early (434 pool, j = 2..N/2)', 2, NMAX // 2), (f'matched j = {J0}..{J1}', J0, J1)):
    row = []
    for a in (1, 2, 4, 8, 16, 32, 64, 128):
        tot, al = surv(jlo, jhi, a)
        if tot: row.append((a, tot, al, a * al / tot))
    res_a[label] = row
    P(f'  survival, {label}: ' + '  '.join(f'a={a}: {s:.2f} ({al}/{tot})' for a, tot, al, s in row))
# mean subtree size by age (matched roots) and the deterministic grace period
nroots = sum(1 for rid, j in birth.items() if J0 <= j <= J1 and j + 160 <= NMAX)
nroots_all = {a: sum(1 for rid, j in birth.items() if J0 <= j <= J1 and j + a <= NMAX) for a in range(0, 161)}
grace = 0
for a in range(1, 40):
    tot, al = surv(J0, J1, a)
    if al == surv(J0, J1, 1)[1]: grace = a
    else: break
P(f'  grace: every matched root alive at age 1 is still alive at age {grace} (first possible death at age {grace + 1})')
P('  mean subtree size by age (matched roots): ' + '  '.join(f'a={a}: {size[a][0] / nroots_all[a]:.3f}' for a in (0, 1, 2, 3, 4, 5, 6, 8, 16, 32, 64, 128, 160) if nroots_all.get(a)))
# per-level splitter growth by band
for lo, hi in ((16, 48), (96, 160), (160, NMAX - 1)):
    if hi <= NMAX and S.get(lo):
        g = (S[hi] / S[lo]) ** (1 / (hi - lo)); P(f'  splitter growth per level, depth {lo}..{hi}: {g:.5f}')
# (b) three-generation law on (Y mod 16, M mod 16)
def gen3(Y, Mu):
    nodes = [(Y, Mu)]
    for g in range(3):
        nx = []
        for y, mu in nodes:
            if y & 1: continue
            for b in (0, 1): nx.append((T(y + b * mu), mu * (m if b else 1)))
        nodes = nx
    return sum(1 for y, mu in nodes if not (y & 1))
law = {}; bad = 0
for Y16 in range(0, 16, 2):
    for M16 in range(1, 16, 2):
        vals = {gen3(Y16 + 16 * l, M16 + 16 * ml) for l in range(32) for ml in range(8)}
        if len(vals) != 1: bad += 1
        law[(Y16, M16)] = min(vals)
P(f'  3-generation law: states (Y mod 16, m^U mod 16) with a non-constant count over 256 lifts each: {bad}')
reach = sorted({int(MP[u] % 16) for u in range(64)})
P(f'  m^U mod 16 takes the values {reach}')
fair = {M16: sum(law[(Y, M16)] for Y in range(0, 16, 2)) / 8 for M16 in reach}
P('  fair-coin mean splitting great-grandchildren per splitter, by m^U mod 16: ' + ', '.join(f'{k}: {v:.3f}' for k, v in fair.items()))
P('  law table rows (m^U mod 16 -> counts for Y mod 16 = 0,2,..,14): ' + '; '.join(f'{M16}: ' + ','.join(str(law[(Y, M16)]) for Y in range(0, 16, 2)) for M16 in reach))
wt = {}
for band in sorted(share):
    c = share[band]; tot = sum(c.values())
    mean = sum(law[k] * v for k, v in c.items()) / tot
    y0 = sum(v for (Y, M), v in c.items() if Y % 8 == 0) / tot
    wt[band] = mean
    hi = min(band + 31, NMAX - 3)
    meas = S[hi + 3] / S[hi] if hi + 3 <= NMAX else None
    P(f'  band {band}..{band + 31}: splitters {tot}, share Y = 0 mod 8 {y0:.3f}, weighted 3-gen mean {mean:.4f} (per level {mean ** (1/3):.5f})'
      + (f', measured S(n+3)/S(n) at n = {hi}: {meas:.4f}' if meas else ''))
json.dump({'m': m, 'grace': grace, 'meansize': {a: size[a][0] / nroots_all[a] for a in range(0, 161) if nroots_all.get(a)}, 'Fix': Fix, 'S': S, 'surv': res_a, 'law_bad': bad, 'fair': fair, 'weighted': wt,
           'share': {str(b): {f'{k[0]},{k[1]}': v for k, v in c.items()} for b, c in share.items()}}, open(OUTF + '.json', 'w'))
open(OUTF + '.txt', 'w').write('\n'.join(out) + '\n')
