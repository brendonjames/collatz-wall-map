# Build 561 driver (copy of diffautomaton560/scripts/ladder560.py; only the deep threshold changed from 70 to DEEP, argv 6): one K0 pass of the 555 W-chart join (circlearc555/scripts/mitm555.c compiled in /tmp, chart flag W), window W < 2^BW.
# Every returned corner is re-checked in Python big integers: (1) it is the cube corner of its mask, (2) the branchless W-step runs
# K0 - 1 steps reading exactly that mask, (3) y = 4W - 5 free-runs >= K0 steps in the y chart. Corners with free run >= 70 are written
# out in full (W, y, mask, free run) so the record ladder and the slice cross-checks can be re-derived from the file alone.
# usage: python3 -I -B ladder561.py ENGINE Hh BW K0 out.json DEEP
import sys, subprocess, time, math, json
eng = sys.argv[1]; Hh = int(sys.argv[2]); BW = int(sys.argv[3]); K = int(sys.argv[4]); out = sys.argv[5]; DEEP = int(sys.argv[6])
def stepy(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = stepy(y); k += 1
    return k
n = 3*K - 3; M = 1 << n; G = [(-(8**t) * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(4))
H = min(Hh, (K - 1)//2); L = K - 1 - H; BB = min(28, H - 2)
inp = f'{K} {H} {BW}\n{limbs(0)}\n' + '\n'.join(limbs(g) for g in G) + '\n'
t = time.time(); res = subprocess.run([eng, '58', str(BB), 'W'], input=inp, capture_output=True, text=True, check=True); dt = time.time() - t
print('engine done', round(dt, 1), res.stderr[-400:], flush=True)
if 'HIT BUFFER FULL' in res.stderr: raise SystemExit('hit buffer full')
lines = res.stdout.split('\n'); head = lines[0]; hits = []
for ln in lines[1:]:
    if not ln.startswith('H '): continue
    _, rh, lm, hm = ln.split(); hits.append((int(rh, 16), int(lm, 16) | (int(hm, 16) << L)))
hits.sort()
bad = 0; deep = []; nfr = {}
for W, mask in hits:
    if W >= (1 << BW): bad += 1; continue
    if sum(G[i] for i in range(K - 1) if mask >> i & 1) % M != W: bad += 1; continue
    w = W; word = 0; ok = True
    for i in range(K - 1):
        if ((w + 1) & 7) > 1: ok = False; break
        if w & 1: word |= 1 << i
        w = w + ((w + 1) >> 3)
    if not ok or word != mask: bad += 1; continue
    if W < 2: continue
    f = freerun(4*W - 5)
    if f < K: bad += 1; continue
    nfr[f] = nfr.get(f, 0) + 1
    if f >= DEEP: deep.append(dict(W=str(W), y=str(4*W - 5), mask=hex(mask), fr=f, log2y=round(math.log2(4*W - 5), 4)))
rec = dict(K0=K, n=n, BW=BW, y_window_log2=BW + 2, ncorners=len(hits), ghost_W0_listed=any(W == 0 for W, _ in hits), bad=bad, head=head,
           wall=round(dt, 1), freerun_hist={str(k): v for k, v in sorted(nfr.items())}, deep=deep)
json.dump(rec, open(out, 'w'))
print(json.dumps({k: v for k, v in rec.items() if k != 'deep'}), len(deep), flush=True)
