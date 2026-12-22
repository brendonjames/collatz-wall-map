# Build 561 Stage B: read the K0 = 69 W-chart join (window W < 2^159, i.e. y < 2^161), re-verify every deep corner four ways
# (y chart, W chart, cube, and the new block chart), cross-check the [0, 2^158) slice bin by bin against Build 560, certify the next
# records, and extend the universal ceiling C(e) and the paid-injection support R_max(e) to e = 53.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B blockjump561/scripts/p561b.py [big69.json | raw/big69_deep72.json.gz]
# Writes raw/B.txt and raw/B.json.
import os, sys, json, math, gzip
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAW, 'big69_deep72.json.gz')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y):
    k = 0
    while y % 4 == 3: y = stepy(y); k += 1
    return k
def wrun(W):
    n = 0
    while W % 8 in (0, 7):
        e = 1 if W % 8 == 7 else 0; W = (9*W + e)//8; n += 1
    return n
def v2(n): return (n & -n).bit_length() - 1
Lam = lambda L: (9**L - 1)//8
def brun(W):
    """Way 4, the block chart: only block-level arithmetic. Inside a block the k-value is multiplied by (9/8)^h in one go (h = floor(v2(k)/3) holds);
    at a switch the next block opens with k' = 9^L u - s Lambda(L) (the reduced block-jump equation, u = (q + s)/8, q = k_last... in block units)."""
    if W % 8 not in (0, 7): return 0
    e = 1 if W % 8 == 7 else 0; k = (W + e)//8; n = 1
    while True:
        if k <= 0: return -1
        h = v2(k)//3; n += h; kl = k * 9**h // 8**h
        if (e == 0 and kl % 8 == 7) or (e == 1 and kl % 8 == 1):
            L = h + 1; q = k // 8**(L - 1); s = 1 if e == 0 else -1; u = (q + s)//8
            k = 9**L * u - s * Lam(L); e = 1 - e; n += 1
        else:
            return n
def corner(mask, K):
    n = 3*(K - 1); M = 1 << n
    return sum((-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1) if mask >> t & 1) % M
d = json.load(gzip.open(src, 'rt') if src.endswith('.gz') else open(src))
K0 = d['K0']; BW = d['BW']; top = 2**(BW + 2)
deep = [dict(W=int(x['W']), y=int(x['y']), mask=int(x['mask'], 16), fr=x['fr']) for x in d['deep']]
kmin = min(x['fr'] for x in deep)
rec(f'B0 input {os.path.basename(src)}: K0 = {K0}, n = {d["n"]} bits, window W < 2^{BW} (y < 2^{BW + 2}), corners returned {d["ncorners"]}, failed driver re-checks {d["bad"]}, '
    f'ghost W = 0 listed {d["ghost_W0_listed"]}, engine wall {d["wall"]} s')
rec(f'   engine line: {d["head"]}')
rec(f'   free-run histogram of every non-ghost corner (each re-checked in big integers by the driver): {d["freerun_hist"]}')
okw = True; offs = set()
for x in deep:
    a = freerun(x['y']); b = wrun(x['W']); c = brun(x['W'])
    okw &= x['y'] == 4*x['W'] - 5 and a == x['fr'] and corner(x['mask'], K0) == x['W'] % (1 << (3*K0 - 3)) and b == c
    offs.add(a - b)
okw &= offs == {1}
rec(f'B1 every corner with free run >= {kmin} ({len(deep)} of them) re-verified four ways in big integers: y chart = recorded free run, cube corner of its mask, W chart, and the block chart')
rec(f'   (reduced block-jump equation, block arithmetic only); y-chart minus W-chart count is always {sorted(offs)} (the free first y step), block chart = W chart on every corner: {okw}')
# ---- slice cross-check with Build 560 (y < 2^158), bin by bin
b560 = json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'B.json')))
h560 = {}
with gzip.open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'big68_deep72.json.gz'), 'rt') as f: g560 = json.load(f)
h560 = {int(k): v for k, v in g560['freerun_hist'].items()}
bins = {f: sum(1 for x in deep if x['y'] < 2**158 and x['fr'] == f) for f in range(max(kmin, 72), 80)}
okx = all(bins[f] == h560.get(f, 0) for f in bins)
rec('B2 slice [0, 2^158), counts with free run exactly f, against Build 560\'s exhaustive window: ' + ', '.join(f'{f}: {bins[f]} ({h560.get(f, 0)})' for f in bins) + f'. Match: {okx}')
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(ROOT, 'diffautomaton560', 'raw', 'records.json'))).items()}
for k, v in b560['new_records'].items():
    if v is not None: recs[int(k)] = int(v)
okm = all(min(x['y'] for x in deep if x['fr'] >= K) == recs[K] for K in range(kmin, 79))
rec(f'   m_{kmin} .. m_78 re-derived from the new window equal the archive records: {okm}')
newrec = {}
for K in range(79, 100):
    c = [x for x in deep if x['fr'] >= K]
    if not c: newrec[K] = None; break
    newrec[K] = min(c, key=lambda x: x['y'])
rec(f'B3 record minimizers beyond m_78 inside the exhaustive window y < 2^{BW + 2}:')
for K, m in newrec.items():
    if m is None: rec(f'   m_{K} > 2^{BW + 2}: no start in the window free-runs {K} steps  [COMPUTER-ASSISTED]'); continue
    y = m['y']
    rec(f'   m_{K} = {y}  (log2 {math.log2(y):.4f}, W = {m["W"]}, free run exactly {m["fr"]}; starts in window with fr >= {K}: {sum(1 for x in deep if x["fr"] >= K)})  [COMPUTER-ASSISTED]')
    recs[K] = y
recs.setdefault(1, 3)
ceil = {e: v for e, v in b560['ceiling']}
def ceil_at(e): return max(K for K, y in recs.items() if y < 8**e)
okc = all(ceil_at(e) == ceil[e] for e in range(1, 53))
ceil[53] = ceil_at(53); direct53 = max(x['fr'] for x in deep if x['y'] < 8**53)
rec(f'B4 universal ceiling C(e) = max_(1 <= y < 8^e) freerun(y): entries e = 1..52 re-derived from the extended ladder: {okc}; new entry C(53) (y < 2^159) = {ceil[53]} '
    f'(window maximum: {direct53})  [COMPUTER-ASSISTED]')
roct = max(K - 53 for K, y in recs.items() if y < 8**53); Kr = 53 + roct
shellmax = max(x['fr'] for x in deep if 8**52 <= x['y'] < 8**53); rmax = shellmax - 53
rec(f'B5 R_oct(53) = max(K - 53 : m_K < 8^53) = {roct} (K = {Kr}, m_K at 2^{math.log2(recs[Kr]):.2f}, inside the shell [8^52, 8^53): {recs[Kr] >= 8**52}); '
    f'direct shell search on [2^156, 2^159) (exhaustive for free run >= {K0}): max free run {shellmax}, so R_max(53) = {rmax}, slack {roct - rmax}  [COMPUTER-ASSISTED]')
sh = {}
for x in deep:
    if 8**52 <= x['y'] < 8**53: sh[x['fr']] = sh.get(x['fr'], 0) + 1
rec(f'   free-run histogram (>= {kmin}) inside the e = 53 shell: {dict(sorted(sh.items()))}')
rec(f'   R_max tail: 50 -> 24, 51 -> 24, 52 -> {b560["Rmax52"]}, 53 -> {rmax}')
sl = [(K, math.log2(recs[K])) for K in sorted(recs) if K >= 70]
rec('B6 ladder tail log2 m_K: ' + ', '.join(f'{K}: {v:.2f}' for K, v in sl) + f'; log2 m_K / K at the top = {sl[-1][1] / sl[-1][0]:.3f}')
OUT = dict(K0=K0, BW=BW, ncorners=d['ncorners'], bad=d['bad'], ndeep=len(deep), ways_ok=okw, slice=bins, slice_ok=okx, archive_records_ok=okm,
           new_records={str(K): (None if m is None else str(m['y'])) for K, m in newrec.items()},
           ceiling=[[e, ceil[e]] for e in sorted(ceil)], ceiling_ok=okc, Roct53=roct, Rmax53=rmax, shell53_hist={str(k): v for k, v in sorted(sh.items())})
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
