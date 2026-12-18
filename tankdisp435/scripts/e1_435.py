"""E1 for tankdisp435: 2-adic kick memory.  Kick sequences k_t (393's exact definition, lib393 imported read-only) along
xi*** (B32, 23,318 certified kicks) and the pooled fresh B5 phantoms (393's 60 survivor orbits, same seeds and cells).
Measures Corr(1[k_t = 0], 1[k_(t+s) = 0]) for s = 1..60 with its null band, and zero-run tails against (1/4)^r and (1/2)^r.
Saves the kick sequences to raw/E1_kicks_*.txt.  usage: e1_435.py"""
import sys, random, math
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/nineadic393/scripts')
from fractions import Fraction as F
from lib393 import SYSD, Tube, exact_orbit, kicks, defects_f
R = '/mnt/project-files/tankdisp435/raw/'
out = []
def w(s=''): print(s, flush=True); out.append(s)
s3 = open('/mnt/project-files/windowtube330/raw/E1_xi3_digits.txt').read().split('\n')[1].strip()[:1200]
ip, fp = s3.split('.'); ns, ss, fr = exact_orbit('B32', int(ip + fp), 10 ** len(fp), 10 ** 6, err=F(1, 10 ** len(fp)))
zp, k3 = kicks('B32', ns, ss); D3 = defects_f('B32', ss, fr, 200)
open(R + 'E1_kicks_xi3.txt', 'w').write(' '.join(map(str, k3)) + '\n' + ' '.join(f'{d:.6f}' for d in D3) + '\n')
w(f'xi***: {len(k3)} kicks, P(k=0) = {k3.count(0)/len(k3):.4f}')
rnd = random.Random(393)
_ = [rnd.randrange(6, 5000) for _ in range(120)]           # 393 drew the B32 cells first; keep the stream identical
cells = [rnd.randrange(4, 5000) for _ in range(250)]
S = SYSD['B5']; q = S['q']; seqs = []; Dseqs = []
for c in cells:
    T = Tube('B5', F(c, q), F(c + 1, q))
    if T.run(260) is not None: continue
    for a, b, it, ln in T.P[:: max(1, len(T.P) // 3)][:3]:
        xi = q * F(a + b, 2 * T.den) * S['r'] ** T.t
        ns, ss, fr = exact_orbit('B5', xi.numerator, xi.denominator, T.t + 1)
        zp, ks = kicks('B5', ns, ss); D = defects_f('B5', ss, fr, 60); ks = ks[:len(D) - 1]
        seqs.append(ks); Dseqs.append(D[:len(ks)])
open(R + 'E1_kicks_b5.txt', 'w').write('\n'.join(' '.join(map(str, s)) + ' | ' + ' '.join(f'{d:.6f}' for d in Dd) for s, Dd in zip(seqs, Dseqs)) + '\n')
NB5 = sum(len(s) for s in seqs)
w(f'B5 pooled: {len(seqs)} orbits, {NB5} kicks, P(k=0) = {sum(s.count(0) for s in seqs)/NB5:.4f}   (393: 60 orbits, 11,940 kicks, 0.4992)')
def acf(seqlist, S):
    xs = [x for s in seqlist for x in s]; p = sum(xs) / len(xs); var = p * (1 - p); res = []
    for s_ in range(1, S + 1):
        num = 0.0; n = 0
        for s in seqlist:
            for t in range(len(s) - s_): num += (s[t] - p) * (s[t + s_] - p); n += 1
        res.append((s_, num / n / var, n))
    return res
def shared(x, y):
    n = 0
    while n < min(len(x), len(y)) and x[n] == y[n]: n += 1
    return n
ov = [shared(seqs[i], seqs[i + 1]) for i in range(0, len(seqs) - 1, 3)]
w(f'B5 pooled orbits come in triples from one cell; leading kicks shared by the first two of each triple: mean {sum(ov)/len(ov):.0f} of ~{len(seqs[0])}')
uniq = seqs[::3]
w(f'B5 one orbit per cell: {len(uniq)} orbits, {sum(len(s) for s in uniq)} kicks')
for tag, sl, p0 in (('xi*** (B32)', [[int(k == 0) for k in k3]], 0.25), ('B5 pooled (60, overlapping)', [[int(k == 0) for k in s] for s in seqs], 0.5), ('B5 one per cell (20)', [[int(k == 0) for k in s] for s in uniq], 0.5)):
    A = acf(sl, 60); band = 2 / math.sqrt(A[0][2])
    w(f'-- {tag}: Corr(1[k_t=0], 1[k_(t+s)=0]), null band +-{band:.4f} (2 sd)')
    w('   ' + ' '.join(f'{s_}:{c:+.3f}' for s_, c, n in A[:20]))
    big = [(s_, c) for s_, c, n in A if abs(c) > band]
    w(f'   lags outside the band (s <= 60): {len(big)} -> {[(s_, round(c, 3)) for s_, c in big]}  (expected ~{0.05*60:.0f} by chance)')
    # zero-run tail vs geometric
    runs = {}
    for s in sl:
        t = 0
        while t < len(s):
            if s[t]:
                r = 0
                while t + r < len(s) and s[t + r]: r += 1
                if t + r < len(s): runs[r] = runs.get(r, 0) + 1
                t += r
            else: t += 1
    tot = sum(runs.values())
    w(f'   zero-run lengths (complete runs): ' + ' '.join(f'{r}:{c}' for r, c in sorted(runs.items())))
    w('   tail P(run >= r) measured vs p0^(r-1): ' + ' '.join(f'{r}:{sum(c for rr, c in runs.items() if rr >= r)/tot:.4f}/{p0**(r-1):.4f}' for r in range(1, 9)))
    # chi-square of run histogram against geometric
    chi = 0; dof = 0
    for r in range(1, 8):
        e = tot * (1 - p0) * p0 ** (r - 1) if r < 7 else tot * p0 ** 6
        o = runs.get(r, 0) if r < 7 else sum(c for rr, c in runs.items() if rr >= 7)
        chi += (o - e) ** 2 / e; dof += 1
    w(f'   chi-square vs geometric (7 bins, last = 7+): {chi:.2f} on {dof - 1} dof')
open(R + 'E1_memory.txt', 'w').write('\n'.join(out) + '\n')
