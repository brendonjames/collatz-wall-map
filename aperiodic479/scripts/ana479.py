# Build 479 analysis of raw/fk_*.txt: lower tail, gaps, counts below 2^(2K+c), against the cube-law counting predictions.
import os, math, json, re
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
out = {}; L = []
def p(s): L.append(s); print(s)
def fit(xs, ys):
    n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
    s = sum((x-mx)*(y-my) for x, y in zip(xs, ys)) / sum((x-mx)**2 for x in xs); return s, my - s*mx
for name in ('B32', 'p5p1', 'gap12', 'B32P'):
    rows = {}
    for l in open(os.path.join(RAW, f'fk_{name}.txt')):
        t = l.split(); K = int(t[1])
        i = t.index('tail'); tail = [int(x) for x in t[i+1:t.index('mingap')]]
        g8 = t[t.index('gaps8')+1:t.index('bulkgap')]
        bg, bl = t[t.index('bulkgap')+1].split('@')
        below = [int(x) for x in t[t.index('below')+1:t.index('below')+8]]
        rows[K] = dict(tail=tail, mingap=int(t[t.index('mingap')+1]), gaps8=[(int(x.split('@')[0]), int(x.split('@')[1])) for x in g8],
                       bulkgap=int(bg), bulklevel=int(bl), below=below, initok=int(t[t.index('initrun_ok')+1]))
    out[name] = rows
    ks = [K for K in rows if K >= 8]
    s1, c1 = fit(ks, [math.log2(rows[K]['tail'][0]) for K in ks]); s2, c2 = fit(ks, [math.log2(rows[K]['bulkgap']) for K in ks])
    # lower tail spacing: r_(i) / (i 2^(2K))   (uniform prediction: r_(i) ~ i 2^(2K) since density 2^(K-1)/2^(3K-1))
    sp = [sum(rows[K]['tail'][i] / ((i+1) * 4**K) for K in range(16, 24)) / 8 for i in range(16)]
    belowtot = [sum(rows[K]['below'][c] for K in range(12, 24)) / 12 for c in range(7)]
    p(f'{name}: min element slope log2 r_(1) ~ {s1:.3f} K {c1:+.2f};  bulk min gap slope log2 ~ {s2:.3f} K {c2:+.2f} (cube prediction log2(8/3) = {math.log2(8/3):.3f})')
    p(f'   min gap overall: ' + ' '.join(f'{K}:{rows[K]["mingap"]}' for K in (8, 12, 16, 20, 23)) + '  (the pair of integer-ghost shadows M-|e|)')
    p(f'   mean r_(i)/(i 4^K), K = 16..23, i = 1..16: ' + ' '.join(f'{x:.2f}' for x in sp))
    p(f'   mean count below 2^(2K+c), c = -2..4, K = 12..23: ' + ' '.join(f'{x:.2f}' for x in belowtot) + '   (uniform: 0.25 0.5 1 2 4 8 16)')
    p(f'   smallest bulk gaps repeat (K = 23): ' + ' '.join(f'{g}@{b}' for g, b in rows[23]['gaps8']))
    out[name + '_fit'] = dict(minslope=s1, gapslope=s2, spacing=sp, below=belowtot)
json.dump(out, open(os.path.join(RAW, 'ana.json'), 'w')); open(os.path.join(RAW, 'E1.txt'), 'w').write('\n'.join(L) + '\n')
