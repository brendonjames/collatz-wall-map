# Build 576: exact diagnosis of the lone-47 survivors of cell (c, t) = (531440, 62157) after the 549 chain 108 -> 60 -> 90 at threshold 48.
# Reads raw/surv90.txt.gz (offray576 DUMPFIN: "n_residue modulus nx D:bound ..."), recomputes every bound B_L for L in the full chain
# (72, 78, 48, 54, 108, 60, 90) from scratch in Python integers, finds which modulus binds at each 47 pair, reads the ternary shape of the
# binding remainder, and tests the survivors' n residues for shared structure.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B offray47_576/scripts/p576.py  -> raw/A.txt, raw/A.json
import os, json, math, collections
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
c, t = 531440, 62157; P13 = 3**13; K = pow(2, c, P13)
def s3(x):
    s = 0
    while x: s += x % 3; x //= 3
    return s
wk = s3(K); LS = (72, 78, 48, 54, 108, 60, 90)
CTX = {}
for L in LS:
    M = 3**L - 1; v = (M & -M).bit_length() - 1; Mo = M >> v
    Q = []; acc = 0
    for e in range(2*L): Q.append(acc); acc = (acc + 3**((13 + e) % L)) % M
    CTX[L] = (M, v, Mo, Q)
def bounds(n, x):   # x = the engine's clock index: x mod 2L is the upper-zero offset e = D - 13 mod 2L for every L
    out = {}
    for L in LS:
        M, v, Mo, Q = CTX[L]; Y = ((pow(2, n - v, Mo) << v) - K) % M; e = x % (2*L); V = (Q[e] - Y) % M
        out[L] = 13 - wk + (s3(V) if V else 0)
    return out
rows = []
import gzip
for ln in gzip.open(os.path.join(RAW, 'surv90.txt.gz'), 'rt'):
    p = ln.split(); n = int(p[0]); Mod = int(p[1])
    for tok in p[3:]:
        x, b = map(int, tok.split(':')); rows.append((n, Mod, x, b))
Mod = rows[0][1]; P = 0
rec(f'A0 cell (c, t) = ({c}, {t}), K = 2^c mod 3^13 = {K}, wt3(K) = {wk}; survivors after 108 -> 60 -> 90 at threshold 48: '
    f'{len(set(r[0] for r in rows))} residues n mod {Mod} (2^{math.log2(Mod):.2f}), {len(rows)} (n, D) pairs')
# the D residue x is D mod P with P = lcm of 2L over the chain
P = 1
for L in LS: P = P * 2*L // math.gcd(P, 2*L)
ok = True; hist = collections.Counter(); bind = collections.Counter(); pairs47 = []
for n, Md, x, b in rows:
    B = bounds(n, x); j = max(B.values()); ok &= j == b; hist[b] += 1
    if b == 47:
        top = [L for L in LS if B[L] == j]; bind[tuple(top)] += 1; pairs47.append((n, x, B))
rec(f'A1 every stored bound recomputed from scratch in Python as max over L in {LS} of B_L at clock index x (e = x mod 2L; clock mod {P}): {ok}')
rec(f'   joint bound histogram over the surviving pairs: {dict(sorted(hist.items()))}')
rec(f'   pairs at exactly 47: {len(pairs47)}; the modulus (or tie) that attains the max at those pairs: {dict(bind)}')
OUT['A1'] = dict(ok=ok, hist=dict(hist), n47=len(pairs47), bind={str(k): v for k, v in bind.items()})
# A2 the per-L profile of the 47 pairs
prof = collections.Counter(tuple(B[L] for L in LS) for n, x, B in pairs47)
rec(f'A2 bound profile (B_72, B_78, B_48, B_54, B_108, B_60, B_90) at the 47 pairs, with multiplicity (top 8):')
for k, v in prof.most_common(8): rec(f'   {k}: {v}')
OUT['A2'] = {str(k): v for k, v in prof.most_common(20)}
# A3 D structure and n structure
Ds = collections.Counter(x for n, x, B in pairs47)
rec(f'A3 clock residues x (mod {P}) carrying a 47: {len(Ds)} distinct: {sorted(Ds)}; offsets e = x mod 2L by L: ' + '; '.join(f'L {L}: {sorted(set(x % (2*L) for x in Ds))}' for L in LS))
o72 = 70607251260
rec(f'   the cell fixes n mod o72 = {o72} (every lift adds a multiple of o72); the 924 residues are distinct mod {Mod}: {len(set(n for n, x, B in pairs47))}')
rec(f'   n mod o72 over the residues: {sorted(set(n % o72 for n, x, B in pairs47))[:5]}')
ns = sorted(set(n for n, x, B in pairs47))
for m in (16, 32, 64, 128, 11, 13, 17, 19, 23):
    rec(f'   n mod {m:3d} (divides o72: {o72 % m == 0}) over the {len(ns)} residues: {sorted(collections.Counter(n % m for n in ns).items())[:12]}')
OUT['A3'] = dict(nD=len(Ds), ns=len(ns))
# A4 the ternary shape of the binding remainder at L = 108 for the 47 pairs: where its nonzero trits sit
L = 108; M, v, Mo, Q = CTX[L]; shapes = collections.Counter(); lens = []
for n, x, B in pairs47[:200]:
    Y = ((pow(2, n - v, Mo) << v) - K) % M; e = x % (2*L); V = (Q[e] - Y) % M
    tr = []; z = V
    for i in range(L): tr.append(z % 3); z //= 3
    nz = [i for i, d in enumerate(tr) if d]; lens.append(len(nz))
    # longest circular run of zero trits
    s = ''.join('0' if d == 0 else 'x' for d in tr) * 2; run = max(len(r) for r in s.split('x'))
    shapes[(len(nz), min(run, L))] += 1
rec(f'A4 L = 108 remainder V at the 47 pairs: (number of nonzero trits, longest circular run of zero trits) -> count: {dict(shapes.most_common(10))}')
rec(f'   a uniform residue mod 3^108 - 1 has about 72 nonzero trits and a longest zero run of about 4; these have {min(lens)}..{max(lens)} nonzero trits')
OUT['A4'] = {str(k): v for k, v in shapes.most_common(20)}
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
