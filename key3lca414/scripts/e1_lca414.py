"""Build 414 E1 analysis: the exact split-age decomposition of C5 on the three trees (input: raw/lca_<MACH>.txt from run_e1.sh).
  C5(pi_M) = 31/N_eff(M) + sum_j Pi_M(j) Delta5(M, j)   (exact rational identity, checked against key3wave413/raw/E1.json)
  Pi_M(j) = ordered pair mass with last common ancestor at depth M - j;  Delta5 = 32 P(collide mod 32 | split age j) - 1."""
import sys, json, math; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib414 as L
E413 = json.load(open(f'{L.PF}/key3wave413/raw/E1.json'))
log = open(f'{L.RAW}/E1.txt', 'w'); tab = open(f'{L.RAW}/E1_table.txt', 'w')
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
OUT = {}
BANDS = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 8), (9, 12), (13, 28)]
for m in L.MS:
    T = L.read_lca(m); pr(f'\n================ {m} ================'); D = {}
    nid = nC = nN = nP1 = 0
    for M in range(1, 29):
        ne, Pi, De, C5 = L.split_table(T[M]); D[M] = (ne, Pi, De, C5)
        lhs = 31 / ne + sum(Pi[j] * De[j] for j in Pi if De[j] is not None)
        nid += lhs == C5 and 1 / ne + sum(Pi.values()) == 1
        nC += C5 == Fr(E413[m]['C']['5'][M]); nN += ne == Fr(E413[m]['Neff'][M]); nP1 += Pi[1] * ne == Fr(4, 5)
    pr(f'E1.1  exact identity 31/N_eff + sum_j Pi Delta5 = C5 and 1/N_eff + sum_j Pi = 1: {nid}/28;  C5 equals key3wave413: {nC}/28;'
       f'  N_eff equals key3wave413: {nN}/28;  Pi_M(1) N_eff(M) = 4/5 exactly: {nP1}/28')
    # full table
    tab.write(f'\n==== {m}: per M, per split age j: N_eff*Pi(j), Delta5(M,j), net = N_eff*Pi*Delta5 ====\n')
    for M in range(1, 29):
        ne, Pi, De, C5 = D[M]
        tab.write(f'M={M} N_eff={float(ne):.6g} C5={float(C5):.6g} C5*N_eff/31={float(C5 * ne / 31):.5f}\n')
        for j in range(1, M + 1):
            tab.write(f'  j={j:2d}  N_eff*Pi={float(ne * Pi[j]):12.5f}  Delta5={"   none" if De[j] is None else f"{float(De[j]):+.6e}"}'
                      f'  net={0 if De[j] is None else float(ne * Pi[j] * De[j]):+.5f}\n')
    # E1.2 where the repulsion comes from (m = 16..28)
    R5 = [float(D[M][3] * D[M][0] / 31) for M in range(16, 29)]
    pr(f'E1.2  mean shot ratio C5 N_eff/31 over M = 16..28: {np.mean(R5):.4f}  ->  mean off-diagonal net (N_eff units): {31 * np.mean(R5) - 31:+.3f}')
    band = {}
    for b in BANDS:
        v = [float(sum(D[M][0] * D[M][1][j] * D[M][2][j] for j in range(b[0], min(b[1], M) + 1) if D[M][2][j] is not None)) for M in range(16, 29)]
        band[f'{b[0]}-{b[1]}'] = v
        pr(f'  split ages {b[0]:2d}..{b[1]:2d}: mean net {np.mean(v):+7.3f}   per M=16..28: ' + ' '.join(f'{x:+.1f}' for x in v))
    res = [(M, j, float(D[M][2][j])) for M in range(1, 29) for j in range(1, min(4, M) + 1) if D[M][2][j] is not None and D[M][2][j] > 1]
    pr(f'  young-split resonances (j <= 4, Delta5 > 1): ' + ', '.join(f'(M={a},j={b}: {c:+.2f})' for a, b, c in res))
    # E1.3 decay with split age
    pr('E1.3  decay with split age (M = 20..28): rms Delta5, mean N_eff Pi, rms net per age')
    rows = []
    for j in range(1, 25):
        Ms = range(max(20, j + 1), 29)
        v = [float(D[M][2][j]) for M in Ms]; a = [float(D[M][1][j] * D[M][0]) for M in Ms]
        rows.append((j, math.sqrt(np.mean(np.square(v))), np.mean(a), math.sqrt(np.mean(np.square(np.array(v) * np.array(a))))))
    for j, r, a, n_ in rows:
        if j <= 8 or j % 2 == 0: pr(f'  j={j:2d}  rms|Delta5|={r:.3e}  N_eff*Pi={a:10.2f}  rms net={n_:.3f}')
    jj = np.array([r[0] for r in rows if 6 <= r[0] <= 22]); rr = np.array([math.log(r[1]) for r in rows if 6 <= r[0] <= 22])
    aa = np.array([math.log(r[2]) for r in rows if 6 <= r[0] <= 22])
    dec = math.exp(np.polyfit(jj, rr, 1)[0]); gro = math.exp(np.polyfit(jj, aa, 1)[0])
    pr(f'  fitted per-age factor j = 6..22: |Delta5| x{dec:.4f} per age;  N_eff*Pi x{gro:.4f} per age;  product x{dec * gro:.4f}  (1/1.515 = {1 / 1.515:.4f})')
    absS = [float(D[M][0] * sum(D[M][1][j] * abs(D[M][2][j]) for j in range(1, M + 1) if D[M][2][j] is not None)) for M in range(1, 29)]
    pr('  N_eff * sum_j Pi |Delta5| by M = 10..28: ' + ' '.join(f'{x:.1f}' for x in absS[9:]))
    k_ = np.polyfit(np.arange(16, 29), absS[15:], 1)
    pr(f'  linear trend M = 16..28: slope {k_[0]:+.2f} per level  (bounded or slowly growing, never tracking N_eff)')
    OUT[m] = {'R5mean': float(np.mean(R5)), 'band': band, 'res': res, 'decay': dec, 'growth': gro, 'absS': absS,
              'rows': rows, 'checks': {'id': nid, 'C5': nC, 'Neff': nN, 'Pi1': nP1}}
json.dump(OUT, open(f'{L.RAW}/E1.json', 'w'), indent=0)
