# Build 511 E1: word statistics of the record minimizers m_K (K = 20..60, plus K = 61/62 if the join push wrote them):
# subword complexity p(L) for L = 1..8 against fair-coin words of the same length, longest periodic shadow (l - p)/K,
# letter balance and run-length law. usage: python3 -I -B scripts/e1_511.py  -> raw/E1.txt, raw/E1.json
import os, json, random, math
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
OUT = []; J = {}
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
def step(y): return (9*y + 5)//8 if y % 8 == 3 else (9*y + 9)//8
def word(y, cap):
    w = []
    while len(w) < cap and y % 4 == 3: w.append(1 if y % 8 == 7 else 0); y = step(y)
    return w
LAD = {}
for fn in (os.path.join(ROOT, 'cubemitm508', 'raw', 'P0_ladder_B32.txt'), os.path.join(ROOT, 'cubemitm508', 'raw', 'E1_ladder_B32.txt'),
           os.path.join(RAW, 'E1_ladder_K61_62.txt')):
    if os.path.exists(fn):
        for ln in open(fn):
            t = ln.split()
            if ln.startswith('K ') and t[2] == 'm_K': LAD[int(t[1])] = int(t[3])
Ks = sorted(k for k in LAD if k >= 20)
def cx(w, L): return len({tuple(w[i:i + L]) for i in range(len(w) - L + 1)})
random.seed(511)
P('=== subword complexity p(L) of the K-letter free word of m_K, vs the mean over 400 fair-coin words of the same length')
P('  K    p(1..8) record                        p(1..8) fair-coin mean                        ones   longest-run  periodic (l-p)/K')
rows = []; zs = []
for K in Ks:
    w = word(LAD[K], K); assert len(w) == K
    pc = [cx(w, L) for L in range(1, 9)]
    sims = [[cx([random.getrandbits(1) for _ in range(K)], L) for L in range(1, 9)] for _ in range(400)]
    mu = [sum(s[i] for s in sims)/len(sims) for i in range(8)]
    sd = [math.sqrt(sum((s[i] - mu[i])**2 for s in sims)/len(sims)) for i in range(8)]
    z = [(pc[i] - mu[i])/sd[i] if sd[i] > 0 else 0 for i in range(8)]; zs.append(z)
    best = 0; arg = None
    for K0 in range(K):
        for p in range(1, (K - K0)//2 + 1):
            l = p
            while K0 + l < K and w[K0 + l] == w[K0 + (l % p)]: l += 1
            l = (l // p) * p
            if l >= 2*p and (l - p)/K > best: best = (l - p)/K; arg = (K0, p, l)
    runs = []; c = 1
    for i in range(1, K):
        if w[i] == w[i-1]: c += 1
        else: runs.append(c); c = 1
    runs.append(c)
    rows.append(dict(K=K, pc=pc, mu=mu, z=z, ones=sum(w)/K, maxrun=max(runs), shadow=best, shadow_at=arg, runs=runs))
    P(f'{K:3d}  {" ".join(f"{x:3d}" for x in pc)}    {" ".join(f"{x:5.1f}" for x in mu)}   {sum(w)/K:.3f}   {max(runs):3d}   {best:.3f} {arg}')
zbar = [sum(z[i] for z in zs)/len(zs) for i in range(8)]
P('mean z-score of the record complexity vs fair-coin words, L = 1..8: ' + ' '.join(f'{x:+.2f}' for x in zbar))
allr = [r for row in rows for r in row['runs']]
hist = [sum(1 for r in allr if r == k) for k in range(1, 9)]
P(f'run-length law over all records: counts for lengths 1..8 = {hist};  ratios n(k+1)/n(k) = ' + ' '.join(f'{hist[i+1]/hist[i]:.2f}' for i in range(5)) + '  (fair coin: 0.50)')
P(f'letter balance: mean share of L\' = {sum(r["ones"] for r in rows)/len(rows):.3f};  max periodic-shadow ratio (l - p)/K over K >= 20: {max(r["shadow"] for r in rows):.3f}')
# a word with linear complexity (a low-complexity / automatic-type word) of length K has p(L) <= c L; the records saturate:
sat = sum(1 for row in rows if row['pc'][7] >= 0.9*min(2**8, row['K'] - 7))
P(f'records whose p(8) is >= 90% of the maximum possible min(256, K - 7): {sat}/{len(rows)}  (a low-complexity word would sit at O(L))')
J['rows'] = rows; J['zbar'] = zbar; J['runhist'] = hist; J['sat'] = [sat, len(rows)]
open(os.path.join(RAW, 'E1.txt'), 'w').write('\n'.join(OUT) + '\n'); json.dump(J, open(os.path.join(RAW, 'E1.json'), 'w'), indent=1)
