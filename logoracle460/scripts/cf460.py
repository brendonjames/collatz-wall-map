"""Build 460 E1/P0: certified continued fraction of log_2 3 and the factoring-free kappa = 1 oracle ratio on {2,3} triples.
  theta = log_2 3 computed with mpmath at D + 40 digits, twice (D and D + 500); X = floor(theta 10^D) so theta in [X/10^D, (X+1)/10^D]
  (both runs agree on X); partial quotients are kept only while the CFs of BOTH interval ends agree (certified prefix).
  Exact sign check 2^p vs 3^q for every convergent with q <= QEX (big integers).
  For each convergent p/q (and each intermediate fraction (p_(k-1) + r p_k)/(q_(k-1) + r q_k), 1 <= r < a_(k+1)):
     g = |p - q theta| (bits),  C = max(2^p, 3^q),  B = C (1 - 2^-g),  Q_free = C / (6 B ln(6B)) = 1 / ((1 - 2^-g) 6 ln(6B)),
     ln(6B) = ln 6 + max(p, q theta) ln 2 + ln(1 - 2^-g).   side: '2L>3U' if p > q theta (positive-cycle side), else '3U>2L'.
  usage: cf460.py D OUTPREFIX"""
import sys, json, math, time
sys.dont_write_bytecode = True
import mpmath
D = int(sys.argv[1]); OUT = sys.argv[2]
def theta_digits(d):
    mpmath.mp.dps = d + 40; x = mpmath.log(3) / mpmath.log(2); return int(mpmath.floor(x * mpmath.mpf(10) ** d))
t0 = time.time()
X = theta_digits(D); X2 = theta_digits(D + 500) // 10 ** 500
assert X == X2, 'precision runs disagree'
def cf(n, d, kmax=10 ** 9):
    out = []
    while d and len(out) < kmax: a, r = divmod(n, d); out.append(a); n, d = d, r
    return out
lo = cf(X, 10 ** D); hi = cf(X + 1, 10 ** D)
A = []
for a, b in zip(lo, hi):
    if a != b: break
    A.append(a)
A = A[:-1]                      # the last agreeing quotient may still be a truncation artefact: drop it
print(f'certified partial quotients: {len(A)}  ({time.time() - t0:.1f} s)', flush=True)
# convergents
P = [A[0], A[0] * A[1] + 1]; Q = [1, A[1]]
for a in A[2:]: P.append(a * P[-1] + P[-2]); Q.append(a * Q[-1] + Q[-2])
mpmath.mp.dps = D + 40; th = mpmath.log(3) / mpmath.log(2)
# exact sign checks for small q
QEX = 20000; nex = 0; bad = 0
for k in range(len(P)):
    if Q[k] > QEX: break
    s = (2 ** P[k] > 3 ** Q[k]); nex += 1; bad += (s != (k % 2 == 1))
print(f'exact sign check (q <= {QEX}): {nex} convergents, {bad} off the alternating pattern', flush=True)
LN2 = math.log(2); LN6 = math.log(6); TH = math.log2(3)
def qfree(p, g, above):  # g low-precision mpf > 0; above: p > q theta (then C = 2^p), else C = 3^q = 2^(p + g)
    one = -mpmath.expm1(-g * LN2)                       # 1 - 2^-g, accurate for tiny g
    ln6B = LN6 + (mpmath.mpf(p) + (0 if above else g)) * LN2 + mpmath.log(one)
    return float(1 / (one * 6 * ln6B))
recs = []; inter_best = {'2L>3U': (0, None), '3U>2L': (0, None)}
delta_hi = [P[k] - Q[k] * th for k in range(len(P))]
mpmath.mp.dps = 30
delta = [abs(mpmath.mpf(d)) for d in delta_hi]
above = [d > 0 for d in delta_hi]
del delta_hi
for k in range(len(P) - 1):
    p, q = P[k], Q[k]; g = delta[k]; side = '2L>3U' if k % 2 == 1 else '3U>2L'
    qf = qfree(p, g, above[k])
    alpha = float(1 / (mpmath.mpf(q) * g) - mpmath.mpf(Q[k - 1]) / mpmath.mpf(q)) if k >= 1 else float(1 / g)
    recs.append(dict(k=k, a_next=A[k + 1], alpha_next=alpha, logq10=float(mpmath.log10(mpmath.mpf(q))), side=side, Qfree=qf,
                     pred=(alpha + (float(mpmath.mpf(Q[k - 1]) / mpmath.mpf(q)) if k >= 1 else 0)) / (6 * LN2 * math.log(3))))
    # intermediates between convergent k-1 and k+1 (same side as k-1): r = 1 .. a_(k+1) - 1
    if k >= 1 and A[k + 1] > 1:
        side_m = '2L>3U' if (k - 1) % 2 == 1 else '3U>2L'
        dk = delta[k]; dk1 = delta[k + 1]; a = A[k + 1]
        for r in range(1, a):
            U = Q[k - 1] + r * Q[k]; L = P[k - 1] + r * P[k]; gr = (a - r) * dk + dk1
            v = qfree(L, gr, above[k - 1])
            if v > inter_best[side_m][0]: inter_best[side_m] = (v, dict(k=k, r=r, a=a, logq10=float(mpmath.log10(mpmath.mpf(U))), Ug=float(mpmath.mpf(U) * gr)))
    if k % 2000 == 0: print(k, round(time.time() - t0), flush=True)
json.dump(dict(D=D, A=A, recs=recs, inter_best=inter_best, exact_checked=nex, exact_bad=bad), open(OUT + '.json', 'w'))
print('done', round(time.time() - t0), flush=True)
