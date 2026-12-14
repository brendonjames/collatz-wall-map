"""sigreal375.py: the per-step width variance measured along real tube runs.
H_t = post-cut width after step t-1 = (stretched width at step t)/lambda.  Under the renewal picture H is a martingale and
Var(H_{t+1} - H_t | past) ~ sigma^2 H_t, so sigma^2_real = sum (dH)^2 / sum H.  Then C_real-variance = 2 (1/p) / sigma^2_real.
Inputs: exact hex STEPS files of windowtube375 (W in 2^-128 units, stretched) or 346's float STEPS (t n W, W already post-cut)."""
import sys, gzip
def run(fn, p, q, kind, t0=1000):
    lam = p / q; H = []
    op = gzip.open if fn.endswith('.gz') else open
    for ln in op(fn, 'rt'):
        f = ln.split()
        if len(f) < 3 or f[2] == '-': continue
        t = int(f[0])
        if kind == 'hex': H.append((t, int(f[2], 16) / 2**128 / lam))
        else: H.append((t, float(f[2])))
    H = [h for t, h in H if t >= t0]
    num = sum((b - a)**2 for a, b in zip(H, H[1:])); den = sum(H[:-1]); drift = sum(b - a for a, b in zip(H, H[1:])) / den
    s2 = num / den
    print('%s: steps %d (t >= %d), mean H %.2f, drift per unit H per step %+.2e, sigma^2_real = %.6f, 2(1/p)/sigma^2 = %.2f' % (fn.split('/')[-1], len(H), t0, den / len(H), drift, s2, 2 / p / s2))
if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
