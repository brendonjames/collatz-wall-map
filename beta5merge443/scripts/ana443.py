# Build 443 E1 analysis: beta_p(t) = U(t)/U(t-1), per-step merge rate mu(t) = collisions(t) / (2 U(t-1)),
# its decay ratio, the predicted decay 2^-(1 - H(x*)) with H(x*) = x* log2 p (the load-1 slot), and the extrapolated limit of U/2^t.
# usage: ana443.py OUT
import sys, math, re
sys.dont_write_bytecode = True
OUT = sys.argv[1]
out = []
def say(s): out.append(s); print(s, flush=True)
R = '/mnt/project-files/beta5merge443/raw'
def H(x): return -x * math.log2(x) - (1 - x) * math.log2(1 - x)
for p in (5, 7):
    U = {0: 1}; C = {}
    import os
    for line in open(f'{R}/E1_U{p}.txt').readlines() + (open(f'{R}/E1_U{p}_t32.txt').readlines() if os.path.exists(f'{R}/E1_U{p}_t32.txt') else []):
        m = re.match(r't (\d+) U (\d+) collisions (\d+)', line)
        if m: U[int(m.group(1))] = int(m.group(2)); C[int(m.group(1))] = int(m.group(3))
    old = {}
    for line in open(f'/mnt/project-files/adjmerge402/raw/U_p{p}.txt'):
        m = re.match(r't (\d+) U (\d+)', line)
        if m: old[int(m.group(1))] = int(m.group(2))
    agree = all(U[t] == old[t] for t in old)
    T = max(U)
    say(f'p = {p}: exact U_p(t) to t = {T}; agrees with 402 on every t <= {max(old)}: {agree}')
    lo, hi = 1e-9, 0.5
    for _ in range(200):
        mid = (lo + hi) / 2
        if H(mid) > mid * math.log2(p): lo = mid
        else: hi = mid
    xs = lo; pred = 2 ** -(1 - H(xs))
    say(f'   load-1 slot: H(x*) = x* log2 p at x* = {xs:.5f} (< 1/2, so the range never binds the bulk); predicted per-step decay of the merge rate ~ 2^-(1 - H(x*)) = {pred:.5f} (times a slowly varying factor)')
    say('   t | U(t) | merged fraction 1 - U/2^t | beta(t) = U(t)/U(t-1) | mu(t) = merges/(2U(t-1)) | mu(t)/mu(t-1)')
    mus = {}
    for t in range(max(2, T - 12), T + 1):
        mu = C[t] / (2 * U[t - 1]); mus[t] = mu
        r = mus[t] / mus[t - 1] if t - 1 in mus else float('nan')
        say(f'   {t} | {U[t]} | {1 - U[t] / 2 ** t:.6f} | {U[t] / U[t - 1]:.6f} | {mu:.6f} | {r:.4f}')
    rs = [mus[t] / mus[t - 1] for t in range(T - 4, T + 1)]
    rr = sum(rs) / len(rs)
    tail = mus[T] * rr / (1 - rr)
    lim = U[T] / 2 ** T * math.exp(-tail)
    say(f'   measured decay ratio of mu over the last 5 steps: {rr:.4f} (prediction {pred:.4f})')
    say(f'   if mu keeps decaying at that ratio: remaining merges sum to {tail:.4f}, so U/2^t -> about {lim:.4f} > 0 and beta(t) -> 2; beta(t) = 2(1 - mu(t)) climbs as 2 - {2 * mus[T]:.5f} x {rr:.4f}^(t - {T})')
open(OUT, 'w').write('\n'.join(out) + '\n')
