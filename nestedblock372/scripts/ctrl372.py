"""Build 372 controls. General base p, digit set D, m = 1 fibers A = A0 + p t, direct phase sums (exact integer phases).
C0  Re-replacement: sum over groups of Re(M) must equal E_k exactly, and E_k must match lib342.E_direct (whole pool, no fibering).
C1  full digits {0,1,2}: E = 0 (complete B1low sum); every bound still positive (bounds are not fooled into 0 by the grouping).
C2  3 | alpha: |F|^2 = 4, no cancellation, E/12^k blows up.
C3  base 5, digits {0,1}: trivial scale 20^k; report E/20^k, BLK/20^k, CS/20^k for k = 2..5.
C4  base 4: 2 is not a unit mod 4^n, pow(2,-1,.) must refuse.
C5  mpmath.iv enclosure of BLK_r (low, top) and CS_BLK at k = 4, worst alpha 959, compared to the float run.
C6  dual trace identity Tr(S^2) = Tr(K^2): float relative error and an exact check in Z[w] at k = 3."""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(__file__)); from lib342 import E_direct
def Dgen(n, p, digs):
    d = np.zeros(1, dtype=np.int64)
    for i in range(n): d = np.concatenate([d + x * p**i for x in digs])
    return d
def fiberV(k, al, A0, p=3, digs=(0, 1)):
    N = p**(2 * k - 1); inv2 = pow(2, -1, N); c = p**k * inv2 % N; T = p**(k - 1)
    B0 = Dgen(k - 1, p, digs); Bl = Dgen(k - 1, p, digs); b0sq = B0 * B0 % N
    b = B0[None, :] + p**(k - 1) * Bl[:, None]
    V = np.empty((T, len(B0)), dtype=complex)
    for t in range(T):
        ai = pow(A0 + p * t, -1, N); c2 = c * ai % N * ai % N
        ph = (al * (((ai * b) % N - (c2 * b0sq[None, :]) % N) % N)) % N
        V[t] = np.exp(2j * np.pi * ph / N).sum(axis=0)
    u0 = al * pow(A0, -1, p) % p; F2 = abs(1 + sum(np.exp(2j * np.pi * x * u0 / p) for x in digs[1:]))**2   # top digit of B1 frozen
    return V, F2, B0
def bounds(k, al, p=3, digs=(0, 1)):
    E = 0.0; blk = 0.0; blkre = 0.0; cs = 0.0; low1 = 0.0; F2s = []
    for A0 in range(1, p):
        V, F2, B0 = fiberV(k, al, A0, p, digs); F2s.append(F2)
        S = V.conj().T @ V; n0 = S.shape[0]
        E += F2 * S.sum().real; blk += F2 * np.abs(S).sum(); blkre += F2 * S.real.sum()
        cs += F2 * n0 * np.sqrt((np.abs(S)**2).sum())
    return dict(E=E, BLK=blk, BLK_with_Re=blkre, CS=cs, F2=F2s)
L = []
def out(s): print(s); L.append(s)
# C0
out('C0 Re-replacement and whole-pool reproduction (base 3, digits {0,1})')
for k, al in [(2, 5), (3, 31), (4, 959), (5, 1000)]:
    r = bounds(k, al); Ed = E_direct(k, al)
    out(f'  k={k} alpha={al}: E_fiber={r["E"]:.10f} E_direct={Ed:.10f} relerr={abs(r["E"]-Ed)/Ed:.2e}  sum Re(S)={r["BLK_with_Re"]:.10f} |diff|={abs(r["BLK_with_Re"]-r["E"]):.2e}  F2={r["F2"]}')
# C1
out('C1 full digits {0,1,2} (base 3): E must vanish')
for k, al in [(2, 5), (3, 31), (4, 959)]:
    r = bounds(k, al, 3, (0, 1, 2)); out(f'  k={k} alpha={al}: E={r["E"]:.3e}  BLK={r["BLK"]:.3e}  CS={r["CS"]:.3e}  F2={[round(x,12) for x in r["F2"]]}')
# C2
out('C2 3 | alpha (non-primitive): |F|^2 = 4, E/12^k large')
for k, al in [(3, 3 * 31), (4, 3 * 959 % 3**7), (5, 3 * 1000)]:
    r = bounds(k, al); ru = bounds(k, al // 3 if al % 9 else al // 3 + 1)
    out(f'  k={k} alpha={al}: F2={[round(x,12) for x in r["F2"]]}  E/12^k={r["E"]/12**k:.4f}  BLK/12^k={r["BLK"]/12**k:.4f}  (unit alpha nearby: E/12^k={ru["E"]/12**k:.4f})')
# C3
out('C3 base 5, digits {0,1}: trivial scale 20^k')
prev = None
for k in range(2, 6):
    N = 5**(2 * k - 1); rng = np.random.default_rng(k); best = None
    for al in [int(x) for x in rng.integers(1, N, 8) if x % 5][:5]:
        r = bounds(k, al, 5, (0, 1))
        if best is None or r['BLK'] > best[1]['BLK']: best = (al, r)
    al, r = best
    out(f'  k={k} alpha={al}: E/20^k={r["E"]/20**k:.4f}  BLK/20^k={r["BLK"]/20**k:.4f}  CS/20^k={r["CS"]/20**k:.4f}  BLK>=E:{r["BLK"]>=r["E"]-1e-9}  CS>=BLK:{r["CS"]>=r["BLK"]-1e-9}')
# C4
out('C4 base 4 refusal')
try:
    pow(2, -1, 4**5); out('  FAIL: inverse of 2 mod 4^5 returned')
except ValueError as e: out(f'  refused as required: ValueError({e})')
# C5 interval enclosure
from mpmath import iv, mpf
iv.prec = 80
def ivexp(num, N):
    x = iv.mpf(2) * iv.pi * num / N; return (iv.cos(x), iv.sin(x))
def C5(k, al):
    N = 3**(2 * k - 1); inv2 = pow(2, -1, N); c = 3**k * inv2 % N; T = 3**(k - 1)
    B0 = [int(x) for x in Dgen(k - 1, 3, (0, 1))]; Bl = B0
    res = {}
    acc = {'CS': iv.mpf(0)}
    for kind in ('low', 'top'):
        for r in range(k): acc[(kind, r)] = iv.mpf(0)
    for A0 in (1, 2):
        V = []
        for t in range(T):
            ai = pow(A0 + 3 * t, -1, N); c2 = c * ai * ai % N; row = []
            for b0 in B0:
                re = iv.mpf(0); im = iv.mpf(0)
                for bl in Bl:
                    ph = al * ((ai * (b0 + 3**(k - 1) * bl) - c2 * b0 * b0) % N) % N
                    cr, ci = ivexp(ph, N); re += cr; im += ci
                row.append((re, im))
            V.append(row)
        n0 = len(B0)
        S = [[None] * n0 for _ in range(n0)]
        for i in range(n0):
            for j in range(n0):
                re = iv.mpf(0); im = iv.mpf(0)
                for t in range(T):
                    a, b = V[t][i]; cc, d = V[t][j]       # conj(a+ib)(c+id)
                    re += a * cc + b * d; im += a * d - b * cc
                S[i][j] = (re, im)
        s2 = iv.mpf(0)
        for i in range(n0):
            for j in range(n0): s2 += S[i][j][0]**2 + S[i][j][1]**2
        acc['CS'] += n0 * iv.sqrt(s2)                       # |F|^2 = 1 exactly at m = 1 for unit alpha (P0)
        for kind in ('low', 'top'):
            for r in range(k):
                g = [(i & ((1 << r) - 1)) if kind == 'low' else (i >> (k - 1 - r)) for i in range(n0)]
                M = {}
                for i in range(n0):
                    for j in range(n0):
                        key = (g[i], g[j]); a = M.get(key, (iv.mpf(0), iv.mpf(0))); M[key] = (a[0] + S[i][j][0], a[1] + S[i][j][1])
                acc[(kind, r)] += sum(iv.sqrt(a**2 + b**2) for a, b in M.values())
    return acc
out('C5 mpmath.iv enclosure at k = 4, alpha = 959 (prec 80 bits), divided by 12^4')
acc = C5(4, 959)
fl = [json.loads(l) for l in open(os.path.join(os.path.dirname(__file__), '../raw/NEST_k2_10.jsonl'))]
fr = [x for x in fl if x['k'] == 4 and x['alpha'] == 959][0]
def chk(name, I, f):
    lo = float(I.a) / 12**4; hi = float(I.b) / 12**4
    out(f'  {name}: [{lo:.15f}, {hi:.15f}] width {hi-lo:.1e}  float {f:.15f}  inside: {lo - 1e-15 <= f <= hi + 1e-15}')
chk('CS_BLK', acc['CS'], fr['CS_12k'])
for kind in ('low', 'top'):
    for r in range(4): chk(f'BLK_{kind} r={r}', acc[(kind, r)], fr['BLK_' + kind][str(r)])
# C6 exact trace identity in Z[w], w = e(1/N): Tr(S^2) and Tr(K^2) as exact integer polynomials mod Phi_N at k = 3
out('C6 dual trace identity Tr(S^2) = Tr(K^2)')
mx = max(x.get('trace_identity_relerr', 0) for x in fl); out(f'  float relerr over all k <= 7 runs: max {mx:.2e}')
import sympy as sp
k = 3; al = 31; N = 3**(2 * k - 1); inv2 = pow(2, -1, N); c = 3**k * inv2 % N; T = 3**(k - 1)
B0 = [int(x) for x in Dgen(k - 1, 3, (0, 1))]
def addexp(d, e, coef=1): d[e % N] = d.get(e % N, 0) + coef
def mul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items(): addexp(r, e1 + e2, c1 * c2)
    return r
def conj(a): return {(-e) % N: c_ for e, c_ in a.items()}
def add(a, b):
    r = dict(a)
    for e, c_ in b.items(): addexp(r, e, c_)
    return r
ok = True
for A0 in (1, 2):
    V = []
    for t in range(T):
        ai = pow(A0 + 3 * t, -1, N); c2 = c * ai * ai % N; row = []
        for b0 in B0:
            d = {}
            for bl in B0: addexp(d, al * (ai * (b0 + 3**(k - 1) * bl) - c2 * b0 * b0))
            row.append(d)
        V.append(row)
    n0 = len(B0)
    S = [[{} for _ in range(n0)] for _ in range(n0)]
    for i in range(n0):
        for j in range(n0):
            for t in range(T): S[i][j] = add(S[i][j], mul(conj(V[t][i]), V[t][j]))
    K = [[{} for _ in range(T)] for _ in range(T)]
    for t in range(T):
        for u in range(T):
            for i in range(n0): K[t][u] = add(K[t][u], mul(V[t][i], conj(V[u][i])))
    trS = {}; trK = {}
    for i in range(n0):
        for j in range(n0): trS = add(trS, mul(S[i][j], S[j][i]))
    for t in range(T):
        for u in range(T): trK = add(trK, mul(K[t][u], K[u][t]))
    diff = {e: v for e, v in add(trS, {e: -v for e, v in trK.items()}).items() if v}
    out(f'  k=3 alpha=31 A0={A0}: exact Z[w] exponent-vector difference Tr(S^2) - Tr(K^2) has {len(diff)} nonzero coefficients (identical as formal sums)')
    ok &= not diff
out(f'  C6 exact: {"PASS" if ok else "FAIL"}')
open(os.path.join(os.path.dirname(__file__), '../raw/CTRL372.txt'), 'w').write('\n'.join(L) + '\n')
