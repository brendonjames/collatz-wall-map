"""Build 340 controls + the ray test.
RAYS: R(m, x m) = N_m(w)/E_coin along fixed slopes x = w/m (B3,2: full histograms m <= 30 and the K = 49 spectrum beyond).
  An exponentially decaying R on a ray means the tree's low-weight entropy sits below the coin's there.
CONTROLS:
  B3,2P planted positive ghost: Z_m >= rho^3 for all m (the word riding y = 7), so f_m -> 0 at every rho > 0 (total condensation).
  B5,2 (b = 3) and B5,3 (b = 4): same two-child law, coin floors c_step = b H^-1((b-1)/b); Z/G^m flat at rho = 1/2?
  Negative ghosts -5, -9: the all-L / all-L' words have r_W = 8^m - 5, 8^m - 9, weight 3m - 1 both: they sit at the TOP of the
    spectrum, contributing rho^(3m-1) -- invisible to low-weight freezing.  Checked in the full histograms.
  3x+1 single spine: the odd-run tree of (3x+1)/2 has one node per depth, r = 2^m - 1, weight m: Z_m = rho^m exactly, f = ln rho for all
    rho (frozen everywhere, zero entropy, no annealed phase)."""
import sys, os, json, math
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, os.path.dirname(__file__)); from spec340 import *
R = '/mnt/project-files/gibbsfreeze340/raw/'
out = open(R + 'CTRL.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
N = json.load(open(R + 'N_B32.json')); Hf = load_hist(R + 'h_B32_m30.txt')
def Nmw(m, w):
    if m in Hf: return Hf[m].get(w, 0)
    return N[m][w] if w <= 49 and m < len(N) else None
say('RAYS on B3,2: R(m, round(x m)) for slopes x')
for x in (0.6, 0.65, 0.7, 0.8, 0.9, 1.0, 1.2):
    row = []
    for m in range(10, 79, 4):
        w = round(x * m); v = Nmw(m, w)
        if v is None: continue
        row.append((m, v / (comb(3 * m, w) / 4**m)))
    if len(row) >= 3:
        (m1, r1), (m2, r2) = row[len(row) // 3], row[-1]
        rate = (math.log(r2) - math.log(r1)) / (m2 - m1) if r1 > 0 and r2 > 0 else float('nan')
        say(f'  x = {x}: ' + ' '.join(f'{m}:{r:.3g}' for m, r in row) + f'   log-slope (2nd third -> last) {rate:+.4f}/step')
say()
say('Positive ghost B3,2P (exact histograms to m = 28)')
GP = load_hist(R + 'h_B32P_m28.txt')
for r in (Fr(1, 2), Fr(1, 4), Fr(1, 8), Fr(1, 16)):
    vals = [(m, sum(Fr(v) * r**w for w, v in GP[m].items())) for m in (8, 16, 24, 28)]
    say(f'  rho = {r}: ' + ', '.join(f'm={m}: Z={float(z):.4e} (Z/rho^3 = {float(z / r**3):.3f})' for m, z in vals) + f';  min_w at m=28: {min(GP[28])}')
say('  => Z_m >= rho^3 at every m: f_m(rho) >= 3 ln(rho)/m -> 0 (decay rate 0 at every rho: total condensation onto the ghost word).')
say()
for name, b, hp in (('B5,2', 3, 'h_B52_m26.txt'), ('B5,3', 4, 'h_B53_m20.txt'), ('B5', 2, 'h_B5_m32.txt')):
    H = load_hist(R + hp); mx = max(H)
    import mpmath as mp
    h = mp.findroot(lambda t: -t * mp.log(t, 2) - (1 - t) * mp.log(1 - t, 2) - mp.mpf(b - 1) / b, (mp.mpf('1e-9'), mp.mpf('0.5')), solver='bisect')
    c = float(b * h); rf = float(h / (1 - h))
    sm = [min(H[m]) for m in range(mx + 1)]
    for r in (Fr(1, 2),):
        G = (1 + r)**b / 2**(b - 1)
        ratios = [float(sum(Fr(v) * r**w for w, v in H[m].items()) / G**m) for m in range(mx - 6, mx + 1, 2)]
    say(f'{name}: b = {b}, c_step = {c:.6f}, rho_f = {rf:.6f};  Z_m(1/2)/G^m at m = {mx-6}..{mx} step 2: ' + ', '.join(f'{v:.4f}' for v in ratios)
        + f';  s_min({mx}) = {sm[mx]} vs c_step m = {c*mx:.2f}')
say()
say('Negative ghosts on B3,2 (full histograms to m = 30): weight of the all-L word r = 8^m - 5 and all-L\' word r = 8^m - 9')
for m in (10, 20, 30):
    wL = bin(8**m - 5).count('1'); wLp = bin(8**m - 9).count('1')
    top = max(Hf[m]); say(f'  m = {m}: S2(8^m - 5) = {wL} = 3m - 1, S2(8^m - 9) = {wLp} = 3m - 1;  histogram top weight {top}, count there {Hf[m][top]};'
                          f'  share of Z_m(1/2) from w >= 3m - 2: {float(sum(Fr(v, 2**w) for w, v in Hf[m].items() if w >= 3*m-2) / sum(Fr(v, 2**w) for w, v in Hf[m].items())):.2e}')
say('  => the negative ghosts are the coldest words in the tree (rho^(3m-1)); they cannot freeze the low-weight side.')
say()
say('3x+1 single spine: x odd runs exactly a = v2(x+1) consecutive (3x+1)/2 steps, so a run of >= m+1 steps <-> x = -1 mod 2^(m+1)')
for m in (4, 8, 12):
    M = 2**(m + 1); good = []
    for r in range(1, 2 * M, 2):
        x = r; run = 0
        while x % 2 == 1: x = (3 * x + 1) // 2; run += 1
        if run >= m + 1: good.append(r % M)
    say(f'  m = {m}: odd r < 2^({m}+2) with an odd run >= {m+1}: residues mod 2^({m}+1) = {sorted(set(good))} (= 2^({m}+1) - 1 only);  '
        f'one node per depth, weight {m+1}: Z = rho^({m+1}), f = ln rho at every rho (frozen everywhere, zero entropy, no bulk)')
