#!/usr/bin/env python3
"""e1_393.py -- E1: the kick sequence k_t along the deep phantoms and pooled fresh phantoms.
For each orbit: exact n_t, s_t; z'_t = q n_t + c(s_t); k_t exact; D_t (float, Build 361 definition, tail margin);
checks D_(t+1) = (p/q) D_t + k_t; k = 0 frequency and run lengths; the full unconstrained integer relay of z'_t for every t
compared with 1 + (k = 0 run from t); the 20 smallest |D_t|; P(k_t = 0 | |D_t| small); 2-adic reading k = 0 <=> n_t mod 4.
usage: e1_393.py OUTDIR"""
import sys, random, math, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/nineadic393/scripts')
from fractions import Fraction as F
from lib393 import SYSD, relay, Tube, exact_orbit, kicks, defects_f

o = open(sys.argv[1] + '/E1_kicks.txt', 'w')
def w(x=''): o.write(x + '\n'); print(x, flush=True)
MARGIN = 200

def analyse(tag, name, ns, ss, fr, margin=MARGIN, detail=True):
    S = SYSD[name]; p, q = S['p'], S['q']; rr = p / q
    zp, ks = kicks(name, ns, ss)
    D = defects_f(name, ss, fr, margin); T = len(D)
    err = max(abs(D[t + 1] - rr * D[t] - ks[t]) for t in range(T - 1))
    hist = {k: ks.count(k) for k in sorted(set(ks))}
    # runs of zeros
    run = [0] * (len(ks) + 1)
    for t in range(len(ks) - 1, -1, -1): run[t] = run[t + 1] + 1 if ks[t] == 0 else 0
    runs = []; t = 0
    while t < len(ks):
        if ks[t] == 0: runs.append(run[t]); t += run[t]
        else: t += 1
    # relay of every z'_t vs 1 + run[t] (only where the run ends before the certified end)
    mism = 0; checked = 0
    for t in range(len(ks)):
        if t + run[t] >= len(ks): continue
        L = len(relay(name, zp[t], cap=10 ** 4)[0]); checked += 1
        if L != 1 + run[t]: mism += 1
    w(f'-- {tag}: {len(ns)} certified steps, {len(ks)} kicks, D on {T} steps')
    w(f'   max |D_(t+1) - (p/q) D_t - k_t| = {err:.2e} (float tail error)')
    w(f'   kick histogram: {hist};  P(k = 0) = {hist.get(0, 0) / len(ks):.4f}')
    rh = {}
    for r_ in runs: rh[r_] = rh.get(r_, 0) + 1
    w(f'   zero-runs: {len(runs)} runs, length histogram {dict(sorted(rh.items()))}; longest {max(runs) if runs else 0}')
    w(f'   unconstrained relay length of z\'_t == 1 + (zero-run from t): {checked - mism} of {checked} steps (mismatches {mism})')
    # 2-adic reading
    pred = [(ns[t] % 4 == 0 and ss[t] < 0) or (ns[t] % 4 == 3 and ss[t] > 0) if name == 'B32' else
            ((ns[t] % 2 == 0 and ss[t] < 0) or (ns[t] % 2 == 1 and ss[t] > 0)) for t in range(len(ks))]
    w(f'   k_t = 0 <=> {"(n_t = 0 mod 4 on L) or (n_t = 3 mod 4 on l)" if name == "B32" else "(n_t even on L) or (n_t odd on l)"}: '
      f'{sum(pr == (k == 0) for pr, k in zip(pred, ks))} of {len(ks)}')
    # conditional on small |D|
    for thr in (1.0, 0.25, 0.05):
        idx = [t for t in range(T - 1) if abs(D[t]) < thr]
        if idx: w(f'   P(k_t = 0 | |D_t| < {thr}) = {sum(ks[t] == 0 for t in idx) / len(idx):.4f} over {len(idx)} steps')
    if detail:
        best = sorted(range(T - 1), key=lambda t: abs(D[t]))[:20]
        w(f'   20 smallest |D_t|:  t, D_t, (8/9)-depth log(4/|D|)/log(p/q), k_t..k_(t+4), relay length of z\'_t (bits)')
        for t in best:
            L = len(relay(name, zp[t], cap=10 ** 4)[0])
            dep = math.log(4 / abs(D[t])) / math.log(rr) if name == 'B32' else math.log(2 / abs(D[t])) / math.log(rr)
            w(f'     t = {t:6d}  D = {D[t]:+.3e}  ceiling-depth {dep:6.1f}  kicks {ks[t:t + 5]}  relay {L} steps  ({zp[t].bit_length()} bits)')
    return ks, D, runs

t0 = time.time()
s3 = open('/mnt/project-files/windowtube330/raw/E1_xi3_digits.txt').read().split('\n')[1].strip()[:1200]
pts = [('xi*** [122224,122225]', 'B32', s3), ('xi** [4171,4172]', 'B32', '4171.538312721420161872916201869507990457'),
       ('xi_B5* [108252,108253]', 'B5', '108252.642333682934135227927238155186822053825321102429383616707194')]
allk = {'B32': [], 'B5': []}
for tag, name, s in pts:
    ip, fp = s.split('.'); P = int(ip + fp); Q = 10 ** len(fp)
    ns, ss, fr = exact_orbit(name, P, Q, 10 ** 6, err=F(1, Q))
    mg = MARGIN if len(ns) > 2000 else 60
    ks, D, runs = analyse(tag, name, ns, ss, fr, margin=mg)
    w(f'   ({time.time() - t0:.0f} s)')

def pooled(name, cells, H, margin):
    S = SYSD[name]; q = S['q']; NS = []; SS = []; FR = []
    for c in cells:
        T = Tube(name, F(c, q), F(c + 1, q))
        if T.run(H) is not None: continue
        for a, b, it, ln in T.P[:: max(1, len(T.P) // 3)][:3]:
            xi = q * F(a + b, 2 * T.den) * S['r'] ** T.t
            ns, ss, fr = exact_orbit(name, xi.numerator, xi.denominator, T.t + 1)
            NS.append(ns); SS.append(ss); FR.append(fr)
    return NS, SS, FR

rnd = random.Random(393)
for name, cells, H in (('B32', [rnd.randrange(6, 5000) for _ in range(120)], 260), ('B5', [rnd.randrange(4, 5000) for _ in range(250)], 260)):
    NS, SS, FR = pooled(name, cells, H, 60)
    tk = {}; z = 0; n = 0; cond = [0, 0]; runs = []; mism = 0; chk = 0
    for ns, ss, fr in zip(NS, SS, FR):
        zp, ks = kicks(name, ns, ss); D = defects_f(name, ss, fr, 60)
        ks = ks[:len(D) - 1]
        for k in ks: tk[k] = tk.get(k, 0) + 1
        for t in range(len(ks)):
            if abs(D[t]) < 0.25: cond[0] += 1; cond[1] += ks[t] == 0
        t = 0
        while t < len(ks):
            if ks[t] == 0:
                r_ = 0
                while t + r_ < len(ks) and ks[t + r_] == 0: r_ += 1
                if t + r_ < len(ks):
                    runs.append(r_); chk += 1
                    if len(relay(name, zp[t], cap=10 ** 4)[0]) != 1 + r_: mism += 1
                t += r_
            else: t += 1
    N = sum(tk.values()); rh = {}
    for r_ in runs: rh[r_] = rh.get(r_, 0) + 1
    w(f'-- pooled fresh {name} phantoms: {len(NS)} survivor orbits from {len(cells)} cells, H = {H}; {N} kicks')
    w(f'   kick histogram {dict(sorted(tk.items()))};  P(k = 0) = {tk.get(0, 0) / N:.4f};  P(k = 0 | |D| < 0.25) = {cond[1] / max(1, cond[0]):.4f} ({cond[0]} steps)')
    w(f'   zero-run histogram {dict(sorted(rh.items()))};  relay of z\' at run starts == 1 + run: {chk - mism} of {chk}')
w(f'({time.time() - t0:.0f} s)')
o.close()
