"""Build 461 P0: the gap-deficit theorem, checked.
  theta = log_2 3, delta_j = |q_j theta - p_j|.  For N = r q_k + q_(k-1) + s (1 <= r <= a_(k+1), 0 <= s < q_k) the largest circular gap of
  {frac(b theta): 0 <= b < N} is g = delta_(k-1) - (r-1) delta_k (442, PROVED).  THEOREM: N g < r + 2 <= a_(k+1) + 2.
  COROLLARY: phi(g) = -log2(1 - 2^-g) > log2 N - log2(r + 2) - log2 ln 2  >=  log2 m - log2(a_(k+1) + 2) - 0.136   (N >= m / log2 3).
  Checks: (1) cross identity; (2) gap formula by brute force (sorting) for every N <= 3000 and spot N up to 10^6;
          (3) N g < r + 2 via the formula for every N <= NMAX; (4) the corollary vs 442's certified constants.
  usage: p0_461.py OUT NMAX"""
import sys, math, json
sys.dont_write_bytecode = True
import mpmath, numpy as np
mpmath.mp.dps = 120
o = open(sys.argv[1], 'w'); NMAX = int(sys.argv[2])
def w(x=''): o.write(x + '\n'); print(x, flush=True)
A = json.load(open('/mnt/project-files/logoracle460/raw/E1_cf26000.json'))['A'][:120]
th = mpmath.log(3) / mpmath.log(2)
P = [A[0], A[0] * A[1] + 1]; Q = [1, A[1]]
for a in A[2:]: P.append(a * P[-1] + P[-2]); Q.append(a * Q[-1] + Q[-2])
dl = [abs(Q[j] * th - P[j]) for j in range(len(Q))]
cross = max(abs(Q[j + 1] * dl[j] + Q[j] * dl[j + 1] - 1) for j in range(80))
w(f'== (1) cross identity q_(k+1) delta_k + q_k delta_(k+1) = 1: max error over k < 80: {float(cross):.1e}')
def decomp(N):  # k >= 1 with q_k + q_(k-1) <= N < q_(k+1) + q_k ; r = floor((N - q_(k-1))/q_k)
    k = 1
    while Q[k + 1] + Q[k] <= N: k += 1
    r = (N - Q[k - 1]) // Q[k]; return k, r
def gform(N):
    k, r = decomp(N); return dl[k - 1] - (r - 1) * dl[k], k, r
thf = float(th)
def gbrute(N):
    x = np.sort(np.mod(np.arange(N) * thf, 1.0)); d = np.diff(np.concatenate([x, [x[0] + 1]])); return d.max()
bad = 0
for N in range(3, 3001):
    g, k, r = gform(N)
    if abs(gbrute(N) - float(g)) > 1e-9: bad += 1
spots = [10 ** 4, 31415, 10 ** 5, 271828, 5 * 10 ** 5, 10 ** 6]
bad2 = sum(1 for N in spots if abs(gbrute(N) - float(gform(N)[0])) > 1e-9)
w(f'== (2) gap formula vs brute-force sorting: N = 3..3000: {bad} mismatches; spot N {spots}: {bad2} mismatches')
# (3) theorem on every N <= NMAX, grouped by (k, r): N g is increasing in s, so check the worst s = q_k - 1 (and the actual max N in range)
worst = 0; viol = 0; ncells = 0; tight = []
k = 1
while Q[k] + Q[k - 1] <= NMAX:
    for r in range(1, A[k + 1] + 1):
        Nlo = r * Q[k] + Q[k - 1]
        if Nlo > NMAX: break
        Nhi = min(NMAX, Nlo + Q[k] - 1); g = dl[k - 1] - (r - 1) * dl[k]
        val = float(Nhi * g); ncells += 1
        if val >= r + 2: viol += 1
        ratio = val / (r + 2); worst = max(worst, ratio)
        if r == A[k + 1] and Q[k] > 1: tight.append((k, A[k + 1], r, round(val, 4)))
    k += 1
w(f'== (3) N g < r + 2 for every N <= {NMAX}: {ncells} (k, r) cells, {viol} violations, max N g / (r + 2) = {worst:.4f}')
w('   at r = a_(k+1) (the deepest cell of each convergent): ' + ', '.join(f'a={a}: Ng<{v}' for _, a, _, v in tight[:14]))
# beyond NMAX: the same check over all (k, r) with q_k up to 10^100 (each cell's sup is at s = q_k - 1)
viol3 = 0; worst3 = 0
for k in range(1, 110):
    for r in (1, 2, max(1, A[k + 1] // 2), A[k + 1]):
        if r > A[k + 1]: continue
        g = dl[k - 1] - (r - 1) * dl[k]; val = (r * Q[k] + Q[k - 1] + Q[k] - 1) * g
        worst3 = max(worst3, float(val / (r + 2))); viol3 += float(val) >= r + 2
w(f'   cells with k < 110 (q up to 10^{float(mpmath.log10(Q[110])):.0f}), r in {{1, 2, a/2, a}}: {viol3} violations, max N g/(r+2) = {worst3:.4f}')
# (4) the corollary vs 442's table
w('== (4) corollary phi >= log2 m - log2(a_(k+1) + 2) - 0.136, compared with 442\'s certified inf phi/log2 m:')
for lm, a_loc, ref in ((13.56, 23, 0.7842), (20, 55, 0.8238), (64, 55, 0.9497), (128, 964, 0.9793), (512, 2436, 0.9834)):
    bound = (lm - math.log2(a_loc + 2) - 0.136) / lm
    w(f'   log2 m = {lm:6.2f}, local quotient {a_loc:5d}: closed-form floor / log2 m >= {bound:.4f}   (442 certified: {ref})')
w('   unconditional range: 460 certified a_n <= 59,599 for n <= 25,384, i.e. q up to about 10^13000, so for every m up to ~10^13000 bits:')
w(f'   phi >= log2 m - {math.log2(59601) + 0.136:.2f}  (and the local quotient replaces 59,599 wherever smaller).')
o.close()
