# Build 512 E1: two-level / profile-indexed denominator certificates for N_eff(d+k)/N_eff(d) > 1, k = 1..4, on the depth-30 tree.
# N_eff(d+k)/N_eff(d) = (E_(nu_d^rho)[M_k(rho)])^2 / E_(nu_d^(rho^2))[M_k(rho^2)]   (Build 509's exact identity; nu = tilted landing law mod 2^(3k-1)).
# A certificate may only use the occupancy of each cell of a partition of Z/2^(3k-1) (plus the landing TV on the numerator):
#   num >= max( sum_B nu^rho(B) min_B M_k(rho),  mu_k - TV(nu^rho, uniform) (max M_k - min M_k) ),   den <= sum_B nu^(rho^2)(B) max_B M_k(rho^2).
# Partitions:  shell  = free run of u (capped at k): Build 509's 6 coarse shells
#              two    = (free run of u, free runs of its two children): the two-level shell tuple
#              q8/q32 = 8 / 32 equal-count buckets of the exact profile value M_k(u; rho^2) (a profile-indexed partition)
# Landing counts are exact integers from tree512; the weighted sums are doubles; certified iff num_lb^2 > den_ub (1 + 1e-9).
# usage: python3 -I -B scripts/e1_512.py TREEDIR -> raw/E1.txt, raw/E1.json
import os, sys, json, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
TD = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
MAXD, RC, SM, UB = 30, 40, 96, 11; DMAX = 28           # transitions d -> d+k with d + k <= 28 (Build 509's range), d >= 1
OUT = []; J = {}
def P(*a):
    s = ' '.join(str(x) for x in a); OUT.append(s); print(s, flush=True)
M64 = (1 << 64) - 1
STEP = {'B32': (9, 5, 9), 'B32P': (9, 5, -7), 'B52': (25, 5, 1)}
def mk_step(m):
    a, e3, e7 = STEP[m]
    return lambda y: ((a*y + (e3 if y & 7 == 3 else e7)) & M64) >> 3
def fr(step, u, cap):
    k = 0
    while k < cap and u & 3 == 3: u = step(u); k += 1
    return k
def tables(m, k, h):
    """exact subtree polynomials M_k(u)(x) for every u mod 2^(3k-1) at phase h; plus partition keys"""
    st = mk_step(m); PP = STEP[m][0]; memo = {}
    def sub(u, h, kk):
        if kk == 0: return np.array([1.0])
        msk = (1 << (3*kk - 1)) - 1; u &= msk; h &= msk; key = (u, h, kk)
        if key in memo: return memo[key]
        c = (3 - (u & 3)) & 3; out = np.zeros(3*kk + 1)
        for t in (c, c + 4):
            ch = sub(st((u + t*h) & msk), h*PP, kk - 1); pc = bin(t).count('1'); out[pc:pc + len(ch)] += ch
        memo[key] = out; return out
    n = 1 << (3*k - 1); polys = [sub(u, h, k) for u in range(n)]
    msk = n - 1; shell = []; two = []
    for u in range(n):
        r0 = fr(st, u, k); shell.append(r0)
        c = (3 - (u & 3)) & 3; kids = tuple(min(fr(st, st((u + t*h) & msk) & ((1 << max(1, 3*k - 4)) - 1), k - 1), k - 1) if k > 1 else 0 for t in (c, c + 4))
        two.append((r0,) + kids)
    return polys, shell, two
def evalp(polys, w): return np.array([np.polyval(p[::-1], w) for p in polys])
RES = {}
for m in ('B32', 'B52', 'B32P'):
    a = np.fromfile(os.path.join(TD, f'tree_{m}.bin'), dtype=np.uint64)
    n1 = (MAXD + 1) * (RC + 1) * SM; W = a[2*n1:].reshape(MAXD + 1, 1 << UB, SM).astype(np.float64)
    cnt = a[:n1].reshape(MAXD + 1, RC + 1, SM).sum(axis=1).astype(np.float64)
    PP = STEP[m][0]
    for rho in (0.5, 4/7):
        Zr = [np.polyval(cnt[d][::-1], rho) for d in range(MAXD + 1)]; Zr2 = [np.polyval(cnt[d][::-1], rho*rho) for d in range(MAXD + 1)]
        Neff = [Zr[d]**2 / Zr2[d] for d in range(MAXD + 1)]
        wr = rho ** np.arange(SM); wr2 = (rho*rho) ** np.arange(SM)
        for k in (1, 2, 3, 4):
            n = 1 << (3*k - 1); mu = ((1 + rho)**3 / 4)**k
            stat = {p: [0, 0, 0] for p in ('shell', 'two', 'q8', 'q32')}; true_grow = 0; ntr = 0; idbad = 0; deep_ghost = {p: 0 for p in stat}; false = {p: 0 for p in stat}
            for d in range(1, DMAX - k + 1):
                h = pow(PP, d, n); polys, shell, two = tables(m, k, h)
                Mr = evalp(polys, rho); Mr2 = evalp(polys, rho*rho)
                lr = (W[d] @ wr).reshape(-1, n).sum(axis=0); lr2 = (W[d] @ wr2).reshape(-1, n).sum(axis=0)
                nu = lr / lr.sum(); nu2 = lr2 / lr2.sum()
                num = float(nu @ Mr); den = float(nu2 @ Mr2); ratio = num*num/den
                truth = Neff[d + k] / Neff[d]; idbad += abs(ratio / truth - 1) > 1e-9
                ntr += 1; true_grow += truth > 1
                tv = 0.5 * float(np.abs(nu - 1.0/n).sum()); num_tv = mu - tv * (Mr.max() - Mr.min())
                order = np.argsort(Mr2, kind='stable'); q = np.empty(n, dtype=np.int64); q[order] = np.arange(n) * 32 // n
                q8 = np.empty(n, dtype=np.int64); q8[order] = np.arange(n) * 8 // n
                parts = {'shell': shell, 'two': [hash(t) for t in two], 'q8': list(q8), 'q32': list(q)}
                for pn, key in parts.items():
                    key = np.array(key); ks = np.unique(key)
                    nlb = 0.0; dub = 0.0
                    for b in ks:
                        sel = key == b; nlb += nu[sel].sum() * Mr[sel].min(); dub += nu2[sel].sum() * Mr2[sel].max()
                    nlb = max(nlb, num_tv)
                    cert = nlb > 0 and nlb*nlb > dub * (1 + 1e-9)
                    stat[pn][0] += int(bool(cert)); stat[pn][1] = len(ks) if len(ks) > stat[pn][1] else stat[pn][1]
                    if cert and truth <= 1: false[pn] += 1
                    if cert and m == 'B32P' and d >= 6: deep_ghost[pn] += 1
            RES[(m, rho, k)] = dict(n=ntr, grow=int(true_grow), cert={p: stat[p][0] for p in stat}, cells={p: stat[p][1] for p in stat}, false=false, deep_ghost=deep_ghost, idbad=int(idbad))
            r = RES[(m, rho, k)]
            P(f'{m:5s} rho {rho:.4f} k {k}: transitions {ntr}, truly growing {true_grow};  certified  shell {r["cert"]["shell"]:2d}  two-level {r["cert"]["two"]:2d} '
              f'(cells {r["cells"]["two"]:3d})  q8 {r["cert"]["q8"]:2d}  q32 {r["cert"]["q32"]:2d};  false certs {sum(false.values())};  identity mismatches {idbad}' +
              (f';  deep (d >= 6) ghost certs shell/two/q8/q32 = {deep_ghost["shell"]}/{deep_ghost["two"]}/{deep_ghost["q8"]}/{deep_ghost["q32"]}' if m == 'B32P' else ''))
J = {f'{m}|{rho:.4f}|{k}': v for (m, rho, k), v in RES.items()}
open(os.path.join(RAW, 'E1.txt'), 'w').write('\n'.join(OUT) + '\n'); json.dump(J, open(os.path.join(RAW, 'E1.json'), 'w'), indent=1)
