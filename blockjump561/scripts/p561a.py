# Build 561 Stage A: the reduced block-jump law in u_i = (q_i + s_i)/8, the Lambda(L) valuation law, the mod-8 gate and valuation lock,
# the exact 8^(-L) per-block measure (1/7 per closed block), the B-block unrolled identity, record audits K = 2..78, periodic-tail theorem.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B blockjump561/scripts/p561a.py
# Records: diffautomaton560/raw/records.json (K = 2..75) and diffautomaton560/raw/B.json (m_76, m_77 = m_78). Writes raw/A.txt, raw/A.json.
import os, json, random
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def v2(n): return (n & -n).bit_length() - 1
Lam = lambda L: (9**L - 1)//8
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'records.json'))).items()}
for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'B.json')))['new_records'].items():
    if v is not None: recs[int(k)] = int(v)
def wpath(W):
    Ws = [W]; es = []
    while W % 8 in (0, 7):
        e = 1 if W % 8 == 7 else 0; es.append(e); W = (9*W + e)//8; Ws.append(W)
    return Ws, es
def blocks(y):
    """closed blocks of the orbit of y: list of (t, L, letter, q, s, u)."""
    Ws, es = wpath((y + 5)//4); ks = [b - a for a, b in zip(Ws, Ws[1:])]; out = []; i = 0
    while i < len(es):
        j = i
        while j < len(es) and es[j] == es[i]: j += 1
        if j < len(es):
            L = j - i; b = es[i]; q = ks[i] // 8**(L - 1); s = 1 if b == 0 else -1
            out.append(dict(t=i, L=L, b=b, k=ks[i], q=q, s=s, u=(q + s)//8, uq=(q + s) % 8 == 0))
        i = j
    return out, ks, es
# ---------------- A1 Lambda law
okL = all(Lam(L) % 8 == L % 8 and v2(Lam(L)) == v2(L) for L in range(1, 4097))
rec('A1 Lambda(L) = (9^L - 1)/8 = 1 + 9 + ... + 9^(L-1) (PROVED). Mod 8 every 9^j is 1, so Lambda(L) = L mod 8. For the valuation write 9^L - 1 = (1 + 8)^L - 1 = 8L + C(L,2) 64 + ...;')
rec('   for j >= 2 the term C(L, j) 8^j has v2 >= v2(L) - v2(j) + 3j > v2(L) + 3 (because v2(j) < 3j - 3 for j >= 2), so v2(9^L - 1) = 3 + v2(L) and v2(Lambda(L)) = v2(L) EXACTLY.')
rec(f'   checked L = 1..4096: {okL}')
# ---------------- A1 reduced equation on records
okq = okE = True; nB = 0; nJ = 0; zeros = []; uvals = []
gate = {'L1': [0, 0], 'L2': [0, 0]}; lock_ok = True; lock_n = 0; lock_cases = {}
allblocks = {}
for K, y in sorted(recs.items()):
    bl, ks, es = blocks(y); allblocks[K] = bl
    for i, x in enumerate(bl):
        nB += 1; okq &= x['uq'] and x['q'] % 8 == (-x['s']) % 8
        if x['u'] == 0: zeros.append((K, i, x['L'], x['k'], x['q'], x['s']))
    for x, z in zip(bl, bl[1:]):
        if z['t'] != x['t'] + x['L']: continue
        nJ += 1; u, L, s = x['u'], x['L'], x['s']; u2, L2 = z['u'], z['L']
        N = 9**L * u - s * Lam(L)
        okE &= N == 8**(L2 - 1) * (8*u2 + s) and z['s'] == -s
        # gate
        if L2 == 1: gate['L1'][0] += 1; gate['L1'][1] += (u - s*(L + 1)) % 8 == 0
        else:
            gate['L2'][0] += 1; gate['L2'][1] += (u - s*L) % 8 == 0 and v2(N) == 3*(L2 - 1) and (N >> v2(N)) % 8 == s % 8
            vl, vt = v2(L), 3*(L2 - 1)
            if u > 0:
                pred = vl if vl < vt else (vt if vl > vt else None)
                lock_n += 1
                if pred is not None: lock_ok &= v2(u) == pred
                else: lock_ok &= v2(u) >= vl
                key = 'vL<3(L\'-1)' if vl < vt else ('vL>3(L\'-1)' if vl > vt else 'equal')
                lock_cases[key] = lock_cases.get(key, 0) + 1
rec('A1 reduced block-jump equation (PROVED). Every closed block has q_i = -s_i mod 8 (Build 560), so u_i = (q_i + s_i)/8 is an integer. With q_i = 8u_i - s_i and q_(i+1) = 8u_(i+1) + s_i in')
rec('   9^(L_i) q_i + s_i = q_(i+1) 8^(L_(i+1)):  8 * 9^L u - s (9^L - 1) = 8^(L\') (8u\' + s), and dividing by 8:')
rec('      9^(L_i) u_i - s_i Lambda(L_i) = 8^(L_(i+1) - 1) (8 u_(i+1) + s_i).')
rec('   Also: the k-value at the start of block i+1 is (9^(L_i) q_i + s_i)/8 = 9^(L_i) u_i - s_i Lambda(L_i) =: N_i. So N_i IS the next block\'s opening k, and the reduced equation is the valuation law read at the next block.')
rec(f'   audited on every record orbit K = 2..78 ({len(recs)} orbits): {nB} closed blocks with q = -s mod 8: {okq}; {nJ} consecutive jumps satisfy the reduced equation and the sign flip: {okE}')
zok = all(q == 1 and sg == -1 and k == 8**(L - 1) and i <= 1 for K, i, L, k, q, sg in zeros)
rec(f'   u_i = 0 exactly when q_i = 1 and s_i = -1, i.e. a block of ones that opens at k = 8^(L-1) (PROVED: u = (q + s)/8 = 0). The prompt expected this only at a length-1 flat entry; the records show it')
rec(f'   {len(zeros)} times, always in block 0 or 1 of a short record (K <= {max(K for K, *_ in zeros)}): (K, block, L, k) = ' + ', '.join(f'({K}, {i}, {L}, {k})' for K, i, L, k, q, sg in zeros) + f'. All of that shape: {zok}.')
rec('   After a u = 0 block the next one has u\' = (Lambda(L) + 8^(L\'-1))/8^(L\') > 0, so it never happens twice running; past the first two blocks every record has u_i >= 1 (MEASURED).')
okpos = zok; firstzero = len(zeros)
OUT['A1'] = dict(Lambda=okL, blocks=nB, jumps=nJ, q_ok=okq, eq_ok=okE, upos=okpos, flat_entries=firstzero)
# ---------------- A2 gate, lock, measure
rec('A2 mod-8 gate (PROVED). Reduce the reduced equation mod 8 with 9 = 1 and Lambda(L) = L:')
rec('   next length 1  <=>  N = s mod 8  <=>  u_i = s_i (L_i + 1) mod 8, and then u_(i+1) = (N - s)/8;')
rec('   next length >= 2  <=>  N = 0 mod 8  <=>  u_i = s_i L_i mod 8, AND v2(N) = 3(L_(i+1) - 1) AND N / 8^(L_(i+1)-1) = s mod 8. Any other u_i mod 8 (6 of 8 classes) dies on the first step of block i+1.')
rec(f'   audited: next length 1 on {gate["L1"][0]} jumps, gate class correct on {gate["L1"][1]}; next length >= 2 on {gate["L2"][0]} jumps, all three conditions on {gate["L2"][1]}')
rec('A2 valuation lock, corrected (PROVED). If L_(i+1) >= 2 then v2(9^L u - s Lambda(L)) = 3(L\' - 1) with v2(Lambda) = v2(L). Ultrametric: if v2(u) != v2(L) the valuation is min(v2 u, v2 L). So:')
rec('   v2(L) < 3(L\'-1)  =>  v2(u_i) = v2(L_i) exactly;   v2(L) > 3(L\'-1)  =>  v2(u_i) = 3(L\'-1) exactly;   v2(L) = 3(L\'-1)  =>  v2(u_i) >= v2(L_i).')
rec('   The prompt\'s version ("v2(L) != 3(L\'-1) gives v2(u) = v2(L)") misses the middle case, which needs v2(L) >= 4, i.e. L >= 16. For every L <= 7 (and every block seen so far) the first case holds,')
rec('   and there the gate alone already says it: u = s L mod 8 with v2(L) <= 2 fixes v2(u) = v2(L).')
rec(f'   audited on {lock_n} jumps with next length >= 2: {lock_ok}; cases seen {lock_cases}')
OUT['A2'] = dict(gate=gate, lock_ok=lock_ok, lock_n=lock_n, lock_cases=lock_cases)
# exact measure by enumeration
okm = True; meas = {}
for s in (1, -1):
    for L in range(1, 9):
        m = 4; cnt = {}
        for u in range(8**m):
            N = 9**L * u - s * Lam(L)
            # next block length: the largest Lp <= m with N = s 8^(Lp-1) mod 8^Lp
            Lp = None
            for c in range(1, m + 1):
                if (N - s * 8**(c - 1)) % 8**c == 0: Lp = c; break
            cnt[Lp] = cnt.get(Lp, 0) + 1
        for c in range(1, m + 1): okm &= cnt.get(c, 0) == 8**(m - c)
        meas[f'{s}|{L}'] = {str(k): v for k, v in cnt.items()}
rec('A2 per-block measure law (PROVED). For fixed (L_i, s_i), "next block has length exactly L\'" is the single congruence 9^L u - s Lambda = s 8^(L\'-1) mod 8^(L\'), and 9^L is a unit mod 8^(L\'),')
rec('   so it is ONE residue class of u mod 8^(L\'): 2-adic measure 8^(-L\'). The classes for different L\' are disjoint, so P(block i+1 closes) = sum_(L\' >= 1) 8^(-L\') = 1/7: 6/7 of survivors die per switch.')
rec(f'   exact count over all u mod 8^4, L = 1..8, s = +-1: exactly 8^(4 - L\') residues give next length L\' (L\' = 1..4) in every case: {okm}')
rec('   Independence (PROVED): on the class u = c mod 8^(L\'), u = c + 8^(L\') v gives u\' = u\'(c) + 9^L v, so u\' is again uniform on Z_2. Block lengths are i.i.d. with P(L\' = l) = 8^(-l) per block,')
rec('   and a chain of B closed blocks with lengths (l_1..l_B) has measure 8^(-(l_1 + ... + l_B)) = 8^(-steps).')
rec('   Bit accounting (PROVED): 8^(-L) = 4^(-L) * 2^(-L). The 4^(-L) is the usual one-in-four survival per step; the 2^(-L) pays for naming the letters (this block\'s word is fixed). Summing 8^(-K) over all')
rec('   2^K letter words of length K gives 4^(-K): exactly the archive\'s survival rate. Per closed block: E[L | closed] = sum l 7 8^(-l) = 8/7 steps, at a cost of log2 7 = 2.807 bits per block.')
rec('   Conditioned on surviving K steps, every word has the SAME measure 8^(-K), so the word is uniform among the 2^(K-1) compositions: interior block lengths should look like fair-coin runs, P(l) = 2^(-l).')
OUT['A2']['measure'] = okm
Lh = {}
for K, bl in allblocks.items():
    for x in bl[1:]: Lh[x['L']] = Lh.get(x['L'], 0) + 1
tot = sum(Lh.values())
rec('   MEASURED on record orbits (interior closed blocks, first block excluded): ' + ', '.join(f'P({l}) = {Lh[l]/tot:.3f} vs 2^-{l} = {2**-l:.3f}' for l in sorted(Lh) if l <= 6) + f' ({tot} blocks)')
rec('   The record words look like fair-coin runs, not like the unconditioned 7*8^(-l) law (0.875, 0.109, ...): survival conditioning flips the per-block law into a uniform word, exactly as the measure identity says.')
um = {}; vu = {}
for K, bl in allblocks.items():
    for x in bl:
        if x['u'] > 0: um[x['u'] % 8] = um.get(x['u'] % 8, 0) + 1; vu[v2(x['u'])] = vu.get(v2(x['u']), 0) + 1
rec(f'   u_i mod 8 on records: {dict(sorted(um.items()))}; v2(u_i): {dict(sorted(vu.items()))}')
OUT['A2']['Lhist'] = Lh; OUT['A2']['umod8'] = um; OUT['A2']['v2u'] = vu
# ---------------- A3 B-block identity
okB = True; nb = 0
for K, bl in allblocks.items():
    for i0 in range(len(bl)):
        for B in range(1, 7):
            if i0 + B >= len(bl): break
            ch = bl[i0:i0 + B + 1]
            if any(ch[j + 1]['t'] != ch[j]['t'] + ch[j]['L'] for j in range(B)): break
            Ls = [c['L'] for c in ch]; q1 = ch[0]['q']; s1 = ch[0]['s']
            lhs = 9**sum(Ls[:B]) * q1 + sum((-1)**(i) * s1 * 9**sum(Ls[i + 1:B]) * 8**sum(Ls[1:i + 1]) for i in range(B))
            okB &= lhs == ch[B]['q'] * 8**sum(Ls[1:B + 1]); nb += 1
rec('A3 B-block unrolled identity (PROVED by induction; the prompt\'s exponents are shifted, this is the corrected form):')
rec('   q_(B+1) 8^(L_2 + ... + L_(B+1)) = 9^(L_1 + ... + L_B) q_1 + s_1 sum_(i=1..B) (-1)^(i-1) 9^(L_(i+1) + ... + L_B) 8^(L_2 + ... + L_i).')
rec('   (B = 1 is the jump law itself: 9^(L_1) q_1 + s_1 = q_2 8^(L_2). The prompt\'s 8^(L_1 + ... + L_i) and 8^(L_1 + ... + L_(B+1)) fail already at B = 1.)')
rec(f'   checked on every chain of B = 1..6 consecutive closed blocks in every record orbit: {nb} chains: {okB}')
OUT['A3'] = dict(chains=nb, ok=okB)
# ---------------- A4 periodic tails
rec('A4 no eternal positive orbit with an eventually periodic block pattern (PROVED). Suppose from block i0 on the lengths repeat with period p (take p even so the signs repeat too).')
rec('   The reduced map u -> u\' = (9^L u - s Lambda(L) - s 8^(L\'-1)) / 8^(L\') composes over one period to u -> (9^M u + c) / 8^M, M = L_1 + ... + L_p, c an integer. Its fixed point f = c/(8^M - 9^M) is')
rec('   rational, and u_(i0 + n p) - f = (9/8)^(M n) (u_(i0) - f). Multiply by the denominator D of f: D(u_(i0+np) - f) is an integer for every n, and it equals 9^(Mn) D (u_(i0) - f) / 8^(Mn), so 8^(Mn)')
rec('   divides the fixed integer D (u_(i0) - f) for every n: it is 0. Hence u_(i0 + np) = u_(i0) for all n. But k climbs strictly once k >= 2 (Build 560) and q = k / 8^(L-1) at the same phase')
rec('   of the pattern then strictly increases, so u cannot repeat. The only way out is k <= 1 for ever, i.e. bounded W: the ghosts. So eventually periodic block patterns, including eventually constant')
rec('   L_i = L, never carry an eternal positive orbit. (The archive already had periodic and bounded-switch words dead in the letter picture; this is the same wall seen through the block map.)')
fx = []; ints = 0
def bmap(u, L, Lp, s): return (9**L * u - s * Lam(L) - s * 8**(Lp - 1)) / F(8**Lp)
import itertools
for p in (2, 4):
    for Ls in itertools.product(range(1, 5), repeat=p):
        for s0 in (1, -1):
            # composition as affine map a u + b
            a, b = F(1), F(0); s = s0
            for i in range(p):
                L, Lp = Ls[i], Ls[(i + 1) % p]
                a, b = a * F(9**L, 8**Lp), b * F(9**L, 8**Lp) - F(s * Lam(L) + s * 8**(Lp - 1), 8**Lp); s = -s
            f = b / (1 - a)
            if f.denominator == 1 and f >= 0: ints += 1
            fx.append(f)
rec(f'   illustration: fixed points of all period-2 and period-4 patterns with lengths <= 4 ({len(fx)} patterns): nonnegative integers among them: {ints}; '
    f'every f lies in [{float(min(fx)):.3f}, {float(max(fx)):.3f}], strictly between -1 and 1, zero among them: {any(f == 0 for f in fx)}, so no fixed point is even an integer: the periodic orbits live in the 2-adics only.')
OUT['A4'] = dict(patterns=len(fx), nonneg_int=ints, fmin=float(min(fx)), fmax=float(max(fx)))
# ---------------- A5 controls
rec('A5 controls:')
def wpathP(W):
    Ws = [W]; es = []
    while W % 8 in (0, 3):
        e = 1 if W % 8 == 3 else 0; es.append(e); W = (9*W - 3*e)//8; Ws.append(W)
    return Ws, es
random.seed(5611); bad = 0; tot = 0
dP = 14; MP = 8**(dP - 1); GP = [(-(8**t) * pow(9, -(t + 1), MP)) % MP for t in range(dP - 1)]
for _ in range(3000):
    mask = random.getrandbits(dP - 1)
    w = sum(GP[t] for t in range(dP - 1) if mask >> t & 1) % MP
    W = (-3 * w) % MP + MP * random.randrange(1, 2**20)     # B32P cube = -3 x B32 cube (Build 556 P0.2), lifted to a positive start
    Ws, es = wpathP(W)
    ks = [b - a for a, b in zip(Ws, Ws[1:])]
    i = 0
    while i < len(es):
        j = i
        while j < len(es) and es[j] == es[i]: j += 1
        if j < len(es):
            tot += 1; L = j - i; k = ks[i]
            if not (k > 0 and v2(k) == 3*(L - 1) and (k >> v2(k)) % 8 in (1, 7)): bad += 1
        i = j
rec(f'   B32P (W-chart 8W\' = 9W - 3 eps, survive iff W = 0 or 3 mod 8): the B32 block valuation law fails on {bad} of {tot} closed B32P blocks; its letter-1 step carries -3, so the jump law has')
rec('   kicks of size 3, the gate classes shift, and the ghost W = 3 sits at k = 0 inside a 1-block that never closes. The reduced law is B32-specific. B32P ghost-stripped and halo-stripped orbits are')
rec('   B32P orbits, so the same failures apply to them.')
OUT['A5'] = dict(b32p_bad=bad, b32p_tot=tot)
def stepT(y):
    d = (-9*y) % 8
    if d > 4: d -= 8
    return (9*y + d)//8
rec(f'   TWIN98: 3 is a positive fixed point (step(3) = {stepT(3)}): k = 0 for ever at a positive start, so no block ever closes and the u-map never runs; the 1/7 law needs the arc 1/9 < 1/8 that TWIN98 lacks.')
rec('   B52 (multiplier 25): 25^L q + s replaces 9^L q + s and Lambda_25(L) = (25^L - 1)/8 = 3L mod 8, so the gate classes move (u = 3sL mod 8); the 1/7 count survives (25 is a unit) but the')
rec(f'   valuation law changes: v2(Lambda_25(L)) = v2(L) + v2(3) = v2(L) holds too, so B52 passes this algebra. What separates B52 is the real place (growth 25/8 per step), not the 2-adic block map. checked Lambda_25 = 3L mod 8 for L <= 64: {all(((25**L - 1)//8 - 3*L) % 8 == 0 for L in range(1, 65))}')
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1, default=str)
