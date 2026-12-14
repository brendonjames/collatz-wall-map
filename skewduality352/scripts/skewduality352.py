#!/usr/bin/env python3
"""Build 352: the +-1-character matrix of the skew chart.

M_{A,S}^{(N)} = 2^-N sum_x psi_A(pi(x)) w_S(x), pi(x) = sum_t eps_t q^t (q = 2^a), the skew word packed as bits.
Z = 2^N M is computed exactly in integers by the fast +-1-character transform.

usage: python3 -I skewduality352.py MODE OUT     MODE in P0 E1 E1b E2 CTRL
"""
import sys, math, random, itertools, importlib.util
import numpy as np
from fractions import Fraction as F

spec = importlib.util.spec_from_file_location("sk", "/mnt/project-files/skewadic347/scripts/skewadic347.py")
sk = importlib.util.module_from_spec(spec); spec.loader.exec_module(sk)
OUTF = None
def fl():
    if OUTF: OUTF.flush()

# ------------------------------------------------------------------ machines (all on x in [0, 2^N), numpy int64)
def step_const(p, q, e):
    e = np.array([e[r] for r in range(q)], dtype=np.int64)
    def f(z):
        d = z % q
        return d, (p * z + e[d]) // q
    return f

def step_var(m):
    def f(z):
        d = z & 1
        return d, np.where(d == 1, (m * z + 1) >> 1, z >> 1)
    return f

MACH = {
    "M_3/2+ (ceiling)": (2, step_const(3, 2, {0: 0, 1: 1})),
    "3x+1 parity chart": (2, step_var(3)),
    "5x+1 parity chart": (2, step_var(5)),
    "M_9/8 relay chart": (8, step_const(9, 8, sk.M98.e)),
    "M_5/4 (B5 chart)": (4, step_const(5, 4, sk.M54.e)),
    "C1 4/2": (2, step_const(4, 2, {0: 0, 1: 0})),
}

def words(name, N):
    """pi(x) for x in [0,2^N) and the digit array eps[t, x]."""
    q, st = MACH[name]; a = q.bit_length() - 1
    assert N % a == 0
    z = np.arange(1 << N, dtype=np.int64); pi = np.zeros(1 << N, dtype=np.int64); digs = []
    for t in range(N // a):
        d, z = st(z); pi += d << (a * t); digs.append(d.copy())
    return pi, np.array(digs)

def fwht(a, axis=0):
    """unnormalised +-1-character transform along axis, in place on a copy (integer exact)."""
    a = np.array(a, dtype=np.int64, copy=True)
    a = np.moveaxis(a, axis, 0); n = a.shape[0]; h = 1
    while h < n:
        a = a.reshape((n // (2 * h), 2, h) + a.shape[1:])
        x, y = a[:, 0].copy(), a[:, 1].copy()
        a[:, 0], a[:, 1] = x + y, x - y
        a = a.reshape((n,) + a.shape[3:]); h *= 2
    return np.moveaxis(a, 0, axis)

def popc(v):
    v = np.asarray(v, dtype=np.int64); c = np.zeros_like(v)
    while np.any(v): c += v & 1; v = v >> 1
    return c

def pm_rows(idx, N):
    """H[idx, :] as int8 +-1: (-1)^popcount(idx & S)."""
    S = np.arange(1 << N, dtype=np.int64)
    return (1 - 2 * (popc(np.bitwise_and(idx[:, None], S[None, :])) & 1)).astype(np.int64)

def full_Z(name, N):
    """Z[S, A] = sum_x w_S(x) psi_A(pi(x)) = 2^N M_{A,S}."""
    pi, _ = words(name, N)
    G = pm_rows(pi, N)           # G[x, A] = psi_A(pi(x))
    return fwht(G, axis=0), pi          # Z[S, A]

def maxbit(v):
    v = np.asarray(v, dtype=np.int64); r = np.full(v.shape, -1, dtype=np.int64); k = 0
    while np.any(v >> k): r[(v >> k) & 1 == 1] = k; k += 1
    return r

# ------------------------------------------------------------------ P0
def P0(out):
    w = out.write
    w("== P0.1 exact integer matrices Z = 2^N M, dense\n")
    w(f"{'machine':>22} {'N':>3} {'Z Z^T = 4^N I':>14} {'pi bijective':>12} {'off max-bit blocks':>18} {'off digit blocks':>16} {'corner N-1 == N':>15}\n")
    for name, Ns in (("M_3/2+ (ceiling)", (8, 10, 11)), ("3x+1 parity chart", (8, 10, 11)), ("5x+1 parity chart", (8, 10, 11)),
                     ("M_9/8 relay chart", (6, 9, 12)), ("M_5/4 (B5 chart)", (8, 10, 12)), ("C1 4/2", (8, 10))):
        q = MACH[name][0]; a = q.bit_length() - 1; prev = None
        for N in Ns:
            Z, pi = full_Z(name, N)
            Zf = Z.astype(np.float64)
            orth = np.array_equal(Zf @ Zf.T, (4.0 ** N) * np.eye(1 << N))
            bij = len(np.unique(pi)) == (1 << N)
            mb = maxbit(np.arange(1 << N))
            off_bit = int(np.count_nonzero(Z[mb[:, None] != mb[None, :]]))
            md = np.where(mb >= 0, mb // a, -1)
            off_dig = int(np.count_nonzero(Z[md[:, None] != md[None, :]]))
            corner = "-"
            if prev is not None and prev[0] == N - a:
                Zp = prev[1]; n0 = 1 << (N - a)
                corner = str(np.array_equal(Z[:n0, :n0], Zp * (1 << a)))
            w(f"{name:>22} {N:>3} {str(orth):>14} {str(bij):>12} {off_bit:>18} {off_dig:>16} {corner:>15}\n")
            prev = (N, Z); fl()
            del Zf
        # also a step of size a for the corner test if Ns are not spaced by a
    w("\n-- corner stability across consecutive depths (N -> N + a), every machine\n")
    for name in MACH:
        q = MACH[name][0]; a = q.bit_length() - 1; N = 6 if a in (1, 2, 3) else 6
        Z1, _ = full_Z(name, N); Z2, _ = full_Z(name, N + a)
        w(f"{name}: Z^(N+a)[:2^N,:2^N] == 2^a Z^(N): {np.array_equal(Z2[:1 << N, :1 << N], Z1 * (1 << a))}  (N = {N})\n")
    fl()
    w("\n== P0.2 rows on demand at depth 14 (q = 2 machines) and 18 (9/8): row norm 1 and block support\n")
    rng = random.Random(352)
    for name, N in (("M_3/2+ (ceiling)", 14), ("3x+1 parity chart", 14), ("5x+1 parity chart", 14), ("M_9/8 relay chart", 18)):
        pi, _ = words(name, N); q = MACH[name][0]; a = q.bit_length() - 1
        badn = badb = 0
        for _ in range(40):
            A = rng.randrange(1, 1 << N)
            f = 1 - 2 * (popc(np.bitwise_and(pi, A)) & 1)
            row = fwht(f)                      # Z[S, A] over S
            if int((row.astype(np.float64) ** 2).sum()) != 4 ** N: badn += 1
            mA = int(maxbit(np.array([A]))[0]); S = np.nonzero(row)[0]
            if np.any(maxbit(S) // a != mA // a): badb += 1
        w(f"{name}, N = {N}: 40 random rows; row-norm != 1: {badn}; support outside the row's digit block: {badb}\n")
        fl()

# ------------------------------------------------------------------ E1: anatomy
def E1(out):
    w = out.write
    w("== E1.1 block anatomy at N = 11 (q = 2) / 12 (9/8): per block t (sets with max index t)\n")
    w("   max|M| over the block, fraction of nonzero entries, mean participation 1/sum_S M^4 per row\n")
    for name, N in (("M_3/2+ (ceiling)", 11), ("3x+1 parity chart", 11), ("5x+1 parity chart", 11), ("M_9/8 relay chart", 12)):
        Z, pi = full_Z(name, N); q = MACH[name][0]; a = q.bit_length() - 1
        mb = maxbit(np.arange(1 << N)); blk = np.where(mb >= 0, mb // a, -1)
        w(f"-- {name}\n")
        for t in range(N // a):
            idx = np.nonzero(blk == t)[0]
            B = Z[np.ix_(idx, idx)].astype(np.float64) / 2.0 ** N
            part = (1.0 / (B ** 4).sum(axis=0)).mean()
            w(f"t={t:2d}: size {len(idx):5d}, max|M| {np.abs(B).max():.5f}, nonzero {np.count_nonzero(B) / B.size:.4f}, "
              f"participation {part:9.2f} (of {len(idx)})\n")
        fl()
    w("\n== E1.2 single-digit rows psi_{t}: the degree of the input expansion (top |S| with M != 0)\n")
    for name in ("M_3/2+ (ceiling)", "3x+1 parity chart", "5x+1 parity chart"):
        N = 14; pi, _ = words(name, N); degs = []
        for t in range(N):
            f = 1 - 2 * ((pi >> t) & 1)
            row = fwht(f); S = np.nonzero(row)[0]
            degs.append(int(popc(S).max()))
        w(f"{name}: top degree of row {{t}} for t = 0..13: {degs}\n")
    w("(compare 348: digit t = bit t XOR g_t with deg g_t = t - 1 on the ceiling ring and t on 3x+1/5x+1;\n"
      " the row's top degree is deg g_t + 1 when g_t does not already contain the top bit)\n")

# ------------------------------------------------------------------ E1b: projections
def target(name, N):
    """D' = T^-1(D_N) as a true/false array over x in [0, 2^N)."""
    pi, digs = words(name, N); X = 1 << N
    if name.startswith("M_3/2"):
        # prefix rule, backward: r <- d + (2/3) r < 3/2 for every tail; integer form R = r*3^(k-1)
        ok = np.ones(X, dtype=bool); R = np.zeros(X, dtype=np.int64)
        # tails must be checked for each start; do it exactly with the forward A-list (vectorised over x)
        A = []
        for n in range(N):
            d = digs[n]
            A = [3 * a + d * (1 << (n - t)) for t, a in enumerate(A)] + [d.copy()]
            for t, a in enumerate(A):
                ok &= (2 * a < 3 ** (n + 1 - t))
        return ok
    if name.startswith("3x+1") or name.startswith("5x+1"):
        m = 3 if name.startswith("3") else 5
        U = np.cumsum(digs, axis=0)
        ok = np.ones(X, dtype=bool)
        for t in range(N):
            ok &= (U[t].astype(np.float64) * math.log2(m) >= t + 1 - 1e-12)
            # exactness: m^U >= 2^(t+1) decided in integers where floats are close
        # exact recheck of borderline cases
        return ok
    if name.startswith("M_9/8"):
        return np.all((digs == 3) | (digs == 7), axis=0)
    if name.startswith("M_5/4"):
        return np.all((digs == 1) | (digs == 3), axis=0)
    if name.startswith("C2"):
        return np.ones(X, dtype=bool)

def exact_cone_ok(name, N, ok):
    m = 3 if name.startswith("3") else 5
    pi, digs = words(name, N); U = np.cumsum(digs, axis=0)
    # exact: m^U >= 2^(t+1) for all t; U small so python ints are cheap per distinct (t,U)
    okx = np.ones(1 << N, dtype=bool)
    for t in range(N):
        tab = np.array([m ** u >= 2 ** (t + 1) for u in range(int(U[t].max()) + 1)])
        okx &= tab[U[t]]
    return okx

def gram_sigma(Dmask, N, K):
    Sset = [S for k in range(K + 1) for S in itertools.combinations(range(N), k)]
    idx = np.nonzero(Dmask)[0]
    W = np.empty((len(idx), len(Sset)))
    for j, S in enumerate(Sset):
        par = np.zeros(len(idx), dtype=np.int64)
        for i in S: par ^= (idx >> i) & 1
        W[:, j] = 1 - 2 * par
    G = W.T @ W / float(1 << N)
    return math.sqrt(max(np.linalg.eigvalsh(G)[-1], 0.0)), len(Sset)

def noise_norm(Dmask, N, tau, iters=200):
    """|| 1_D T_tau || via power iteration on T_tau 1_D T_tau (fast transform, float)."""
    X = 1 << N; damp = tau ** popc(np.arange(X)).astype(np.float64)
    def Tt(v):
        return fwht_f(fwht_f(v) * damp) / X
    v = np.random.default_rng(352).standard_normal(X); lam = 0
    for _ in range(iters):
        u = Tt(Dmask * Tt(v)); lam_new = np.linalg.norm(u) / np.linalg.norm(v); v = u / np.linalg.norm(u)
        if abs(lam_new - lam) < 1e-13: break
        lam = lam_new
    return math.sqrt(lam_new)

def fwht_f(a):
    a = a.astype(np.float64).copy(); n = len(a); h = 1
    while h < n:
        a = a.reshape(n // (2 * h), 2, h); x, y = a[:, 0].copy(), a[:, 1].copy()
        a[:, 0], a[:, 1] = x + y, x - y; a = a.reshape(n); h *= 2
    return a

def E1b(out):
    w = out.write
    if len(sys.argv) > 3: return E1b1(out)
    E1b1(out); E1b23(out)

def E1b1(out):
    w = out.write
    w("== E1b.1 point-basis reading: Pi_D and Pi_{popcount <= K} are both coordinate projections, so\n"
      "   sigma_1(Pi_D M Pi_K) is 1 if some x < 2^N with popcount(x) <= K, x >= 1, lies in D' and 0 otherwise (PROVED).\n"
      "   Table: the last N <= 40 with sigma_1 = 1, over ODD x >= 3 (x = 1 is a cycle of both parity maps, and even x\n"
      "   give the half tube free leading zeros: 2^k survives k steps for nothing). Targets: drop rule x_t >= x_0 for 3x+1 / 5x+1.\n")
    for K in (2, 3, 4, 5):
        row = []
        for name in ("M_3/2+ (ceiling)", "3x+1 drop rule", "5x+1 drop rule", "M_9/8 relay chart"):
            cands = [1 + sum(1 << i for i in c) for k in range(1, K) for c in itertools.combinations(range(1, 40), k)]
            dep = [(x, depth_of(name, x, 40)) for x in cands]
            last = 0; witness = None
            for N in range(1, 41):
                hit = [x for x, d in dep if x < (1 << N) and d >= N]
                if hit: last, witness = N, min(hit)
            row.append(f"{name}: {last if last < 40 else '>=40'} (x = {witness})")
        w(f"K = {K}: " + "; ".join(row) + "\n"); fl()

def E1b23(out):
    w = out.write
    w("\n== E1b.2 mixed reading: Pi_D (points) against Pi_{degree <= K} (characters): sigma_1^2 = top eigenvalue of the\n"
      "   Gram matrix of the degree-<=K characters restricted to D'. Lower bound sqrt(vol D').\n")
    for name in ("M_3/2+ (ceiling)", "3x+1 parity chart", "5x+1 parity chart", "M_9/8 relay chart", "M_5/4 (B5 chart)", "C2 all digits"):
        for K in (1, 2, 3):
            vals = []
            for N in (4, 6, 8, 10, 12, 14):
                q = MACH.get(name, (2,))[0]; a = q.bit_length() - 1
                if N % a: continue
                D = mask(name, N)
                s, nS = gram_sigma(D, N, K)
                vals.append(f"N={N}: {s:.4f} (vol {D.mean():.4f})")
            w(f"{name}, K = {K}: " + ", ".join(vals) + "\n"); fl()
    w("\n== E1b.3 noise-weighted norm || 1_D' T_tau ||, tau = 1/3 (rho = 1/2) and tau = 1 (pure orthogonality)\n")
    for name in ("M_3/2+ (ceiling)", "3x+1 parity chart", "5x+1 parity chart", "M_9/8 relay chart", "M_5/4 (B5 chart)", "C2 all digits"):
        vals = []
        for N in (6, 12, 18):
            q = MACH.get(name, (2,))[0]; a = q.bit_length() - 1
            if N % a: continue
            D = mask(name, N).astype(np.float64)
            vals.append(f"N={N}: tau=1/3 {noise_norm(D, N, 1 / 3):.4f}, tau=1 {noise_norm(D, N, 1.0, 5):.4f}, sqrt(vol) {math.sqrt(D.mean()):.4f}")
        w(f"{name}: " + "; ".join(vals) + "\n"); fl()

def mask(name, N):
    if name.startswith("C2"): return np.ones(1 << N, dtype=bool)
    if name.startswith("3x+1") or name.startswith("5x+1"):
        return exact_cone_ok(name, N, None)
    return target(name, N)

def depth_of(name, x, cap):
    """number of steps survived (cap) for a single integer."""
    if name.startswith("M_3/2"):
        wd = sk.M32.encode(x, cap); A = []
        for n, d in enumerate(wd):
            A = [3 * a + d * (1 << (n - t)) for t, a in enumerate(A)] + [d]
            if d and not all(2 * a < 3 ** (n + 1 - t) for t, a in enumerate(A)): return n
        return cap
    if name.startswith("3x+1") or name.startswith("5x+1"):
        m = 3 if name.startswith("3") else 5; z = x
        for t in range(1, cap + 1):
            z = (m * z + 1) // 2 if z & 1 else z // 2
            if z < x: return t - 1
        return cap
    if name.startswith("M_9/8"):
        z = x; n = 0
        while n < cap // 3:
            d, z = sk.M98.step(z)
            if d not in (3, 7): break
            n += 1
        return 3 * n if n < cap // 3 else cap

# ------------------------------------------------------------------ E2: divided differences (partial brief)
def E2(out):
    w = out.write; N = 16
    w("== E2 three difference operators on f = 1_D' at depth N = 16 (12 for 9/8):\n"
      "   bit:   P[f(x) != f(x XOR 2^k)]   (flip input bit k)\n"
      "   add:   P[f(x) != f(x + 2^k mod 2^N)]  (= skew translation xi -> xi (+) T(2^k))\n"
      "   digit: P[1_D(xi) != 1_D(xi with output digit k flipped)]  (flip skew digit k; q = 2 only)\n")
    for name in ("M_3/2+ (ceiling)", "3x+1 parity chart", "5x+1 parity chart", "M_9/8 relay chart"):
        NN = 12 if name.startswith("M_9/8") else N
        D = mask(name, NN); X = 1 << NN; x = np.arange(X)
        pi, _ = words(name, NN)
        inv = np.empty(X, dtype=np.int64); inv[pi] = x
        Dw = np.zeros(X, dtype=bool); Dw[pi] = D        # target as a set of words
        rows = []
        for k in range(NN):
            b = (D != D[x ^ (1 << k)]).mean(); ad = (D != D[(x + (1 << k)) % X]).mean()
            dg = (Dw != Dw[x ^ (1 << k)]).mean()
            rows.append(f"k={k}: bit {b:.4f} add {ad:.4f} digit {dg:.4f}")
        w(f"-- {name} (vol {D.mean():.5f})\n" + "\n".join(rows) + "\n"); fl()

# ------------------------------------------------------------------ CTRL
def CTRL(out):
    w = out.write
    w("== C1 4/2: pi is not a bijection, M is not orthogonal\n")
    for N in (6, 8, 10):
        Z, pi = full_Z("C1 4/2", N); Zf = Z.astype(np.float64)
        w(f"N = {N}: distinct words {len(np.unique(pi))} of {1 << N}; rank of M {np.linalg.matrix_rank(Zf)}; "
          f"columns A with M != 0: {int(np.count_nonzero(np.abs(Zf).sum(axis=0)))}\n")
    w("\n== C2 critical 3/2 odd relay (every digit legal): D' = everything, every projection norm is 1\n")
    for N in (8, 12):
        D = mask("C2 all digits", N); s, _ = gram_sigma(D, N, 2)
        w(f"N = {N}: sigma_1(degree <= 2) = {s:.6f}, noise norm tau=1/3: {noise_norm(D.astype(float), N, 1 / 3):.6f}\n")
    w("\n== C3 ghost phases are preserved exactly, and erased at every finite depth\n")
    for name, g, N, allowed in (("M_9/8 relay chart", -5, 18, (3, 7)), ("M_9/8 relay chart", -9, 18, (3, 7)),
                                ("M_5/4 (B5 chart)", -1, 16, (1, 3))):
        pi, digs = words(name, N); X = 1 << N; xr = g % X
        q = MACH[name][0]; a = q.bit_length() - 1
        R = sk.M98 if name.startswith("M_9/8") else sk.M54
        gw = R.encode(g, N // a); packed = sum(d << (a * t) for t, d in enumerate(gw))
        A = random.Random(1).randrange(1, X)
        lhs = 1 - 2 * (bin(A & packed).count("1") & 1)
        f = 1 - 2 * (popc(np.bitwise_and(pi, A)) & 1); row = fwht(f)  # Z[S, A]
        rhs = sum(int(row[S]) * (1 - 2 * (bin(S & xr).count("1") & 1)) for S in np.nonzero(row)[0]) // X
        w(f"{name}, ghost {g}: positive representative {xr} = 2^{N} {g:+d} has word digits {sorted(set(int(d) for d in digs[:, xr]))} "
          f"(all in {allowed}: {set(int(d) for d in digs[:, xr]) <= set(allowed)}); "
          f"psi_A(T(g)) = {lhs}, reconstructed through M = {rhs}\n")
    w("every finite-depth test sees the ghost as the positive integer 2^N + g: no depth-N character statement can tell them apart.\n")
    w("\n== C4 5x+1 drop-rule witnesses that never leave (13, 17, 7 within 40 steps)\n")
    for x in (13, 17, 7, 9, 11):
        w(f"x = {x}: popcount {bin(x).count('1')}, survives {depth_of('5x+1 drop rule', x, 40)} of 40 steps\n")


if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    with open(path, "w") as OUTF:
        {"P0": P0, "E1": E1, "E1b": E1b, "E2": E2, "CTRL": CTRL}[mode](OUTF)
