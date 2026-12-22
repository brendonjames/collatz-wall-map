# Build 573: two-orbit repulsion between survivors (exact). Reads raw/mingap_B32.txt (mingap573 output, n = 2..NMAX) and the deep start lists
# of blockjump561 (W < 2^159, free run >= 72), mitm82_570 and mitm84_571 (if present, read-only).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B pairblock573/scripts/p573.py  -> raw/A.txt, raw/A.json
import os, json, gzip, math, re
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def v2(n): return (n & -n).bit_length() - 1
def mask_of(W, n):                     # read the switch word of a corner from the W chart (as ladder561 does)
    w = W; word = 0
    for i in range(n):
        if ((w + 1) & 7) > 1: return None
        if w & 1: word |= 1 << i
        w = w + ((w + 1) >> 3)
    return word
rec('A1 2-ADIC REPULSION (PROVED). Two corners of C_n whose switch words first differ at index r differ by')
rec('   (eps_r - eps\'_r) g_r + sum_(j > r) (eps_j - eps\'_j) g_j, and g_j = -8^j 9^-(j+1) has 2-adic valuation exactly 3j. So the difference has')
rec('   valuation EXACTLY 3r: v_2(W - W\') = 3r. Corners sharing a prefix of r switches are congruent mod 8^r and never mod 8^(r+1).')
rec('   Consequence: |W - W\'| >= 8^r for any two distinct survivors (as integers, not just residues) whose words share r switches.')
ok = True; nchk = 0
import random
rng = random.Random(573)
for _ in range(3000):
    n = rng.randrange(3, 30); q = 8**n; g = [(-(8**j) * pow(9, -(j + 1), q)) % q for j in range(n)]
    a = rng.randrange(2**n); b = rng.randrange(2**n)
    if a == b: continue
    Wa = sum(g[j] for j in range(n) if a >> j & 1) % q; Wb = sum(g[j] for j in range(n) if b >> j & 1) % q
    r = v2(a ^ b); ok &= v2((Wa - Wb) % q) == 3*r; nchk += 1
rec(f'   checked on {nchk} random corner pairs (n = 3..29): {ok}')
OUT['A1'] = ok
rec('')
rec('A2 THE MINIMUM GAP OF C_n ON THE CIRCLE Z/8^n (exact, every corner enumerated and sorted, C engine mingap573).')
rec('   The smallest gap is ALWAYS 1, between the two ghosts: W = -1 (all-ones word, y = -9) and W = 0 (all-zero word, y = -5). They are adjacent')
rec('   integers for every n. Excluding that pair, the next-smallest gap g2(n), its endpoints\' shared switch prefix r, and g2/4^n:')
rows = []
for ln in open(os.path.join(RAW, 'mingap_B32.txt')):
    p = ln.split()
    if not p or p[0] != 'n': continue
    n = int(p[1]); gmin = int(p[7]); a = int(p[9]); b = int(p[11]); g2 = int(p[13]); cnt = int(p[15])
    rows.append(dict(n=n, gmin=gmin, a=a, b=b, g2=g2, cnt=cnt))
okg = all(r['gmin'] == 1 and r['cnt'] == 1 and r['a'] == 8**r['n'] - 1 and r['b'] == 0 for r in rows)
rec(f'   ghost pair is the unique minimum at every n = {rows[0]["n"]}..{rows[-1]["n"]}: {okg}')
for r in rows:
    rec(f'   n = {r["n"]:2d}: g2 = {r["g2"]:>22,}   g2 / 4^n = {r["g2"] / 4**r["n"]:.3e}   log2(g2) - n = {math.log2(r["g2"]) - r["n"]:+.2f}')
rec('   For 2^n independent uniform points on a circle of length 8^n the smallest gap is about 8^n / 4^n = 2^n (log2(g2) - n near 0).')
OUT['A2'] = dict(rows=rows, ghost_unique=okg)
rec('')
rec('A3 REAL-PLACE REPULSION ON THE 2/9 ARC (PROVED). By Build 564\'s pinning, beta (9/8)^t = k_t + delta_t with |delta_t| < 1/9 for every survived')
rec('   step t <= K - 2 (k_t an integer). For two survivors beta, beta\' the difference Delta = beta\' - beta therefore has')
rec('     Delta (9/8)^t = (k\'_t - k_t) + (delta\'_t - delta_t),   so   ||Delta (9/8)^t|| < 2/9   for every t <= K - 2.')
rec('   The difference of two survivors is itself a real orbit confined to an arc of width 4/9 around the integers, step after step. For a')
rec('   random real Delta that costs log2(9/4) = 1.17 bits per step; the 2-adic law A1 costs 3 bits per shared switch. Neither is a lower bound')
rec('   on |Delta| by itself (Delta (9/8)^(K-2) < 2/9 satisfies the arc condition vacuously), which is why the measured gaps below are the data.')
rec('')
rec('A4 DEEP STARTS (actual integers with long free runs), consecutive gaps against 4^K:')
deep = {}; BWX = 159
p561 = os.path.join(ROOT, 'blockjump561', 'raw', 'big69_deep72.json.gz')
if os.path.exists(p561):
    J = json.load(gzip.open(p561, 'rt'))
    for d in J['deep']: deep[int(d['W'])] = max(deep.get(int(d['W']), 0), d['fr'])
for b, f in (('mitm82_570', 'raw/window_fr74.json.gz'), ('mitm84_571', 'raw/window_fr74.json.gz')):
    p = os.path.join(ROOT, b, f)
    if os.path.exists(p):
        J = json.load(gzip.open(p, 'rt')); BWX = max(BWX, J['BW']); rec(f'   loaded {b}/{f}: window W < 2^{J["BW"]}, {len(J["deep"])} starts with free run >= {J["KEEP"]}')
        for d in J['deep']: deep[int(d['W'])] = max(deep.get(int(d['W']), 0), d['fr'])
rec(f'   {len(deep)} distinct deep starts loaded (y = 4W - 5). K = 72, 73 use the 561 window only (W < 2^159); K >= 74 use the largest window loaded, which is exhaustive there')
G = {}
for K in range(72, 90):
    Ws = sorted(W for W, f in deep.items() if f >= K and W < (1 << (159 if K < 74 else BWX)))
    if len(Ws) < 2: break
    gaps = [(Ws[i + 1] - Ws[i], Ws[i], Ws[i + 1]) for i in range(len(Ws) - 1)]; gm = min(gaps)
    word_r = None
    ma, mb = mask_of(gm[1], K - 1), mask_of(gm[2], K - 1)
    if ma is not None and mb is not None: word_r = v2(ma ^ mb)
    G[K] = dict(count=len(Ws), gmin=str(gm[0]), ratio=gm[0] / 4**K, shared=word_r, v2=v2(gm[0]))
    rec(f'   K = {K}: {len(Ws):>9,} starts, min gap {gm[0]:.3e} = 4^K x {gm[0] / 4**K:.3e}; shared prefix r = {word_r}, v_2(gap) = {v2(gm[0])} (= 3r: {v2(gm[0]) == 3*word_r if word_r is not None else None})')
OUT['A4'] = G
json.dump(OUT, open(os.path.join(RAW, 'A.json'), 'w'), indent=1)
open(os.path.join(RAW, 'A.txt'), 'w').write('\n'.join(T_) + '\n')
