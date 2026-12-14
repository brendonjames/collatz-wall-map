"""Build 370 E2: warm carry deficit ledger and critical decay, from Build 340's exact full histograms and 319/340's spectrum.
Z_m(rho) = sum over depth-m relay words of rho^weight.  Coin model: E Z_m = G(rho)^m, G = 2((1+rho)/2)^b."""
import sys, json, math
from fractions import Fraction as F
sys.path.insert(0, '/mnt/project-files/gibbsfreeze340/scripts')
import spec340 as S
R = '/mnt/project-files/gibbsfreeze340/raw/'
MACH = {'B32': ('h_B32_m30.txt', 3), 'B5': ('h_B5_m32.txt', 2), 'B52': ('h_B52_m26.txt', 3), 'B53': ('h_B53_m20.txt', 4), 'B32P': ('h_B32P_m28.txt', 3)}
def G(rho, b): return 2 * ((1 + rho) / 2) ** b
def rho_c(b): return 2 ** (1 - 1 / b) - 1    # G = 1
out = {}
for name, (fn, b) in MACH.items():
    H = S.load_hist(R + fn); M = max(H)
    for m in H: assert sum(H[m].values()) == 2 ** m, (name, m)
    rows = {}
    for rho_lab, rho in (('1/2', 0.5), ('rho_c', rho_c(b)), ('0.30', 0.30), ('0.40', 0.40), ('0.60', 0.60), ('0.70', 0.70), ('0.80', 0.80)):
        g = G(rho, b)
        C = [sum(n * rho ** w for w, n in H[m].items()) / g ** m for m in range(M + 1)]
        rows[rho_lab] = {'rho': rho, 'C': C}
    out[name] = {'b': b, 'M': M, 'rows': rows}
json.dump(out, open('/mnt/project-files/frontslice370/raw/E2_warm_ledger.json', 'w'))
with open('/mnt/project-files/frontslice370/raw/E2_warm_ledger.txt', 'w') as f:
    for name, d in out.items():
        print(f"== {name} (b = {d['b']}, exact histogram to m = {d['M']})", file=f)
        for lab, r in d['rows'].items():
            C = r['C']; Cinf = C[-1]
            share = [math.log(C[L]) / math.log(Cinf) if Cinf < 1 and C[L] > 0 else float('nan') for L in range(len(C))]
            L99 = next((L for L in range(len(C)) if abs(math.log(C[L]) - math.log(Cinf)) <= 0.01 * abs(math.log(Cinf))), None)
            print(f"  rho = {lab} ({r['rho']:.6f}): C_L for L = 1..10: " + ' '.join(f'{c:.4f}' for c in C[1:11]) + f" | L = {d['M']}: {Cinf:.5f}", file=f)
            print(f"     share of ln C_final captured by L = 1..6: " + ' '.join(f'{s:.3f}' for s in share[1:7]) + f" | first L within 1% of ln C_final: {L99}", file=f)
print(open('/mnt/project-files/frontslice370/raw/E2_warm_ledger.txt').read())

# ---------- part 2: critical decay at rho_f ----------
import numpy as np
RHOF = {'B32': (0.210583890039, 3, 'N_B32.json'), 'B5': (0.123630684649, 2, 'N_B5.json')}
crit = {}
with open('/mnt/project-files/frontslice370/raw/E2_critical.txt', 'w') as f:
    for name, (rf, b, fn) in RHOF.items():
        N = json.load(open(R + fn)); K = len(N[0]) - 1; g = G(rf, b)
        ms, vals = [], []
        for m, row in enumerate(N):
            lo = sum(n * rf ** w for w, n in enumerate(row)); miss = 2 ** m - sum(row); hi = lo + miss * rf ** (K + 1)
            if m >= 1 and hi / lo < 1.001: ms.append(m); vals.append(lo / g ** m)
            elif m >= 1:
                print(f"  {name} m = {m}: interval [{lo / g**m:.4e}, {hi / g**m:.4e}] not tight, lower bound only", file=f); break
        crit[name] = (ms, vals)
        print(f"== {name} at rho_f = {rf}: tight (rel width < 1e-3) to m = {ms[-1]}", file=f)
        for lo_m, hi_m in ((15, ms[-1]), (20, ms[-1]), (10, 30), (25, ms[-1])):
            sel = [(m, v) for m, v in zip(ms, vals) if lo_m <= m <= hi_m]
            if len(sel) < 4: continue
            x = np.log([m for m, _ in sel]); y = np.log([v for _, v in sel]); A = np.vstack([x, np.ones_like(x)]).T
            (a, c), res, *_ = np.linalg.lstsq(A, y, rcond=None)
            print(f"  fit m = {lo_m}..{hi_m}: Z/G^m ~ {math.exp(c):.4g} m^({a:.3f})", file=f)
        print("  m, Z/G^m: " + ', '.join(f'{m}:{v:.4e}' for m, v in zip(ms, vals) if m % 5 == 0), file=f)
    # i.i.d. coin tree at rho_f by population dynamics: Z_m = rho^S (Z' + rho Z''), S ~ Bin(b-1, 1/2) (the two children's weights c, c+1)
    rng = np.random.default_rng(370)
    for name, (rf, b, fn) in RHOF.items():
        g = G(rf, b); NP = 2_000_000; Zp = np.ones(NP); rec = []
        for m in range(1, 201):
            i = rng.integers(0, NP, NP); j = rng.integers(0, NP, NP); S_ = rng.binomial(b - 1, 0.5, NP)
            Zp = rf ** S_ * (Zp[i] + rf * Zp[j]) / g
            if m in (10, 15, 20, 30, 45, 60, 80, 100, 140, 200):
                rec.append((m, float(np.exp(np.mean(np.log(Zp)))), float(np.median(Zp)), float(np.mean(Zp))))
        print(f"== coin tree (independent coins) at rho_f, {name}: m, typical exp<ln Z/G^m>, median, pool mean (exact mean is 1)", file=f)
        for r in rec: print(f"  {r[0]:4d} {r[1]:.4e} {r[2]:.4e} {r[3]:.3f}", file=f)
        for (m1, m2) in ((15, 45), (30, 100), (60, 200)):
            a1 = dict((r[0], r[1]) for r in rec)
            if m1 in a1 and m2 in a1: print(f"  typical-value exponent over m = {m1}..{m2}: {math.log(a1[m2] / a1[m1]) / math.log(m2 / m1):.3f}", file=f)
print(open('/mnt/project-files/frontslice370/raw/E2_critical.txt').read())
