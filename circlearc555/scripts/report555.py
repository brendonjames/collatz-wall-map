# Build 555 Part B report: cross-check of the W-chart engine against the archive's records, the K = 73..75 records,
# and the universal free-run ceiling table max_(1 <= y < 8^e) freerun(y).
#   PYTHONDONTWRITEBYTECODE=1 python3 -I -B scripts/report555.py
# Reads raw/cross.jsonl and raw/big67.jsonl (ladder555.py outputs). Writes raw/B.txt, raw/B.json.
import os, json, math, re
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
T_ = []; OUT = {}
def rec(s): T_.append(s); print(s, flush=True)
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
# archive ladder (508, 511, 544)
lad = {}
for fn in ('cubemitm508/raw/P0_ladder_B32.txt', 'cubemitm508/raw/E1_ladder_B32.txt', 'hullseries511/raw/E1_ladder_K61_62.txt'):
    for ln in open(os.path.join(ROOT, fn)):
        mm = re.match(r'K (\d+) m_K (\d+)', ln)
        if mm: lad[int(mm.group(1))] = int(mm.group(2))
for ln in open(os.path.join(ROOT, 'calendarzero544/raw/E2_ladder_fixed.txt')):
    for K, v in json.loads(ln)['ladder'].items(): lad[int(K)] = int(v['m'])
runs = [json.loads(l) for f in ('cross.jsonl', 'big67.jsonl') for l in open(os.path.join(RAW, f))]
mine = {}; win = {}
for r in runs:
    for K, v in r['ladder'].items():
        K = int(K); m = int(v['m'])
        if K in mine: assert mine[K] == m, ('two runs disagree', K)
        mine[K] = m; win[K] = max(win.get(K, 0), r['y_window_log2'])
    rec(f"  run K0 = {r['K']:2d}: window y < 2^{r['y_window_log2']}, corners {r['ncorners']}, wall {r['wall']} s, ladder K = {min(map(int, r['ladder']))}..{max(map(int, r['ladder']))}")
# K = 20 is below the engine's 58-bit bucket key (n = 57); take it from the full cube (2^19 corners)
def cube_min(K):
    M = 8**(K - 1); G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1)]; sums = [0]
    for g in G: sums = sums + [(x + g) % M for x in sums]
    return 4*min(W for W in sums if W >= 2) - 5
mine.setdefault(20, cube_min(20))
both = sorted(K for K in mine if K in lad and 20 <= K <= 72)
dis = [K for K in both if mine[K] != lad[K]]
rec(f'B1 cross-check: the W-chart engine (homogeneous cube mod 8^(K-1), every corner re-run by the branchless step) reproduces the archive\'s exact m_K for K = {both[0]}..{both[-1]} '
    f'({len(both)} values): discrepancies {len(dis)} {dis}')
OUT['cross'] = dict(K=both, discrepancies=dis)
new = sorted(K for K in mine if K > 72)
for K in new:
    m = mine[K]; assert freerun(m) >= K and (m + 5) % 4 == 0
    rec(f'B2 m_{K} = {m}  (2^{math.log2(m):.4f}, free run {freerun(m)}; exact: least y with free run >= {K}, certified by the exhaustive window y < 2^{win[K]})')
big = runs[-1]; topK = max(new) + 1
rec(f'B2 lower bound: no y < 2^{big["y_window_log2"]} free-runs {topK} steps, so m_{topK} > 2^{big["y_window_log2"]}')
OUT['records'] = {K: str(mine[K]) for K in new}; OUT['lower'] = {topK: big['y_window_log2']}
for K in new:
    v = big['ladder'][str(K)]
    rec(f"    K {K}: runners-up below 2^{big['y_window_log2']}: {v['nbelow']} starts; log2 of the first few: {[round(math.log2(int(x)), 3) for x in (v['all_below'] or [v['m'], v['r2']])][:6]}")
# ceiling table: max_(1 <= y < 8^e) freerun(y) = max{K : m_K < 8^e}; certified while 8^e <= 2^window
allm = dict(lad); allm.update(mine)
for K in range(2, 20): allm[K] = cube_min(K)
allm[1] = 3
assert all(K in allm for K in range(1, topK))
rows = []
for e in range(1, 52):
    hi = 8**e
    assert hi <= 2**big['y_window_log2']
    Kmax = max(K for K in allm if allm[K] < hi)
    assert Kmax + 1 in allm or Kmax + 1 == topK
    rows.append((e, Kmax))
rec('B3 universal ceiling max_(1 <= y < 8^e) freerun(y), e = 1..51 (exact; y < 8^51 = 2^153 sits inside the exhaustive window y < 2^154):')
for i in range(0, 51, 10):
    rec('    ' + '  '.join(f'e {e}: {c}' for e, c in rows[i:i + 10]))
OUT['ceiling'] = rows
# R_max for the two new shells
for e in (50, 51):
    lo, hi = 8**(e - 1), 8**e
    Ks = [K for K in allm if lo <= allm[K] < hi]
    Kc = dict(rows)[e]
    rec(f'B4 shell e = {e} ([2^{3*e - 3}, 2^{3*e})): m_{Kc} = 2^{math.log2(allm[Kc]):.2f} lies in it, so R_max({e}) = R_oct({e}) = {Kc - e}: {lo <= allm[Kc] < hi}')
OUT['Rmax_new'] = {e: dict(rows)[e] - e for e in (50, 51)}
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(T_) + '\n'); json.dump(OUT, open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
