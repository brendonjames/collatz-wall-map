# Build 555 driver: the homogeneous W-chart cube fed to Build 544's join (scripts/mitm555.c -> /tmp/s555/mitm555, chart flag W).
# Cube: W0 survives K-1 W-steps  <=>  W0 = sum eps_t g_t mod 8^(K-1),  g_t = -8^t 9^-(t+1)  (r0 = 0: no -5 offset).
# Every returned corner is re-checked in Python big integers three ways: it is the cube corner of its switch mask; the branchless
# W-step (survive iff ((W+1) & 7) <= 1, W' = W + ((W+1) >> 3)) runs K-1 steps reading exactly that mask; and y = 4W - 5 free-runs
# >= K steps on B32 in the y chart.  Corners W < 2^BW are exactly the W >= 0 below 2^BW that survive, so for every K' >= K:
#     m_K' = 4 * (least corner W >= 2 whose y free-runs >= K') - 5, certified when it exists (then m_K' < 2^(BW+2)).
# usage: python3 -I -B ladder555.py ENGINE Hh BW out.jsonl K1 [K2 ...]
import sys, subprocess, time, math, json
eng = sys.argv[1]; Hh = int(sys.argv[2]); BWarg = int(sys.argv[3]); out = sys.argv[4]; Ks = [int(a) for a in sys.argv[5:]]
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
def gens(K):
    n = 3*K - 3; M = 1 << n
    return n, M, [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(4))
f = open(out, 'a')
for K in Ks:
    n, M, G = gens(K)
    H = min(Hh, (K - 1)//2); L = K - 1 - H; BB = min(28, H - 2)
    BW = min(BWarg, n)
    inp = f'{K} {H} {BW}\n{limbs(0)}\n' + '\n'.join(limbs(g) for g in G) + '\n'
    t = time.time(); res = subprocess.run([eng, '58', str(BB), 'W'], input=inp, capture_output=True, text=True, check=True); dt = time.time() - t
    if 'HIT BUFFER FULL' in res.stderr: raise SystemExit('hit buffer full: lower BW')
    lines = res.stdout.split('\n'); head = lines[0]; hits = []
    for ln in lines[1:]:
        if not ln.startswith('H '): continue
        _, rh, lm, hm = ln.split(); W = int(rh, 16); mask = int(lm, 16) | (int(hm, 16) << L)
        assert W < (1 << BW)
        assert sum(G[t] for t in range(K - 1) if mask >> t & 1) % M == W, 'not a cube corner of its mask'
        w = W; word = 0
        for t in range(K - 1):
            assert ((w + 1) & 7) <= 1, 'branchless W-step: dies'
            if w & 1: word |= 1 << t
            w = w + ((w + 1) >> 3)
        assert word == mask, 'W-chart letters != mask'
        hits.append((W, mask))
    hits.sort()
    pos = [(W, m) for W, m in hits if W >= 2]
    fr = [freerun(4*W - 5) for W, _ in pos]
    assert all(x >= K for x in fr), 'y = 4W - 5 does not free-run K steps'
    rec = {'K': K, 'n': n, 'BW': BW, 'ncorners': len(hits), 'ghost_W0_listed': any(W == 0 for W, _ in hits), 'head': head, 'wall': round(dt, 1), 'ladder': {}}
    Kp = K
    while True:
        idx = [i for i in range(len(pos)) if fr[i] >= Kp]
        if not idx: break
        i0 = idx[0]; W, mask = pos[i0]; m = 4*W - 5
        later = [4*pos[i][0] - 5 for i in idx[1:3]]
        rec['ladder'][Kp] = {'m': str(m), 'log2m': round(math.log2(m), 4), 'freerun': fr[i0], 'rank': i0 + 1,
                             'r2': str(later[0]) if later else None, 'nbelow': len(idx),
                             'all_below': [str(4*pos[i][0] - 5) for i in idx] if len(idx) <= 64 else None}
        Kp += 1
    rec['y_window_log2'] = BW + 2
    line = json.dumps(rec)
    print(line[:300], flush=True); f.write(line + '\n'); f.flush()
