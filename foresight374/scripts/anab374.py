"""anab374.py: analysis of beam outputs. Slopes (fit L = s K + c for K >= 50), best floors per K across runs, and the
cone-wall slack of every champion at its death time: slack = U_L log2 3 - L (bits), and its fractional part {U_L log2 3}."""
import sys, glob, ast, math, numpy as np
RAW = '/mnt/project-files/foresight374/raw/'
LOG3 = math.log2(3)
def load(fn):
    d = {}
    for l in open(fn):
        if not l.startswith('K '): continue
        p = l.split(); K = int(p[1]); L = int(p[3]); bits = ast.literal_eval(l[l.index('bits') + 5:].strip()); d[K] = (L, bits)
    return d
def slack(bits):
    x = sum(1 << b for b in bits); t = U = 0; y = x
    FL = lambda u: (3 ** u).bit_length() - 1
    while True:
        o = y & 1
        if t + 1 > FL(U + o): return t, U, U * LOG3 - t
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U += o
out = []
def pr(s): print(s); out.append(s)
runs = {}
for fn in sorted(glob.glob(RAW + 'beam_*.txt')):
    tag = fn.split('beam_')[1][:-4]
    if tag.startswith('burst'): continue
    runs[tag] = load(fn)
SRC345 = glob.glob('/mnt/project-files/*jump345')[0]   # Build 345's folder
ref345 = {t: load(f'{SRC345}/raw/beam_{t}.txt') for t in ('far64', 'far256')}
allr = dict(runs); allr.update({'345_' + k: v for k, v in ref345.items()})
pr('slopes (least squares L = s K + c over K >= 50) and selected floors')
for tag, d in allr.items():
    Ks = np.array(sorted(k for k in d if k >= 50)); 
    if len(Ks) < 5: pr(f'  {tag}: K <= {max(d)} only'); continue
    Ls = np.array([d[k][0] for k in Ks]); s, c = np.polyfit(Ks, Ls, 1)
    pr(f'  {tag:12s}: s = {s:7.2f} steps/bit (1/s = {1 / s:.6f}); L(13,14,15) = {[d.get(k, (None,))[0] for k in (13, 14, 15)]}; L(50) = {d.get(50, (None,))[0]}, L(100) = {d.get(100, (None,))[0]}, L(150) = {d.get(150, (None,))[0]}')
best = {}
for tag, d in allr.items():
    for k, (L, b) in d.items():
        if k not in best or L > best[k][0]: best[k] = (L, b, tag)
with open(RAW + 'BEST_floors.txt', 'w') as f:
    for k in sorted(best): f.write(f'K {k} L {best[k][0]} run {best[k][2]} bits {best[k][1]}\n')
pr('best certified-candidate floor per K (all runs): ' + ', '.join(f'{k}:{best[k][0]}' for k in sorted(best) if k <= 20 or k % 10 == 0))
pr('cone-wall slack at death (U_L log2 3 - L, bits) of the best champion per K:')
sl = []
for k in sorted(best):
    if k < 5: continue
    t, U, s = slack(best[k][1]); assert t == best[k][0]; sl.append((k, s, U))
arr = np.array([s for _, s, _ in sl])
pr('  K = 5..20: ' + ', '.join(f'{k}:{s:.3f}' for k, s, _ in sl if k <= 20))
pr(f'  all K: n = {len(arr)}, mean {arr.mean():.3f}, median {np.median(arr):.3f}, fraction < 0.05: {(arr < 0.05).mean():.3f}, < 0.25: {(arr < 0.25).mean():.3f}, < 0.585: {(arr < LOG3 - 1).mean():.3f}')
# a uniform reference: the slack at death lies in [0, log2 3 - 1) when the last step was even and fails; distribution of {U log2 3} for random U
pr('  (the failing step is always even: an odd step adds 1.585 bits of floor against 1 of time, so it can never cross the wall; hence the slack at death lies in [0, 1))')
open(RAW + 'ANA374.txt', 'w').write('\n'.join(out) + '\n')
