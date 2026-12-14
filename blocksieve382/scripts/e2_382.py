# Build 382 E2: shift, odometer difference, XOR difference and their commutator, in both bases.
# Input basis w_S (characters of x), word basis psi_A (characters of the skew word pi(x)).
# For an operator f -> f o g:  K[S', S] = 2^-n sum_x w_S'(x) w_S(g(x))  (exact via the fast transform).
# Word basis: Op_psi = M Op_w M^T with M_{A,S} = Z[S,A] / 2^N.
# Grade table: root-sum-square size of the (t' <- t) block, t = top bit.
# Closed form checked: per unit vector of input block t, ||[Sigma, Delta]w||^2 averaged over the block
#   = 2 - 2 P(v2(D) > t) + 2 P(v2(D) = t),  D = (T(x) + 1) - T(x + 1).
# usage: e2_382.py N out.txt
import sys, math, importlib.util
import numpy as np
src = open("/mnt/project-files/blocksieve382/scripts/verify382.py").read().split("PR = (")[0]
ns = {}; exec(src, ns); cy = ns["cy"]; fwht = ns["fwht"]; popc = ns["popc"]

def chars(vals, n):
    S = np.arange(1 << n, dtype=np.int64)
    return (1 - 2 * (popc(vals[:, None] & S[None, :]) & 1)).astype(np.int64)

def op_w(g_vals, n_in, n_out):
    """matrix of f -> f o g from functions of n_in bits to functions of n_out bits (g_vals: n_out-bit x -> n_in-bit)."""
    G = chars(g_vals, n_in)             # G[x, S] = w_S(g(x)), x < 2^n_out
    return fwht(G).astype(np.float64) / (1 << n_out)   # K[S', S]

def topbit(n): return np.array([v.bit_length() - 1 for v in range(1 << n)])

def grade_table(Op, n_in, n_out, tmax, up=1):
    ti, to = topbit(n_in), topbit(n_out); T = {}
    for t in range(-1, tmax + 1):
        for tp in range(-1, tmax + up + 1):
            blk = Op[np.ix_(to == tp, ti == t)]
            if blk.size: T[(tp, t)] = float(np.sqrt((blk ** 2).sum()))
    return T

def Tmap(name):
    q, st = cy.MACH[name]
    assert q == 2 or name in ("9/8 relay", "5/4 (B5)")
    return q

def T_of(name, x):
    q, st = cy.MACH[name]
    d, z = st(x.copy())
    return z

N = int(sys.argv[1]); out = open(sys.argv[2], "w")
def w(s): print(s); out.write(s + "\n"); out.flush()
for name in ("3/2 ceiling", "3x+1", "5x+1", "7x+1", "5/4 (B5)", "9/8 relay", "C1 4/2"):
    q = cy.MACH[name][0]; a = q.bit_length() - 1
    if a > 1:  # T for q = 2^a consumes a bits per step: the shift moves grade by a
        n = 9 if a == 3 else 10
    else: n = N
    mask = (1 << n) - 1
    xs = np.arange(1 << (n + a), dtype=np.int64)
    Tx = T_of(name, xs)
    Sig = op_w(Tx & mask, n, n + a)                    # functions of n bits -> n + a bits
    x0 = np.arange(1 << n, dtype=np.int64)
    Dlt = op_w((x0 + 1) & mask, n, n) - np.eye(1 << n)
    Dlt2 = op_w((xs + 1) & ((1 << (n + a)) - 1), n + a, n + a) - np.eye(1 << (n + a))
    Com = Sig @ Dlt - Dlt2 @ Sig
    # direct commutator: f(T(x)+1) - f(T(x+1))
    Cd = op_w((Tx + 1) & mask, n, n + a) - op_w(T_of(name, (xs + 1)) & mask, n, n + a)
    agree = float(np.abs(Com - Cd).max())
    w("== %s (q = %d), functions of %d bits" % (name, q, n))
    w("  commutator from products == direct formula: max |diff| = %.1e" % agree)
    gS = grade_table(Sig, n, n + a, n - 1, a); gD = grade_table(Dlt, n, n, n - 1); gC = grade_table(Com, n, n + a, n - 1, a)
    offS = max([v for (tp, t), v in gS.items() if tp != t + a and not (t == -1 and tp == -1)] + [0])
    offD = max([v for (tp, t), v in gD.items() if tp != t] + [0])
    offC = max([v for (tp, t), v in gC.items() if tp != t + a and t >= 0] + [0])
    w("  largest root-sum-square mass off the predicted grade: Sigma %.2e, Delta %.2e, [Sigma,Delta] %.2e" % (offS, offD, offC))
    if name != "C1 4/2":
        # word basis, check Sigma = M_{n+a}^T Sigma0 M_n
        Zn, _ = ns["Zmat"](name, n), None
        Zn1 = ns["Zmat"](name, n + a)
        Mn = Zn.T.astype(np.float64) / (1 << n); Mn1 = Zn1.T.astype(np.float64) / (1 << (n + a))  # M[A, S]
        S0 = np.zeros((1 << (n + a), 1 << n)); S0[(np.arange(1 << n) << a), np.arange(1 << n)] = 1
        w("  Sigma == M^T Sigma0 M (Sigma0: psi_A -> psi_{A shifted up %d}): max |diff| = %.1e" % (a, float(np.abs(Sig - Mn1.T @ S0 @ Mn).max())))
        Dpsi = Mn @ Dlt @ Mn.T
        gDp = grade_table(Dpsi, n, n, n - 1)
        w("  Delta in the word basis, largest off-grade root-sum-square mass: %.2e" % max([v for (tp, t), v in gDp.items() if tp != t] + [0]))
        # XOR difference D_k in word basis: off-diagonal share
        rows = []
        for k in (0, 2, 5):
            Dk = op_w(x0 ^ (1 << k), n, n) - np.eye(1 << n)
            Dkp = Mn @ Dk @ Mn.T
            tb = topbit(n); sel = tb == n - 1
            B = Dkp[np.ix_(sel, sel)]; off = B - np.diag(np.diag(B))
            rows.append("k=%d: %.3f" % (k, float((off ** 2).sum() / (B ** 2).sum())))
        w("  XOR flip D_k in the word basis, block t=%d, off-diagonal share of root-sum-square^2: %s" % (n - 1, ", ".join(rows)))
    # closed form vs measured commutator norms per block
    D = ((Tx + 1) - T_of(name, xs + 1))
    def v2(v):
        v = int(v)
        if v == 0: return 10 ** 9
        return (v & -v).bit_length() - 1
    vs = [v2(d) for d in D.tolist()]
    tot = len(vs); line = []
    for t in range(0, n):
        pg = sum(1 for v in vs if v > t) / tot; pe = sum(1 for v in vs if v == t) / tot
        pred = 2 - 2 * pg + 2 * pe
        meas = gC.get((t + a, t), 0.0) ** 2 / (1 << t)
        line.append("t=%d %.3f/%.3f" % (t, meas, pred))
    w("  ||[Sigma,Delta]||_F^2 per unit vector, measured/closed form: " + " ".join(line))
    hist = {}
    for v in vs: hist[min(v, 99)] = hist.get(min(v, 99), 0) + 1
    w("  v2(D) law: " + " ".join("%s:%.4f" % ("inf" if k == 99 else k, c / tot) for k, c in sorted(hist.items())[:8]))
