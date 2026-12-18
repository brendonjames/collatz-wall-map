# Build 520 E2: over-delivery structure of the exact B32 free-run ladder, K = 1..64.
# Merges the archived ladders (hypercarry510 K = 2..29, cubemitm508 K = 20..60, hullseries511 K = 61, 62) with this build's
# K = 56..64, recomputes K = 1..22 from scratch by listing every cube corner, and for every over-delivering rung
# (m_K free-runs more than K steps, so m_K = m_{K+1}) tests r_(2)(K) = step(m_K).
# usage: python3 -I -B e2_520.py out.txt out.json
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
def A(*a): return os.path.join(ROOT, *a)
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
T = {}; src = {}
def load(fn, tag):
    for ln in open(fn):
        p = ln.split()
        if ln.startswith('K ') and len(p) > 8 and p[2] == 'm_K':
            K = int(p[1]); row = (int(p[3]), int(p[9]), int(p[11]))
            if K in T and T[K][0] != row[0]: raise SystemExit(f'conflict at K {K}: {T[K]} vs {row} ({tag})')
            if K in T and T[K][1] != row[1] and row[1] != -1 and T[K][1] != -1: raise SystemExit(f'r2 conflict at K {K}')
            T[K] = row; src.setdefault(K, []).append(tag)
load(A('hypercarry510', 'raw', 'E1_small_ladder.txt'), '510')
load(A('cubemitm508', 'raw', 'P0_ladder_B32.txt'), '508P0')
load(A('cubemitm508', 'raw', 'E1_ladder_B32.txt'), '508E1')
load(A('hullseries511', 'raw', 'E1_ladder_K61_62.txt'), '511')
for fn in ('E1_regression.txt', 'E1_push.txt'):
    p = os.path.join(HERE, '..', 'raw', fn)
    if os.path.exists(p): load(p, '520')
# K = 1..22 from scratch: every corner of F_K (2^(K-1) of them), sorted
def corners(K):
    n = 3*K - 1; M = 1 << n
    D = [(-4 * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
    S = [(-5) % M]
    for d in D: S = S + [(x + d) % M for x in S]
    return sorted(S)
scratch = {}
for K in range(1, 23):
    c = corners(K); scratch[K] = c[:3] + [None] * (3 - len(c[:3]))
    assert all(freerun(x) >= K for x in c[:50])
T[1] = (scratch[1][0], scratch[1][1] if scratch[1][1] is not None else -1, -1); src.setdefault(1, []).append('scratch')
agree = all(T[K][0] == scratch[K][0] and (T[K][1] == -1 or scratch[K][1] is None or T[K][1] == scratch[K][1]) for K in range(2, 23))
Ks = sorted(T); top = max(Ks)
lines = [f'# ladder rows K = {Ks[0]}..{top} ({len(Ks)} rows); scratch recomputation of K = 1..22 agrees with the archive: {agree}']
over = []
for K in Ks:
    m, r2, r3 = T[K]; fr = freerun(m); od = fr > K
    if od:
        s = step(m); hit = (s == r2)
        between = None
        if not hit and r2 != -1:
            between = 'r3' if s == r3 else ('above r3' if r3 != -1 and s > r3 else 'unlisted')
        over.append(dict(K=K, m=m, freerun=fr, step=s, r2=r2, r3=r3, r2_is_step=hit, where=between, next_equal=(T.get(K + 1, (None,))[0] == m)))
        lines.append(f'K {K:2d} over-delivers: freerun(m_K) = {fr} > K; step(m_K) = {s}; r2 = {r2}; r2 == step(m_K): {hit}' + (f'  (step(m_K) is {between})' if not hit else ''))
n_od = len(over); n_hit = sum(o['r2_is_step'] for o in over)
lines.append(f'# over-delivering rungs: {n_od}; r2 = step(m_K) on {n_hit}; exceptions at K = {[o["K"] for o in over if not o["r2_is_step"]]}')
# rank of the next rung inside the previous cube: free-runners of K + 1 are free-runners of K, so m_(K+1) is a corner of F_K
rank = {}
for K in Ks:
    if K + 1 in T:
        m, r2, r3 = T[K]; nx = T[K + 1][0]
        rank[K] = 1 if nx == m else 2 if nx == r2 else 3 if nx == r3 else 4
from collections import Counter
rc = Counter(rank.values())
lines.append(f'# next-rung rank in the previous cube (1 = same record, 2 = r2, 3 = r3, 4 = deeper), K = 1..{top - 1}: ' + ', '.join(f'{k}: {rc[k]}' for k in sorted(rc)))
lines.append('#   rank >= 4 at K = ' + str([K for K in rank if rank[K] == 4]))
# the mechanism: step(m_K) always free-runs >= K when m_K free-runs >= K + 1, and step(m)/m in (9/8, 9/8 + 9/(8m)]
lines.append('# mechanism check: for every over-delivering rung, step(m_K) free-runs >= K and step(m_K)/m_K - 9/8 <= 9/(8 m_K): ' +
             str(all(freerun(o['step']) >= o['K'] and 0 < 8*o['step'] - 9*o['m'] <= 9 for o in over)))
# ladder fit
xs = [K for K in Ks if K >= 20]; ys = [math.log2(T[K][0]) for K in xs]; xb = sum(xs)/len(xs); yb = sum(ys)/len(ys)
sl = sum((x - xb)*(y - yb) for x, y in zip(xs, ys)) / sum((x - xb)**2 for x in xs)
lines.append(f'# fit log2 m_K over K = 20..{top}: slope {sl:.4f}, intercept {yb - sl*xb:.3f}')
open(sys.argv[1], 'w').write('\n'.join(lines) + '\n'); print('\n'.join(lines))
json.dump(dict(rows={K: [str(v) for v in T[K]] for K in Ks}, over=[{k: (str(v) if isinstance(v, int) and not isinstance(v, bool) and v > 2**53 else v) for k, v in o.items()} for o in over],
               agree=agree, slope=sl, rank=rank, n_over=n_od, n_hit=n_hit, top=top), open(sys.argv[2], 'w'), indent=1)
