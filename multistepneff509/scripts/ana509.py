# Build 509 analysis: identity check (exact), N_eff ratios, shell occupancies (exact), certificates, E2 bad sets, argmax anatomy.
import os, sys, json, math, struct
from fractions import Fraction as Fr
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'raw')
MACHS = ['B32', 'B52', 'B32P']; TILTS = {'1/2': (Fr(1, 2), 0, 1), '4/7': (Fr(4, 7), 2, 3)}
SAFE = 1e-9
out = {}; L1 = []; L2 = []; L0 = []
def p(L, s): L.append(s); print(s)
def ev(c, w):  # exact polynomial evaluation
    acc = Fr(0); x = Fr(1)
    for a in c: acc += a * x; x *= w
    return acc
for M in MACHS:
    out[M] = {}
    # ---------------- P0: identity ----------------
    C = {}; R = {}
    for ln in open(os.path.join(RAW, f'ident_{M}.txt')):
        t = ln.split()
        if t[0] == 'C': C[int(t[1])] = [int(x) for x in t[2:]]
        if t[0] == 'R': R[(int(t[1]), int(t[2]))] = [int(x) for x in t[3:]]
    polyeq = sum(R[key] == C[key[0] + key[1]] for key in R); ntr = len(R)
    viol = 0; nchk = 0
    for tn, (rho, _, _) in TILTS.items():
        Z = {d: (ev(C[d], rho), ev(C[d], rho * rho)) for d in C}
        for (d, k), r in R.items():
            if d + k > 30: continue
            Neff_d = Z[d][0]**2 / Z[d][1]; Neff_dk = Z[d + k][0]**2 / Z[d + k][1]
            EM1 = ev(r, rho) / Z[d][0]; EM2 = ev(r, rho * rho) / Z[d][1]
            nchk += 1; viol += (Neff_dk / Neff_d != EM1**2 / EM2)
    p(L0, f'{M}: Z_(d+k)(x) == sum_v x^S_v M_k(z_v mod 2^(3k-1), phase_d)(x) as integer polynomials on {polyeq}/{ntr} (d, k) pairs (d <= 24, k <= 6); '
          f'exact N_eff ratio identity at rho = 1/2, 4/7: {nchk - viol}/{nchk} hold, {viol} violations')
    out[M]['ident'] = dict(poly=[polyeq, ntr], ratio=[nchk - viol, nchk])
    # ---------------- tree data ----------------
    N = {}; Q = []
    for ln in open(os.path.join(RAW, f'tree_{M}.txt')):
        t = ln.split()
        if t[0] == 'N': N[(int(t[1]), int(t[2]))] = [int(x) for x in t[3:]]
        if t[0] == 'Q': Q.append(dict(d=int(t[1]), q=int(t[2]), qmax=float(t[3]), qmean=float(t[4]), z=int(t[5]), r=int(t[6]), rc=int(t[7]), rg=int(t[8])))
    # shell occupancies pi_d^(w)(F_r) exact
    occ = {}
    for tn, (rho, _, _) in TILTS.items():
        for w, wn in ((rho, 'rho'), (rho * rho, 'rho2')):
            for d in range(0, 29):
                rows = {r: ev(N[(d, r)], w) for r in range(0, 21) if (d, r) in N}
                Z = sum(rows.values())
                occ[(tn, wn, d)] = {r: sum(v for rr, v in rows.items() if rr >= r) / Z for r in range(0, 21)}
    out[M]['occ'] = {f'{a}|{b}|{c}': {str(r): float(v) for r, v in occ[(a, b, c)].items()} for (a, b, c) in occ}
    # node-count baseline: fraction of depth-d nodes with freerun >= r
    base = {}
    for d in range(29):
        tot = sum(sum(N[(d, r)]) for r in range(21) if (d, r) in N)
        base[d] = {r: sum(sum(N[(d, rr)]) for rr in range(r, 21) if (d, rr) in N) / tot for r in range(21)}
    for tn in TILTS:
        for r in (1, 2, 3, 4, 6, 8, 10):
            vals = [float(occ[(tn, 'rho2', d)][r]) for d in range(1, 29)]
            p(L1, f'{M} rho={tn}: squared-tilt occupancy pi_d(F_{r}) over d = 1..28: min {min(vals):.4f} max {max(vals):.4f}  (d=28: {vals[-1]:.4f}; node fraction at d=28: {base[28][r]:.2e})')
    # ---------------- shell tables ----------------
    SH = {}; BAD = []
    for ln in open(os.path.join(RAW, f'shells_{M}.txt')):
        t = ln.split()
        if t[0] == 'P':
            k, d, r = int(t[1]), int(t[2]), int(t[3]); v = [float(x) for x in t[5:]]
            SH[(k, d, r)] = dict(n=int(t[4]), mx=v[0:4], mn=v[4:8], sm=v[8:12])
        if t[0] == 'A':
            k, r = int(t[1]), int(t[2]); v = [float(x) for x in t[4:]]
            SH[(k, 'A', r)] = dict(n=int(t[3]), mx=v[0:4], mn=v[4:8], sm=v[8:12])
        if t[0] == 'B':
            BAD.append(dict(k=int(t[1]), d=int(t[2]), q=int(t[3]), mu=float(t[4]), bad=int(t[5]), sh=[int(x) for x in t[6:]]))
    # W bins for TV (mod 2^14)
    W = {}
    raw = open(os.path.join(RAW, f'tree_{M}.txt.W.bin'), 'rb').read(); nb = 1 << 14
    import array
    arr = array.array('d'); arr.frombytes(raw)
    def tv(d, k, i):
        nbk = 1 << (3*k - 1); acc = [0.0] * nbk
        base0 = d * nb * 4
        for u in range(nb): acc[u % nbk] += arr[base0 + u*4 + i]
        Z = sum(acc); return 0.5 * sum(abs(a / Z - 1.0 / nbk) for a in acc)
    # ---------------- certificates ----------------
    cert = {}
    for tn, (rho, i1, i2) in TILTS.items():
        Zx = {d: (ev(C[d], rho), ev(C[d], rho * rho)) for d in range(0, 31)}
        Ne = {d: Zx[d][0]**2 / Zx[d][1] for d in Zx}
        for k in range(1, 8):
            tr = 0; truth = 0; c1 = 0; c3 = 0; false = 0; rows = []
            for d in range(1, 29 - k):
                if (k, d, 0) not in SH: continue
                actual = float(Ne[d + k] / Ne[d]); tr += 1; truth += actual > 1
                # shell masses (shell r = freerun capped at k)
                pr = {r: float(occ[(tn, 'rho', d)][r] - (occ[(tn, 'rho', d)][r + 1] if r < k else 0)) for r in range(0, k + 1)}
                pr2 = {r: float(occ[(tn, 'rho2', d)][r] - (occ[(tn, 'rho2', d)][r + 1] if r < k else 0)) for r in range(0, k + 1)}
                num1 = sum(pr[r] * SH[(k, d, r)]['mn'][i1] for r in range(k + 1) if SH[(k, d, r)]['n'])
                den = sum(pr2[r] * SH[(k, d, r)]['mx'][i2] for r in range(k + 1) if SH[(k, d, r)]['n'])
                num = num1
                if k <= 5:
                    mu = sum(SH[(k, d, r)]['sm'][i1] for r in range(k + 1)) / (1 << (3*k - 1))
                    mx = max(SH[(k, d, r)]['mx'][i1] for r in range(k + 1) if SH[(k, d, r)]['n']); mn = min(SH[(k, d, r)]['mn'][i1] for r in range(k + 1) if SH[(k, d, r)]['n'])
                    T = tv(d, k, i1); num2 = mu - T * (mx - mn); num = max(num1, num2)
                else: T = None; num2 = None
                ok1 = num1 * num1 / den > 1 + SAFE; ok3 = num * num / den > 1 + SAFE
                c1 += ok1; c3 += ok3; false += ok3 and not actual > 1
                rows.append(dict(d=d, actual=actual, b1=num1 * num1 / den, b3=num * num / den, tv=T, den=den))
            cert[(tn, k)] = dict(tr=tr, truth=truth, c1=c1, c3=c3, false=false, rows=rows)
            p(L1, f'{M} rho={tn} k={k}: transitions {tr}; actual N_eff(d+k)/N_eff(d) > 1 on {truth}; certified by shell/shell {c1}, by best of (TV, shell)/shell {c3}; false certifications {false}')
    out[M]['cert'] = {f'{a}|{b}': v for (a, b), v in cert.items()}
    # shell tables (all phases) for the report
    for k in range(1, 8):
        rowsA = []
        for r in range(k + 1):
            s = SH.get((k, 'A', r))
            if s and s['n']: rowsA.append((r, s['n'], s['mx'][1], s['sm'][1] / s['n'], s['mx'][3], s['sm'][3] / s['n']))
        out[M].setdefault('shellA', {})[str(k)] = rowsA
    # ---------------- E2 ----------------
    e2 = {}
    for b in BAD:
        e2.setdefault((b['k'], b['q']), []).append(b)
    for (k, q), lst in sorted(e2.items()):
        n = 1 << (3*k - 1)
        fr = [x['bad'] / n for x in lst]
        # concentration: share of the bad set inside F_r for r = 1..k vs uniform share of F_r
        shF = [sum(sum(x['sh'][r:]) for x in lst) / max(1, sum(x['bad'] for x in lst)) for r in range(k + 1)]
        unif = [Fr(2**(r - 1) if r >= 1 else 2**(3*r), 2**(3*r - 1)) if r >= 1 else 1 for r in range(k + 1)]
        p(L2, f'{M} rho={"1/2" if q == 0 else "4/7"} k={k}: |B_k|/2^(3k-1) over {len(lst)} phases: min {min(fr):.5f} max {max(fr):.5f}; '
              f'share of B_k inside F_r, r=1..{k}: ' + ' '.join(f'{shF[r]:.3f}' for r in range(1, k + 1)) + ' | uniform density of F_r (4^-r): ' + ' '.join(f'{float(Fr(1, 4**r)):.3g}' for r in range(1, k + 1)))
        out[M].setdefault('E2', {})[f'{k}|{q}'] = dict(frac=fr, shareF=shF)
    # ---------------- argmax anatomy ----------------
    for q in (0, 1):
        for row in [x for x in Q if x['q'] == q]:
            d = row['d']
            p(L0, f'{M} rho={"1/2" if q == 0 else "4/7"} d={d:2d}: max Q_8(v;12) = {row["qmax"]:.4f} (mean {row["qmean"]:.4f}); argmax freerun r(v) = {row["r"]}, best child {row["rc"]}, best grandchild {row["rg"]}; '
                     f'node share with r >= {max(row["r"], 1)}: {base[d][max(row["r"], 1)]:.3g}, with r >= {max(row["rg"],1)}: {base[min(d+2,28)][max(row["rg"],1)]:.3g}')
    out[M]['argmax'] = Q
json.dump(out, open(os.path.join(RAW, 'ana.json'), 'w'), indent=0, default=str)
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(L0) + '\n')
open(os.path.join(RAW, 'E1.txt'), 'w').write('\n'.join(L1) + '\n')
open(os.path.join(RAW, 'E2.txt'), 'w').write('\n'.join(L2) + '\n')
