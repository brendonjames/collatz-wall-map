# Build 560 Stage A: the first-difference identity k_t = W_(t+1) - W_t, the 2-state (k, eps) transducer, the block valuation law,
# the compressed block-jump chart and the difference tower. Exact integers / Fractions throughout.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B diffautomaton560/scripts/p560a.py
# Records: K = 2..20 from the full cube here, K = 21..72 from circlearc555/raw/cross.jsonl and big67.jsonl, K = 73..75 from circlearc555/raw/B.json.
# Writes raw/A.txt, raw/A.json, raw/records.json.
import os, json, random, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
def wpath(W, cap=10**6):
    """W-chart orbit while it survives: list of (W_t, eps_t); the last entry is the first W that fails the test."""
    out = []
    for _ in range(cap):
        r = W % 8
        if r not in (0, 7): out.append((W, None)); return out
        e = 1 if r == 7 else 0; out.append((W, e)); W = (9*W + e)//8
    return out
# ---------------- records
recs = {}
for K in range(2, 21):
    n = 3*K - 3; M = 1 << n; G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1)]; S = [0]
    for g in G: S = S + [(v + g) % M for v in S]
    recs[K] = min(4*W - 5 for W in S if W >= 2 and freerun(4*W - 5) >= K)
for ln in list(open(os.path.join(ROOT, 'circlearc555', 'raw', 'cross.jsonl'))) + list(open(os.path.join(ROOT, 'circlearc555', 'raw', 'big67.jsonl'))):
    r = json.loads(ln)
    for K, v in r['ladder'].items():
        K = int(K)
        if 21 <= K <= 72: recs.setdefault(K, int(v['m'])); recs[K] = min(recs[K], int(v['m']))
for K, v in json.load(open(os.path.join(ROOT, 'circlearc555', 'raw', 'B.json')))['records'].items(): recs[int(K)] = int(v)
okr = all(freerun(recs[K]) >= K for K in recs) and sorted(recs) == list(range(2, 76))
rec(f'records m_K for K = 2..75 assembled (2..20 from the cube here, 21..75 from the Build 555 runs): {len(recs)} values, each free-runs >= K: {okr}')
json.dump({str(k): str(v) for k, v in recs.items()}, open(os.path.join(RAW, 'records.json'), 'w'), indent=0)
# ---------------- A1 nearest integer = first difference
def nearest_check(W0, eps):
    """555's lift: beta from the finite-horizon arc midpoint; k_t = nearest integer to beta (9/8)^t. Compare with W_(t+1) - W_t."""
    K1 = len(eps); A = sum(F(e) * F(8, 9)**s for s, e in enumerate(eps)) / 9
    lo = (W0 + A) / 8; hi = (W0 + A + F(8, 9)**K1) / 8; beta = (lo + hi) / 2
    W = W0; x = beta; ok = True
    for t in range(K1):
        k = math.floor(x + F(1, 2)); Wn = (9*W + eps[t])//8
        ok &= k == Wn - W == (W + 1)//8 == (W + eps[t])//8
        W = Wn; x = x * F(9, 8)
    return ok
okn = True
for K, y in recs.items():
    W0 = (y + 5)//4; p = wpath(W0); eps = [e for w, e in p if e is not None][:K - 1]
    okn &= nearest_check(W0, eps)
random.seed(560); nr = 0
while nr < 2000:
    y = random.randrange(3, 2**82, 4); W0 = (y + 5)//4; p = wpath(W0); eps = [e for w, e in p if e is not None]
    if not eps: continue
    okn &= nearest_check(W0, eps); nr += 1
rec('A1 nearest integer = first difference (PROVED). With X_t = W_t + theta_t and beta (9/8)^t = X_t/8: letter 0 means W_t = 0 mod 8 and theta_t/8 in [0, 1/9], so the nearest integer is W_t/8;')
rec('   letter 1 means W_t = 7 mod 8 and X_t/8 = (W_t + 1)/8 - (1 - theta_t)/8, so it is (W_t + 1)/8. Both are (W_t + eps_t)/8 = floor((W_t + 1)/8) = W_(t+1) - W_t, because 8 W_(t+1) = 9 W_t + eps_t.')
rec(f'   audited in exact Fractions at the midpoint of the finite-horizon beta arc: all {len(recs)} records K = 2..75 and 2,000 random starts below 2^82, every surviving step: {okn}')
# climb
okc = True; eq = 0
for K, y in recs.items():
    p = wpath((y + 5)//4); ks = [p[t + 1][0] - p[t][0] for t in range(len(p) - 1)]
    okc &= ks[0] >= 1 and all(b >= a for a, b in zip(ks, ks[1:])) and all(b > a for a, b in zip(ks, ks[1:]) if a >= 2)
    eq += sum(1 for a, b in zip(ks, ks[1:]) if a == b)
rec('A1 climb (PROVED): 8 k_(t+1) = 9 k_t + s_t gives k_(t+1) - k_t = (k_t + s_t)/8, an integer >= 0 when k_t >= 1, zero only at k_t = 1, s_t = -1; strictly positive (so >= 1) once k_t >= 2, i.e. W_t >= 15.')
rec(f'   a start with W_0 >= 2 that passes one W-test has W_0 >= 7, so k_0 >= 1. Checked on every record orbit (whole surviving run): {okc}; flat steps (k_t = k_(t+1) = 1) seen: {eq}')
gh = []
for y, mach in ((-5, 'B32'), (-9, 'B32')):
    W = (y + 5)//4; gh.append((y, W, (W + 1)//8))
rec(f'   ghosts: y = -5 -> W = 0, k = 0; y = -9 -> W = -1, k = floor(0/8) = 0; B32P y = 7 -> W = 3, k = (W - 3 eps)/8 = 0. So all three ghosts sit at k = 0 for ever: {all(k == 0 for _, _, k in gh) and (3 - 3)//8 == 0}')
# ---------------- A2 transducer
def trans(k, e):
    r = k % 8
    if e == 0:
        if r == 0: return 9*k//8, 0
        if r == 7: return (9*k + 1)//8, 1
        return None
    if r == 0: return 9*k//8, 1
    if r == 1: return (9*k - 1)//8, 0
    return None
mism = 0; nsteps = 0
def audit(W0):
    global mism, nsteps
    p = wpath(W0)
    for t in range(len(p) - 1):
        W, e = p[t]; Wn, en = p[t + 1]; k = Wn - W
        nxt = trans(k, e) if en is not None else None
        if en is None:
            # W_(t+1) dies: the transducer must HALT on (k_t, eps_t)
            if trans(k, e) is not None: mism += 1
            continue
        kn = p[t + 2][0] - Wn if t + 2 < len(p) else None
        if nxt is None or nxt[1] != en or (kn is not None and nxt[0] != kn): mism += 1
        if W != 8*k - e: mism += 1
        nsteps += 1
for K, y in recs.items(): audit((y + 5)//4)
random.seed(5600); n2 = 0
while n2 < 200000:
    y = random.randrange(3, 2**82, 4); W0 = (y + 5)//4
    if W0 < 2: continue
    audit(W0); n2 += 1
rec('A2 the 2-state transducer (PROVED). W_t = -eps_t mod 8 and W_(t+1) = W_t + k_t, so step t+1 survives iff k_t - eps_t = 0 or -1 mod 8:')
rec('   state 0: k = 0 -> (9k/8, 0); k = 7 -> ((9k+1)/8, 1); anything else halts.   state 1: k = 0 -> (9k/8, 1); k = 1 -> ((9k-1)/8, 0); anything else halts.')
rec('   The third residue of {0, 1, 7} is the illegal double switch (eps would have to be -1 or 2). Note W_t = 8 k_t - eps_t: the transducer is the W-chart in new coordinates, nothing more and nothing less.')
rec(f'   audited step by step on all {len(recs)} records and 200,000 random starts below 2^82 ({nsteps} surviving steps plus every death step): mismatches {mism}')
OUT['A1'] = dict(nearest=okn, climb=okc, flat=eq); OUT['A2'] = dict(mismatches=mism, steps=nsteps)
# ---------------- A3 blocks
def blocks(eps):
    out = []; i = 0
    while i < len(eps):
        j = i
        while j < len(eps) and eps[j] == eps[i]: j += 1
        out.append((i, j - i, eps[i], j < len(eps))); i = j
    return out
okb = True; okj = True; nb = 0; nj = 0; Lmax = {0: 0, 1: 0}; Lhist = {}
chart = {}
for K, y in sorted(recs.items()):
    p = wpath((y + 5)//4); eps = [e for w, e in p if e is not None]; Ws = [w for w, e in p]
    ks = [Ws[t + 1] - Ws[t] for t in range(len(eps))]      # k_t for every surviving step (W_(t+1) exists even if it dies next)
    bl = blocks(eps); qs = []
    for (t, Lb, b, closed) in bl:
        if not closed: continue                          # last block: its exit letter is not inside the survivor
        k = ks[t]; v = (k & -k).bit_length() - 1; q = k // 8**(Lb - 1)
        okb &= v == 3*(Lb - 1) and q % 8 == (7 if b == 0 else 1) and k >= (7 if b == 0 else 1) * 8**(Lb - 1)
        nb += 1; Lmax[b] = max(Lmax[b], Lb); Lhist[Lb] = Lhist.get(Lb, 0) + 1
        qs.append((t, Lb, b, q))
    for (t1, L1, b1, q1), (t2, L2, b2, q2) in zip(qs, qs[1:]):
        s = 1 if b1 == 0 else -1; N = 9**L1 * q1 + s
        okj &= N % 8**L2 == 0 and N // 8**L2 == q2 and q2 % 8 == (7 if b2 == 0 else 1) and t2 == t1 + L1; nj += 1
    if K >= 20: chart[K] = [(Lb, b) for (t, Lb, b, c) in bl]
rec('A3 block valuation law (PROVED). Inside a block of L equal letters b the steps hold (s = 0), so k_(t+j+1) = 9 k_(t+j)/8 and every k before the last is 0 mod 8; at the exit the switch forces')
rec('   k_(t+L-1) = 7 (b = 0) or 1 (b = 1) mod 8. Since k_t = 8^(L-1) 9^(-(L-1)) k_(t+L-1) and 9 = 1 mod 8: v2(k_t) = 3(L-1) EXACTLY and k_t / 8^(L-1) = 7 or 1 mod 8.')
rec('   So a closed block of L zeros needs k_t >= 7 8^(L-1), a block of L ones needs k_t >= 8^(L-1). Since k_t < beta (9/8)^t + 1/9, a block of length L cannot start before (9/8)^t beta > 8^(L-1) - 1/9.')
rec(f'   audited on every closed block of every record orbit K = 2..75 ({nb} blocks): {okb}; longest closed 0-block {Lmax[0]}, longest closed 1-block {Lmax[1]}; block-length histogram {dict(sorted(Lhist.items()))}')
rec('A3 compressed block-jump law (PROVED). With q_i = k_(t_i) / 8^(L_i - 1) and s_i = +1 after a 0-block, -1 after a 1-block: 9^(L_i) q_i + s_i = q_(i+1) 8^(L_(i+1)), i.e.')
rec('   9^(L_i) q_i + s_i = 0 mod 8^(L_(i+1)) with v2 EXACTLY 3 L_(i+1) and odd part q_(i+1) = 1 or 7 mod 8 (the next block\'s letter). Of the odd parts only two of the four classes mod 8 are allowed,')
rec('   and v2 must be a multiple of 3: the next block length is READ OFF the 2-adic valuation of 9^L q + s, and the remaining two bits of the odd part decide life or death.')
rec(f'   audited on every consecutive pair of closed blocks of every record orbit ({nj} jumps): {okj}')
rec('   block words (L, letter) of a few records:')
for K in (20, 40, 60, 75):
    rec(f'     K {K}: ' + ' '.join(f'{L}{"a" if b == 0 else "b"}' for L, b in chart[K]) + '   (a = block of 0s, b = block of 1s; the last block is cut by the horizon)')
# death mechanism in the compressed chart
rec('   So an orbit dies exactly when some 9^L q + s has a valuation that is not a multiple of 3, or an odd part of the wrong class (3, 5 or the same letter again) mod 8. Survival is a chain of 2-adic checks with 3-bit granularity.')
OUT['A3'] = dict(blocks=nb, ok=okb, jumps=nj, jump_ok=okj, Lmax=Lmax, Lhist=Lhist, words={K: chart[K] for K in (20, 40, 60, 75)})
# ---------------- A4 difference tower
okt = True; nt = 0
for K, y in recs.items():
    p = wpath((y + 5)//4); Ws = [w for w, e in p]; eps = [e for w, e in p if e is not None]
    for r in range(0, 6):
        D = Ws[:]; E = eps[:]
        for _ in range(r): D = [b - a for a, b in zip(D, D[1:])]; E = [b - a for a, b in zip(E, E[1:])]
        for t in range(min(len(D) - 1, len(E))):
            okt &= 8*D[t + 1] - 9*D[t] == E[t]; nt += 1
rec('A4 difference tower (PROVED): 8 W_(t+1) - 9 W_t = eps_t is linear with constant coefficients, so applying the r-th difference gives 8 k^(r)_(t+1) - 9 k^(r)_t = Delta^r eps_t wherever both sides are defined.')
rec(f'   checked for r = 0..5 on every record orbit ({nt} equations): {okt}. Delta^r eps takes values in [-2^(r-1), 2^(r-1)], so the tower trades letters for ever larger kicks: only r = 1 is a 3-state law.')
OUT['A4'] = dict(ok=okt, n=nt)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1, default=str)
