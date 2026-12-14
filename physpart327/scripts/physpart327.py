"""Build 327 analysis of the exact relay-tree histograms n[m][w][c] from gibbs327.c (HIST) and the k-step maxima (MK).
Z_m(rho) = sum_w,c n rho^w ; Gibbs measure P_(m,rho)(sigma) = rho^(S2 r)/Z_m ; coin c = smaller admissible child digit.
Checks the one-step identity Z_(m+1)(rho) = (1+rho) sum n rho^(w + S2(c)) exactly (Fractions), tabulates the Gibbs coin law,
the step ratio, Z/DC, and the Gibbs entropy H = log Z - <w> log rho (nats) with exp(H) = effective number of paths.
usage: python3 -I physpart327.py RAWDIR"""
import sys, math
from fractions import Fraction as Fr
from collections import defaultdict
RAW = sys.argv[1]
out = []
def say(s): print(s); out.append(s)
B = {'B32': 3, 'B32P': 3, 'B52': 3, 'B5': 2, 'B53': 4}
for name in ('B32', 'B32P', 'B52', 'B5', 'B53'):
    H = defaultdict(int); M = 0
    for l in open(f'{RAW}/h_{name}.txt'):
        m, w, c, n = map(int, l.split()); H[(m, w, c)] += n; M = max(M, m)
    say(f'\n## {name} (b = {B[name]}), depths 0..{M}')
    # exact identity
    bad = 0
    for rho in (Fr(1, 2), Fr(1, 4), Fr(1, 3)):
        for m in range(0, M):
            Z1 = sum(n * rho ** w for (mm, w, c), n in H.items() if mm == m + 1)
            rhs = (1 + rho) * sum(n * rho ** (w + bin(c).count('1')) for (mm, w, c), n in H.items() if mm == m)
            bad += Z1 != rhs
    say(f'one-step identity Z_(m+1) = (1+rho) sum rho^(S2 r + S2 c), exact Fractions, rho in {{1/2,1/4,1/3}}, m = 0..{M-1}: {bad} failures')
    for rho in (0.5, 0.25):
        DC = lambda m: (2 * ((1 + rho) / 2) ** B[name]) ** m
        say(f'rho = {rho}: m | Z_m | Z_(m+1)/Z_m | Z_m/DC_m | Gibbs coin law p(c) | E[rho^S2(c)] | <w>/m | H (nats) | exp(H) | exp(H)^(1/m) | s_min')
        prevZ = None
        rows = []
        for m in range(0, M + 1):
            items = [(w, c, n) for (mm, w, c), n in H.items() if mm == m]
            Z = sum(n * rho ** w for w, c, n in items)
            ncoin = 2 ** (B[name] - 1)
            p = [sum(n * rho ** w for w, cc, n in items if cc == c) / Z for c in range(ncoin)]
            Ew = sum(n * w * rho ** w for w, c, n in items) / Z
            Hn = math.log(Z) - Ew * math.log(rho)
            Erho = sum(p[c] * rho ** bin(c).count('1') for c in range(ncoin))
            smin = min(w for w, c, n in items)
            rows.append((m, Z, p, Erho, Ew, Hn, smin))
            if name == 'B32P' and m >= 1 and (m % 4 == 2 or m == M): say(f'    [ghost share] m = {m}: rho^3 / Z_m = {rho ** 3 / Z:.4f}  (the single path r = 7, 7, 7, ... carries this fraction)')
        for i, (m, Z, p, Erho, Ew, Hn, smin) in enumerate(rows):
            if m == 0: continue
            ratio = rows[i + 1][1] / Z if i + 1 < len(rows) else float('nan')
            if m <= 4 or m % 2 == 0 or m >= M - 2:
                say(f'  {m} | {Z:.6e} | {ratio:.5f} | {Z/DC(m):.4f} | {[round(x, 4) for x in p]} | {Erho:.5f} | {Ew/m:.4f} | {Hn:.3f} | {math.exp(Hn):.4g} | {math.exp(Hn/m):.4f} | {smin}')
open(f'{RAW}/E1_gibbs.txt', 'w').write('\n'.join(out) + '\n')
# MK maxima
out2 = []
for name in ('B32', 'B32P'):
    out2.append(f'\n## {name}: max over depth-m nodes of M_k(sigma; rho) = sum over depth-(m+k) descendants rho^(dw)   (rho = 1/2 | 1/4 | 0.6)')
    T = {}
    for l in open(f'{RAW}/mk_{name}.txt'):
        m, k, a, b, c = l.split(); T[(int(m), int(k))] = (float(a), float(b), float(c))
    for k in (1, 2, 3, 4, 6, 8, 10, 12):
        out2.append(f'k = {k}: ' + ', '.join(f'm={m}: {T[(m,k)][0]:.3f}/{T[(m,k)][1]:.3f}/{T[(m,k)][2]:.3f}' for m in range(1, 15) if (m, k) in T and m % 2 == 0))
print('\n'.join(out2)); open(f'{RAW}/E1_MK.txt', 'w').write('\n'.join(out2) + '\n')
