"""Build 403 E1.C: what the ridge bases actually see.  (1) realized 8-trit fibers F_8(theta_a; mu_a) on d >= 8 bases of
random beta in the 256 classes, vs the ridge cap; (2) mass share of d >= 8 bases at the best beta of the ell >= 8 classes (exact V_m)."""
import sys, os, random, math, json
sys.path.insert(0, os.path.dirname(__file__))
from lib403 import *
R = '/mnt/project-files/thetaridge403/raw/'
out = open(R + 'E1_real.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
random.seed(4031)
T8R = 11940.9354718952   # rigorous ridge cap at n = 8, N = 256 (raw/E1_depth_exact.txt)
cls = [b for b in range(1, 3**8) if b % 3 and inC(rho(b, 8), 8)]
D8 = Dset(8).astype(object)
def F8(x, j, mu):
    m = j + 8; vals = []
    num = np.array([(x - 3**j * mu * int(A)) % (2 * 3**m) for A in D8], dtype=object)
    p = np.ones(len(D8))
    for t in range(1, 9):
        P = 3**(j + t); p *= np.abs(2 * np.cos(np.pi * np.array([int(v % (2 * P)) for v in num], dtype=float) / P))
    return float(p.sum())
res = {}
for j in range(8, 14):
    m = j + 8; M = 3**m; best = 0; bestinfo = None; byd = {}
    for _ in range(120 if j < 12 else 50):
        b = random.choice(cls); B = b + random.randrange(3**(m - 8)) * 3**8
        r8 = rho(B, 8)
        for a in Cset(j):
            a = int(a)
            if a % 3**8 != r8: continue
            d = depth(B, a, m); x = B * pow(a, -1, M) % M; mu = B * pow(a, -2, M) % M
            f = F8(x, j, mu); key = 'd>=j' if d >= j else f'd={d}'
            byd.setdefault(key, []).append(f)
            if f > best: best = f; bestinfo = (B, a, d, x / 3**j)
    say(f'j = {j} (m = {m}): realized max F_8 on d>=8 bases = {best:.2f} = {best/T8R:.4f} of the ridge cap; at d = {bestinfo[2]}, theta = {bestinfo[3]:.4f}')
    for k in sorted(byd, key=lambda s: (s != 'd>=j', s)):
        v = byd[k]; say(f'     {k:6s}: {len(v):5d} bases, max {max(v)/T8R:.4f}, mean {np.mean(v)/T8R:.4f} of the cap')
    res[j] = dict(best=best, ratio=best / T8R)
# (2) mass split at the best ell >= 8 beta, exact
say('Mass split at the argmax beta inside the 256 classes (exact V_m by discrete-log transform):')
for m in range(10, 15):
    M = 3**m; phi = 2 * 3**(m - 1)
    from lib339 import powtable
    pw = powtable(2, M, phi); dlog = np.empty(M, dtype=np.int64); dlog[pw] = np.arange(phi)
    g = Gabs(pw, m); ind = np.zeros(phi); C = Cset(m); ind[dlog[C]] = 1
    V = np.fft.irfft(np.fft.rfft(g) * np.fft.rfft(ind), phi)
    betas = pw.astype(np.int64)
    inclass = np.array([inC(rho(int(b) % 3**8, 8), 8) for b in (betas % 3**8)]) if m <= 11 else None
    if inclass is None:
        tab = {b: inC(rho(b, 8), 8) for b in range(1, 3**8) if b % 3}
        inclass = np.array([tab[int(b)] for b in betas % 3**8])
    vin = np.where(inclass, V, -1); k = int(np.argmax(vin)); B = int(pw[k])
    tot = 0; deep = 0; cnt = 0
    for a in C:
        a = int(a); val = Gabs(np.array([B * pow(a, -1, M) % M]), m)[0]; tot += val
        if depth(B, a, m) >= 8: deep += val; cnt += 1
    say(f'  m = {m}: best in-class beta = {B}, V = {tot:.2f} ({tot/V.max():.4f} of global V_m); d>=8 bases {cnt}/{len(C)} = {cnt/len(C):.5f} of the count carry {deep/tot:.5f} of the mass')
json.dump(res, open(R + 'E1_real.json', 'w'), indent=1)
