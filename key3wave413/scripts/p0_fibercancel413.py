"""Build 413 P0.  (1) Top-3-bit fiber cancellation: for u = u_low + 2^(3k-1) w, every path keeps the SAME coin sequence and
the same weight, and its landing bucket moves b -> b + P^(k-1) w mod 8.  Checked per path, every residue mod 2^(2+3k),
k = 1..6, all 29 depth phases, three machines; plus every phase h = 1 mod 4 for k <= 3; plus a negative control (shift by
2^(3k-2), one bit lower).  (2) Exact Gram of the zero-sum landing matrix: G8 = A A^T is circulant, so its eigenvectors are the
8 bucket characters and its eigenvalues are exact numbers a + b sqrt2.  Normalized singular values sigma~_j^2 = lambda_j/(N m(U)^2).
(3) Character support: bucket character j of A lives only on cyclic frequencies q = j mod 8 (float check, k <= 4)."""
import sys, json, time; sys.dont_write_bytecode = True
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, __file__.rsplit('/', 1)[0]); import lib413 as L
OUT = '/mnt/project-files/key3wave413/raw'
GRAM_ONLY = '--gram-only' in sys.argv      # reuse raw/P0_fiber.json (the fiber sweep takes about 4 minutes)
MS = ['B32', 'B52', 'B32P']; res = {'fiber': {}, 'neg': {}, 'gram': {}, 'support': {}}
log = open(f'{OUT}/P0.txt', 'a' if GRAM_ONLY else 'w')
def pr(*a):
    s = ' '.join(str(x) for x in a); print(s); log.write(s + '\n'); log.flush()
def fiber_check(m, k, h, shift_bits):
    """count (path, residue) pairs violating coin-code / weight / bucket-shift invariance for shifts 2^shift_bits * w."""
    K = 2 + 3 * k; N = 1 << K; P = L.MACH[m]; low = np.arange(1 << shift_bits, dtype=np.int64)
    us = [low + (w << shift_bits) for w in range(N >> shift_bits)]
    gens = [L.landing_paths(m, k, h, u) for u in us]; bad = 0; npairs = 0; pk = pow(P, k - 1, 8)
    for tup in zip(*gens):
        c0, b0, e0 = tup[0]
        for w, (c, b, e) in enumerate(tup):
            bad += int(np.count_nonzero((c != c0) | (e != e0) | (b != (b0 + pk * w) % 8))); npairs += len(c)
    return bad, npairs
t0 = time.time()
if GRAM_ONLY:
    res.update(json.load(open(f'{OUT}/P0_fiber.json')))
else:
  pr('== P0.1 top-3-bit fiber cancellation (violations / (path, residue) pairs) ==')
  for m in MS:
      for k in range(1, 7):
          K = 2 + 3 * k; tot_bad = tot = 0; nph = 0
          hs = sorted({L.phase(m, d, K) for d in range(29)})
          if k <= 3: hs = list(range(1, 1 << K, 4))       # every phase h = 1 mod 4
          for h in hs:
              b, n = fiber_check(m, k, h, 3 * k - 1); tot_bad += b; tot += n; nph += 1
          res['fiber'][f'{m}_k{k}'] = [tot_bad, tot, nph]
          pr(f'{m} k={k}: {tot_bad} violations / {tot} pairs over {nph} phases   ({time.time() - t0:.0f}s)')
  pr('-- negative control: shift by 2^(3k-2) (one bit lower) --')
  for m in MS:
      for k in range(1, 5):
          K = 2 + 3 * k; h = L.phase(m, 0, K)
          b, n = fiber_check(m, k, h, 3 * k - 2)
          res['neg'][f'{m}_k{k}'] = [b, n]; pr(f'{m} k={k}: {b} violations / {n} pairs')
  json.dump({'fiber': res['fiber'], 'neg': res['neg']}, open(f'{OUT}/P0_fiber.json', 'w'))
# ---------------------------------------------------------------- exact Gram via fibers
pr('\n== P0.2 exact Gram G8 = A A^T (circulant), eigenvalues a + b sqrt2, normalized sigma~ ==')
def gram(m, k, h):
    """first row g_d of the circulant G8 for the integer matrix a8 = 8 L - M (scale 8 * 2^(3k-1)); summed over u_low only (P0.1)."""
    nlow = 1 << (3 * k - 1); g = [0] * 8; CH = 1 << 16; msum = 0; m2 = 0; Ms = []
    for s in range(0, nlow, CH):
        u = np.arange(s, min(nlow, s + CH), dtype=np.int64); Lm = L.landing(m, k, h, u); M = Lm.sum(1)
        a = 8 * Lm - M[:, None]; Ms.append(M)
        for d in range(8):
            r = (a * np.roll(a, -d, axis=1)).sum(1)        # sum_b a[b] a[b+d] per column
            g[d] += sum(int(v) for v in r)                  # exact (each term < 2^62; summed as Python ints)
    M = np.concatenate(Ms)
    return g, M
def gram_direct(m, k, h):
    Lm = L.landing(m, k, h); M = Lm.sum(1); a = 8 * Lm - M[:, None]
    G = [[int(sum(int(v) for v in a[:, i] * a[:, j])) for j in range(8)] for i in range(8)]
    return G
SIG = {}
for m in MS:
    for k in range(1, 8):
        K = 2 + 3 * k; N = 1 << K; scale = (8 * (1 << (3 * k - 1))) ** 2; mu = L.mU(k)
        depths = range(29) if k <= 5 else (range(0, 29, 4) if k == 6 else (0, 13, 28))
        rows = []
        for d in depths:
            h = L.phase(m, d, K); g, M = gram(m, k, h)
            assert g[1] == g[7] and g[2] == g[6] and g[3] == g[5] and sum(g) == 0
            if k <= 4 and d in (0, 13):   # exact cross-check against the full 8 x N Gram
                G = gram_direct(m, k, h)
                assert all(G[i][j] == g[(j - i) % 8] for i in range(8) for j in range(8)), (m, k, d)
            ev = L.circ_eigs(g); den = scale * N * mu * mu      # sigma~^2 = lambda / den
            s2 = {j: (Fr(a) / den, Fr(b) / den) for j, (a, b) in ev.items() if j}
            # coefficient of variation of the column mass: ||M - m||_2 / (sqrt N m), via the 8-fold fiber (M constant on fibers)
            Mi = [int(x) for x in M]; sM = sum(Mi); sM2 = sum(x * x for x in Mi); nl = len(Mi)
            mm = Fr(sM, nl); cv2 = (Fr(sM2, nl) - mm * mm) / (mm * mm)
            assert mm == mu * (1 << (3 * k - 1)), (m, k, d, mm)
            top = max(s2.values(), key=lambda ab: float(L.qs2_hi(*ab)))
            rows.append({'depth': d, 'g': [str(x) for x in g],
                         's2': {j: [str(a), str(b)] for j, (a, b) in s2.items()},
                         's2_float': {j: float(a) + float(b) * 2 ** .5 for j, (a, b) in s2.items()},
                         's1_hi': str(L.qs2_hi(*top)), 'cv2': str(cv2), 'frob7': float(sum(float(a) + float(b) * 2 ** .5 for a, b in s2.values()) / 7)})
        SIG[f'{m}_k{k}'] = rows
        s1 = [max(r['s2_float'].values()) ** .5 for r in rows]
        fr7 = [r['frob7'] ** .5 for r in rows]
        pr(f'{m} k={k}: sigma~_1 in [{min(s1):.5f}, {max(s1):.5f}] over {len(rows)} phases;  sqrt(mean sigma~^2) in [{min(fr7):.5f}, {max(fr7):.5f}];  '
           f'CV(M) in [{min(float(Fr(r["cv2"])) for r in rows) ** .5:.4f}, {max(float(Fr(r["cv2"])) for r in rows) ** .5:.4f}]   ({time.time() - t0:.0f}s)')
        r0 = rows[0]; pr('    depth-0 phase, sigma~_j for j = 1..7:', ', '.join(f'{r0["s2_float"][j] ** .5:.5f}' for j in range(1, 8)))
res['gram'] = SIG
pr('\n-- per-k decay of sigma~_1 (worst phase) --')
for m in MS:
    w = [max(max(r['s2_float'].values()) for r in SIG[f'{m}_k{k}']) ** .5 for k in range(1, 8)]
    pr(m, 'sigma~_1 worst:', ', '.join(f'{x:.5f}' for x in w), '| ratios:', ', '.join(f'{w[i + 1] / w[i]:.4f}' for i in range(6)))
    w2 = [min(max(r['s2_float'].values()) for r in SIG[f'{m}_k{k}']) ** .5 for k in range(1, 8)]
    pr(m, 'sigma~_1 best :', ', '.join(f'{x:.5f}' for x in w2), '| ratios:', ', '.join(f'{w2[i + 1] / w2[i]:.4f}' for i in range(6)))
# ---------------------------------------------------------------- character support (float, k <= 4)
pr('\n== P0.3 character support of the bucket-character rows F_j(u) = sum_b a_u[b] e(-jb/8) ==')
for m in MS:
    for k in range(1, 5):
        K = 2 + 3 * k; N = 1 << K; h = L.phase(m, 0, K)
        Lm = L.landing(m, k, h).astype(float); a = 8 * Lm - Lm.sum(1)[:, None]
        Fj = np.fft.fft(a, axis=1)                           # Fj[u, j] = sum_b a[u,b] e(-jb/8)
        out = []
        for j in range(8):
            spec = np.fft.fft(Fj[:, j]) / N; mag = np.abs(spec); tol = 1e-9 * mag.max() if mag.max() > 0 else 1
            q = np.nonzero(mag > tol)[0]; cls = sorted(set((q % 8).tolist()))
            gap = (mag[mag > tol].min() if len(q) else 0, mag[mag <= tol].max() if (mag <= tol).any() else 0)
            out.append((j, len(q), cls, gap))
        res['support'][f'{m}_k{k}'] = [[j, n, c, [float(g[0]), float(g[1])]] for j, n, c, g in out]
        pr(f'{m} k={k} (N={N}): ' + '; '.join(f'j={j}: {n} freqs, classes {c}' for j, n, c, _ in out))
        pr('    smallest nonzero / largest "zero" magnitude:', f'{min(g[0] for *_, g in out if g[0] > 0):.3e} / {max(g[1] for *_, g in out):.3e}')
json.dump(res, open(f'{OUT}/P0.json', 'w'), indent=0)
pr(f'done {time.time() - t0:.0f}s')
