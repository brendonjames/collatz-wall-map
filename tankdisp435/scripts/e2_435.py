"""E2 for tankdisp435: the one-step look-ahead law for the kick.  D_(t+1) = r D_t + k_t (r = 9/8 on B32, 5/4 on B5).
Model: the kick is drawn so that the next defect lands where the stationary density rho puts it:
      P(k | D_t = x) = rho(r x + k) / sum_j rho(r x + j)     (j over the kick alphabet)
rho is estimated from the same orbits (histogram, cross-fitted: rho from the first half of each orbit, test on the second).
Consequence when the kick lattice is fine compared with rho's spread (B32): sum_j rho(rx + j) ~ 1 (periodisation), so
      P(k = 0 | x) ~ rho(9x/8): the middle is flat because rho is flat, at rho(0).
When rho is narrow compared with the lattice (B5), the j = +-1 terms are small near x = 0 and P(0 | x) is pushed up.
usage: e2_435.py"""
import sys, math
import numpy as np
sys.dont_write_bytecode = True
R = '/mnt/project-files/tankdisp435/raw/'
out = []
def w(s=''): print(s); out.append(s)
L = open(R + 'E1_kicks_xi3.txt').read().split('\n')
k3 = np.array(list(map(int, L[0].split()))); D3 = np.array(list(map(float, L[1].split())))
n = min(len(D3) - 1, len(k3)); k3 = k3[:n]; D3 = D3[:n]
b5 = [l.split('|') for l in open(R + 'E1_kicks_b5.txt').read().strip().split('\n')][::3]
kb = [np.array(list(map(int, a.split()))) for a, b in b5]; Db = [np.array(list(map(float, b.split()))) for a, b in b5]
def run(tag, ks_list, D_list, r, J, nb=16):
    allD = np.concatenate(D_list); W = np.abs(allD).max() * 1.0001
    edges = np.linspace(-W, W, nb + 1)
    # cross-fit: rho from first halves, test on second halves (and vice versa), pooled
    pred_all = []; obs_all = []; bins_all = []
    for train, test in ((0, 1), (1, 0)):
        trD = np.concatenate([d[: len(d) // 2] if train == 0 else d[len(d) // 2:] for d in D_list])
        fine = np.linspace(-W, W, 201); dens, _ = np.histogram(trD, bins=fine, density=True)
        def rho(y):
            y = np.asarray(y); i = np.clip(((y + W) / (2 * W) * 200).astype(int), 0, 199)
            return np.where(np.abs(y) < W, dens[i], 0.0)
        for k, d in zip(ks_list, D_list):
            sl = slice(0, len(d) // 2) if test == 0 else slice(len(d) // 2, len(d) - 1)
            x = d[sl]; kk = k[sl]
            num = rho(r * x); den = sum(rho(r * x + j) for j in J)
            pred_all.append(np.where(den > 0, num / np.maximum(den, 1e-300), 0.0)); obs_all.append((kk == 0).astype(float)); bins_all.append(np.digitize(x, edges) - 1)
    pr = np.concatenate(pred_all); ob = np.concatenate(obs_all); bi = np.concatenate(bins_all)
    w(f'== {tag}: {len(ob)} steps, window |D| < {W:.3f}, kick alphabet {J}, P(k=0) = {ob.mean():.4f}')
    w('   bin centre   n     measured P(k=0|D)   look-ahead prediction')
    for b in range(nb):
        m = bi == b
        if m.sum() >= 30: w(f'   {0.5*(edges[b]+edges[b+1]):+7.3f}  {m.sum():6d}     {ob[m].mean():.3f}              {pr[m].mean():.3f}')
    w(f'   overall: measured {ob.mean():.4f}, predicted {pr.mean():.4f};  Brier score model {np.mean((pr-ob)**2):.4f} vs constant {np.mean((ob.mean()-ob)**2):.4f}')
    fine = np.linspace(-W, W, 201); dens, _ = np.histogram(allD, bins=fine, density=True)
    mid = dens[90:111].mean(); w(f'   stationary density at the middle rho(|D| < {0.1*W:.2f}) = {mid:.4f}')
    per = [sum(np.interp(x + j, 0.5*(fine[1:]+fine[:-1]), dens, left=0, right=0) for j in J) for x in np.linspace(-0.5, 0.5, 11)]
    w(f'   periodisation sum_j rho(x + j) for x in [-0.5, 0.5]: min {min(per):.3f}, max {max(per):.3f}')
    return mid
m3 = run('B32 xi***', [k3], [D3], 9 / 8, range(-3, 4))
m5 = run('B5 one orbit per cell (20)', kb, Db, 5 / 4, range(-1, 2))
open(R + 'E2_lookahead.txt', 'w').write('\n'.join(out) + '\n')
