# Build 560 Stage B: read the K0 = 68 W-chart join (window W < 2^156, i.e. y < 2^158), cross-check its [0, 2^154) slice against
# Build 555, certify the new records m_76 / m_77, and extend the universal ceiling table and the paid-injection support R_max to e = 52.
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B diffautomaton560/scripts/p560b.py [big68.json]
# Input: the full ladder560.py output (/tmp, 46 MB), or by default the stored trim raw/big68_deep72.json.gz (same header, corners with free run >= 72). Writes raw/B.txt and raw/B.json.
import os, sys, json, math, gzip
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(RAW, 'big68_deep72.json.gz')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
def wrun(W):
    """Way 2: the W-chart. Count survived W-tests (W mod 8 in {0, 7}), stepping 8W' = 9W + eps."""
    n = 0
    while W % 8 in (0, 7):
        e = 1 if W % 8 == 7 else 0; W = (9*W + e)//8; n += 1
    return n
def trans(k, e):
    r = k % 8
    if e == 0:
        if r == 0: return 9*k//8, 0
        if r == 7: return (9*k + 1)//8, 1
        return None
    if r == 0: return 9*k//8, 1
    if r == 1: return (9*k - 1)//8, 0
    return None
def trun(W):
    """Way 4: the (k, eps) transducer only. W_0 passes its test iff W_0 = 0 or 7 mod 8; afterwards only the transducer is consulted."""
    if W % 8 not in (0, 7): return 0
    e = 1 if W % 8 == 7 else 0; k = (W + e)//8; n = 1
    while True:
        nx = trans(k, e)
        if nx is None: return n
        k, e = nx; n += 1
def corner(mask, K):
    """Way 3: the cube corner sum_t eps_t g_t mod 8^(K-1), g_t = -8^t 9^-(t+1)."""
    n = 3*(K - 1); M = 1 << n
    return sum((-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1) if mask >> t & 1) % M
d = json.load(gzip.open(src, 'rt') if src.endswith('.gz') else open(src))
K0 = d['K0']; BW = d['BW']; deep = [dict(x, W=int(x['W']), y=int(x['y']), mask=int(x['mask'], 16)) for x in d['deep']]
rec(f'B0 input {os.path.basename(src)}: K0 = {K0}, n = {d["n"]} bits, window W < 2^{BW} (y < 2^{BW + 2}), corners returned {d["ncorners"]}, '
    f'failed re-checks {d["bad"]}, ghost W = 0 listed {d["ghost_W0_listed"]}, engine wall {d["wall"]} s')
rec(f'   free-run histogram of every non-ghost corner (each one re-checked in big integers by the driver): {d["freerun_hist"]}')
kmin = min(x['fr'] for x in deep)
# ---- every deep start, re-verified independently here
ok3 = True
for x in deep:
    W, y, fr = x['W'], x['y'], x['fr']
    a = freerun(y); b = wrun(W); c = trun(W)
    # the W-chart counts the surviving tests; the y chart counts y = 3 mod 4 steps. Record both, they must agree with the driver.
    x['ways'] = (a, b, c)
    if not (y == 4*W - 5 and a == fr and corner(x['mask'], K0) == W % (1 << (3*K0 - 3))): ok3 = False
offs = sorted({x['ways'][1] - x['ways'][0] for x in deep}); offt = sorted({x['ways'][2] - x['ways'][1] for x in deep})
rec(f'B1 every corner with free run >= {kmin} ({len(deep)} of them) re-verified three ways plus the transducer, in big integers:')
rec(f'   (y chart) y = 4W - 5 and y = 3 mod 4 steps of (9y+5)/8, (9y+9)/8 give exactly the recorded free run; (cube) the mask is the corner '
    f'sum eps_t g_t mod 8^(K0-1) = W; all: {ok3}')
rec(f'   (W chart) surviving W-tests minus y-chart free run takes the values {offs} (expected [-1]: y = 4W - 5 is 3 mod 4 for every W, so the first y step is free and the W-tests count the rest); (transducer) transducer count minus W-chart count takes {offt} (expected [0])')
okways = ok3 and offs == [-1] and offt == [0]
rec(f'   all four ways agree on every deep corner: {okways}')
# ---- slice cross-check with Build 555 (y < 2^154)
def cnt(lo, hi, f): return sum(1 for x in deep if x['fr'] >= f and lo <= x['y'] < hi)
c73, c74, c75 = cnt(0, 2**154, 73), cnt(0, 2**154, 74), cnt(0, 2**154, 75)
okx = (c73, c74, c75) == (243, 59, 4)
rec(f'B2 slice [0, 2^154): free run >= 73: {c73} (555: 243), >= 74: {c74} (555: 59), >= 75: {c75} (555: 4). Match: {okx}')
s75 = sorted((x['y'], x['fr']) for x in deep if x['fr'] >= 75 and x['y'] < 2**154)
rec('   the four >= 75 starts below 2^154 at log2 y = ' + ', '.join(f'{math.log2(y):.2f} (fr {f})' for y, f in s75))
b555 = json.load(open(os.path.join(ROOT, 'circlearc555', 'raw', 'B.json')))
recs = {int(k): int(v) for k, v in json.load(open(os.path.join(HERE, '..', 'raw', 'records.json'))).items()}
okm = all(min(x['y'] for x in deep if x['fr'] >= K) == recs[K] for K in range(kmin, 76))
rec(f'   the window also re-derives m_{kmin} .. m_75 exactly as in the archive: {okm}')
# ---- new records
top = 2**(BW + 2)
newrec = {}
for K in range(76, 90):
    c = [x for x in deep if x['fr'] >= K]
    if not c: newrec[K] = None; break
    m = min(c, key=lambda x: x['y']); newrec[K] = m
rec(f'B3 new record minimizers inside the exhaustive window y < 2^{BW + 2}:')
for K, m in newrec.items():
    if m is None: rec(f'   m_{K} > 2^{BW + 2} (no start in the window free-runs {K} steps)  [COMPUTER-ASSISTED]'); continue
    y = m['y']; a, b, c = m['ways']
    rec(f'   m_{K} = {y}  (log2 {math.log2(y):.4f}, W = {m["W"]}, free run exactly {m["fr"]}; y chart {a}, W chart {b}, transducer {c}; '
        f'starts in window with fr >= {K}: {sum(1 for x in deep if x["fr"] >= K)})  [COMPUTER-ASSISTED]')
    recs[K] = y
# extend records with every K up to the top free run seen
# ---- ceiling table through e = 52
ceil = {e: v for e, v in b555['ceiling']}
recs.setdefault(1, 3)   # m_1 = 3: every y = 3 mod 4 free-runs at least one step
def ceil_at(e):
    lim = 8**e; return max(K for K, y in recs.items() if y < lim)
# for e <= 52 the window (2^158 > 8^52 = 2^156) is exhaustive for every K >= 68, and K < 68 is covered by the archive ladder
okc = all(ceil_at(e) == ceil[e] for e in range(1, 52))
ceil[52] = ceil_at(52)
direct52 = max(x['fr'] for x in deep if x['y'] < 8**52)
rec(f'B4 universal ceiling max_(1 <= y < 8^e) freerun(y): the record ladder re-derives every archived entry e = 1..51: {okc}; '
    f'new entry e = 52 (y < 2^156): {ceil[52]} (read straight off the window: {direct52})  [COMPUTER-ASSISTED]')
# ---- R_max(52)
roct = max(K - 52 for K, y in recs.items() if y < 8**52)
Kr = 52 + roct
inshell = recs[Kr] >= 8**51
shellmax = max(x['fr'] for x in deep if 8**51 <= x['y'] < 8**52)
rmax52 = shellmax - 52
rec(f'B5 paid-injection support: R_oct(52) = max(K - 52 : m_K < 8^52) = {roct} (K = {Kr}, m_K at 2^{math.log2(recs[Kr]):.2f}); '
    f'record inside the shell [8^51, 8^52): {inshell}')
rec(f'   direct shell search on [2^153, 2^156) from the window (exhaustive for free run >= 68): max free run {shellmax}, so R_max(52) = {rmax52}, slack R_oct - R_max = {roct - rmax52}  [COMPUTER-ASSISTED]')
rec(f'   R_max table tail: 50 -> {b555["Rmax_new"]["50"]}, 51 -> {b555["Rmax_new"]["51"]}, 52 -> {rmax52}')
shell_hist = {}
for x in deep:
    if 8**51 <= x['y'] < 8**52: shell_hist[x['fr']] = shell_hist.get(x['fr'], 0) + 1
rec(f'   free-run histogram (>= {kmin}) inside the e = 52 shell: {dict(sorted(shell_hist.items()))}')
# ---- ladder slope
sl = [(K, math.log2(recs[K])) for K in sorted(recs) if K >= 60]
rec('B6 ladder tail log2 m_K: ' + ', '.join(f'{K}: {v:.2f}' for K, v in sl) + f'; log2 m_K / K at the top = {sl[-1][1] / sl[-1][0]:.3f}')
OUT = dict(K0=K0, BW=BW, ncorners=d['ncorners'], bad=d['bad'], ndeep=len(deep), ways_ok=okways, slice=[c73, c74, c75], slice_ok=okx, archive_records_ok=okm,
           new_records={str(K): (None if m is None else str(m['y'])) for K, m in newrec.items()},
           ceiling=[[e, ceil[e]] for e in sorted(ceil)], ceiling_ok=okc, Roct52=roct, Rmax52=rmax52, shell52_hist={str(k): v for k, v in sorted(shell_hist.items())})
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n')
json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
