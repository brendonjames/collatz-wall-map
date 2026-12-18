#!/usr/bin/env python3
"""e1_428.py -- E1: pair collisions P(N(w) = N(w') mod |D|) stratified by swap distance d, on (8,5), (19,12), (27,17) of 3x+1 and
(30,13) of 5x+1, from raw/E1_slices_raw.txt (slice428.c, exhaustive).
  n_d  = number of unordered pairs of U-subsets of [L] at swap distance d, EXACT by a lattice-path DP: the swap distance is the
         area between the two counting staircases, d = sum_p |c(p) - c'(p)|.
  e_d  = n_d / |D| (coin-flip expectation of colliding pairs at distance d);  c_d = observed.
  Then the quantitative link to the 379 under-dispersion: for occupancy counts with mean lam and variance s2, the empty-site
  probability is exp(-lam + (s2 - lam)/2 - ...) (factorial cumulants); s2 is fixed by the total number of colliding pairs
  (sum_r c_r^2 = n + 2 * collisions), so the collision deficit predicts the empty-residue deficit.
usage: e1_428.py OUT"""
import sys, math, json
sys.dont_write_bytecode = True
import numpy as np
recs = []
lines = open('/mnt/project-files/swapwalk428/raw/E1_slices_raw.txt').read().split('\n')
for i, l in enumerate(lines):
    if l.startswith('L '):
        t = l.split(); r = dict(L=int(t[1]), U=int(t[3]), m=int(t[5]), n=int(t[7]), D=int(t[9]), hit=int(t[11]), zero=int(t[13]), s2=float(t[15]))
        r['occ'] = list(map(int, lines[i + 1].split()[1:])); r['col'] = list(map(int, lines[i + 2].split()[1:])); recs.append(r)
def pairs_by_distance(L, U):
    """ordered pairs (S, S') of U-subsets of [L] by d = sum_p |c(p) - c'(p)|; DP over positions, state (i, i', d)."""
    dmax = U * L + 1
    cur = np.zeros((U + 1, U + 1, dmax), dtype=object); cur[0, 0, 0] = 1
    for p in range(L):
        nxt = np.zeros_like(cur)
        for i in range(U + 1):
            for ip in range(U + 1):
                v = cur[i, ip]
                if not any(v): continue
                for a in (0, 1):
                    for b in (0, 1):
                        ni, nip = i + a, ip + b
                        if ni > U or nip > U: continue
                        dd = abs(ni - nip)
                        nxt[ni, nip, dd:] += v[:dmax - dd]
        cur = nxt
    return cur[U, U]
o = open(sys.argv[1], 'w')
def w(x=''): o.write(x + '\n'); o.flush(); print(x, flush=True)
out = {}
for r in recs:
    L, U, D, n = r['L'], r['U'], r['D'], r['n']
    od = pairs_by_distance(L, U)
    tot = sum(od)
    assert tot == math.comb(L, U) ** 2
    un = [int(od[d]) // 2 for d in range(len(od))]           # unordered pairs at distance d >= 1
    col = r['col']; ncol = sum(col)
    w(f'== slice ({L}, {U}) of {r["m"]}x+1: {n} words, |D| = {D}, residues hit {r["hit"]}, words on 0: {r["zero"]}')
    w(f'   colliding pairs: observed {ncol}, coin-flip expectation {sum(un[1:]) / D:.1f}  (ratio {ncol / (sum(un[1:]) / D):.4f})')
    dmin = next(d for d in range(len(col)) if col[d] > 0)
    w(f'   smallest swap distance of any collision: d = {dmin}  (coin-flip expectation of collisions at d < {dmin}: {sum(un[1:dmin]) / D:.2f})')
    w('    d   pairs at d (exact)   expected coll.   observed   ratio    cumulative deficit')
    cum = 0.0; rows = []
    for d in range(1, min(len(col) - 1, len(un), 62)):
        e = un[d] / D; cum += e - col[d]; rows.append((d, un[d], e, col[d]))
        if (d <= 16 or d % 8 == 0) and e > 0: w(f'   {d:3d}  {un[d]:18d}   {e:14.2f}   {col[d]:8d}   {col[d] / e if e else float("nan"):6.3f}   {cum:12.1f}')
    tail_e = sum(un[62:]) / D; tail_o = col[63] if len(col) > 63 else 0
    tot_def = sum(un[1:]) / D - ncol
    un = un + [0] * 70
    w(f'   total collision deficit {tot_def:.1f}; share of it at d <= 2*dmin: {sum(un[d] / D - col[d] for d in range(1, 2 * dmin + 1)) / tot_def:.3f}')
    lam = n / D; s2 = r['s2'] / D - lam * lam; s2_rand = lam * (1 - 1 / D)
    emp_obs = r['occ'][0]; emp_rand = D * (1 - 1 / D) ** n
    emp_pred = D * math.exp(-lam + (s2 - lam) / 2)
    emp_pred_rand = D * math.exp(-lam + (s2_rand - lam) / 2)
    w(f'   occupancy: mean {lam:.5f}, variance observed {s2:.5f} vs random {s2_rand:.5f}')
    w(f'   empty residues: observed {emp_obs}, random model {emp_rand:.0f}, predicted from the observed variance {emp_pred:.0f} (second-order formula; on the random variance it gives {emp_pred_rand:.0f})')
    sd = math.sqrt(D * math.exp(-lam) * (1 - (1 + lam) * math.exp(-lam)))
    w(f'   deficit in sigmas: observed {(emp_rand - emp_obs) / sd:.1f} sigma; explained by the variance alone: {(emp_rand - emp_pred) / sd:.1f} sigma')
    w()
    out[f'{L},{U},{r["m"]}'] = dict(dmin=dmin, ratio=ncol / (sum(un[1:]) / D), deficit=tot_def, emp_obs=emp_obs, emp_rand=emp_rand, emp_pred=emp_pred, rows=rows[:40])
json.dump(out, open(sys.argv[1].replace('.txt', '.json'), 'w'), indent=1)
o.close()
