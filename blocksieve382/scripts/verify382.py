# Build 382 P0: exact check of Tr / det / spectrum of every block M^(t) against the cycle data.
# Z = 2^N M is built exactly (352's method: rows psi_A(pi(x)), then the fast +-1 transform).
# Blocks are indexed by the top bit t (block size 2^t; t = -1 is the constant).
# det is checked exactly mod two primes (det Z_t = +-2^(N 2^t)) and by fraction-free
# elimination in Python integers for t <= 5. Spectrum vs the lift rule, numerically.
# usage: verify382.py cyc20.json out.txt
import sys, json, cmath, math, importlib.util
import numpy as np
spec = importlib.util.spec_from_file_location("cy", "/mnt/project-files/blocksieve382/scripts/cycles382.py")
cy = importlib.util.module_from_spec(spec); spec.loader.exec_module(cy)

def fwht(a):
    a = np.array(a, dtype=np.int64, copy=True); n = a.shape[0]; h = 1
    while h < n:
        a = a.reshape((n // (2 * h), 2, h) + a.shape[1:])
        x, y = a[:, 0].copy(), a[:, 1].copy()
        a[:, 0], a[:, 1] = x + y, x - y
        a = a.reshape((n,) + a.shape[3:]); h *= 2
    return a

def popc(v):
    c = np.zeros_like(v)
    while np.any(v): c += v & 1; v = v >> 1
    return c

def Zmat(name, N):
    pi, Nr = cy.chart(name, N)
    pi = pi[: 1 << N] & ((1 << N) - 1)
    A = np.arange(1 << N, dtype=np.int64)
    G = (1 - 2 * (popc(pi[:, None] & A[None, :]) & 1)).astype(np.int64)  # G[x, A]
    return fwht(G)  # Z[S, A] = sum_x w_S(x) psi_A(pi(x))

def detmod(B, p):
    B = np.array(B % p, dtype=np.int64); n = B.shape[0]; d = 1
    for i in range(n):
        piv = next((r for r in range(i, n) if B[r, i] % p), None)
        if piv is None: return 0
        if piv != i: B[[i, piv]] = B[[piv, i]]; d = -d
        d = d * int(B[i, i]) % p
        inv = pow(int(B[i, i]), p - 2, p)
        f = (B[i + 1:, i] * inv) % p
        B[i + 1:, i:] = (B[i + 1:, i:] - (f[:, None] * B[i, i:][None, :]) % p) % p
    return d % p

def bareiss(M):
    M = [list(map(int, r)) for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if M[r][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def predicted_spectrum(levels_split_info):
    ev = []
    for (l, split) in levels_split_info:
        if split: ev += [cmath.exp(2j * math.pi * k / l) for k in range(l)]
        else: ev += [cmath.exp(1j * math.pi * (2 * k + 1) / l) for k in range(l)]
    return ev

def cycle_lifts(name, N):
    """for each t < N: list of (length, split?) for cycles of pi_t lifting to level t+1."""
    pi, Nr = cy.chart(name, N); P = (pi[: 1 << N] & ((1 << N) - 1)).tolist()
    cyc = [(0, 1)]; out = []
    for n in range(N):
        mask = (1 << (n + 1)) - 1; new = []; info = []
        for (r, l) in cyc:
            y = r
            for _ in range(l): y = P[y] & mask
            if y == r: new += [(r, l), (r + (1 << n), l)]; info.append((l, True))
            else: new.append((r, 2 * l)); info.append((l, False))
        out.append(info); cyc = new
    return out

PR = (2147483647, 2147483629)
cyc = json.load(open(sys.argv[1])); out = open(sys.argv[2], "w")
def w(s): print(s); out.write(s + "\n"); out.flush()
w("machine N | per block t: exact trace (Tr Z_t / 2^N) vs Fix(pi_{t+1}) - Fix(pi_t); det mod 2 primes vs sgn rule; spectrum max error")
tot_bad = 0
for name, N in (("3/2 ceiling", 10), ("3x+1", 10), ("5x+1", 10), ("7x+1", 10), ("9/8 relay", 12), ("5/4 (B5)", 10),
                ("floor wire", 10), ("ceiling wire", 10)):
    Z = Zmat(name, N)
    Zf = Z.astype(np.float64)
    orth = np.array_equal(Zf @ Zf.T, (4.0 ** N) * np.eye(1 << N)); del Zf
    lv = cyc[name]["levels"]; lifts = cycle_lifts(name, N); bad = 0; rows = []
    # off-block mass at bit level
    tb = np.array([v.bit_length() - 1 for v in range(1 << N)])
    off = int(np.count_nonzero(Z[tb[:, None] != tb[None, :]]))
    for t in range(0, N):
        lo, hi = 1 << t, 1 << (t + 1)
        B = Z[lo:hi, lo:hi]
        tr = int(np.trace(B)); assert tr % (1 << N) == 0
        tr //= (1 << N)
        Fp = lv[t - 1]["Fix"] if t >= 1 else 1
        trr = lv[t]["Fix"] - Fp
        sg = lv[t]["sgn"] * (lv[t - 1]["sgn"] if t >= 1 else 1)
        dm = "-"
        if t <= 9:
            ok = True
            for p in PR:
                d = detmod(B, p); e = pow(2, N * (1 << t), p)
                ok &= (d == (sg * e) % p)
            dm = "ok" if ok else "BAD"; bad += (not ok)
        if t <= 5:
            db = bareiss(B.tolist()); bad += (db != sg * 2 ** (N * (1 << t)))
        Mb = B.astype(np.float64) / (1 << N)
        if t <= 9:
            ev = np.linalg.eigvals(Mb); pe = predicted_spectrum(lifts[t])
            # multiset match: greedy nearest pairing of computed and predicted eigenvalues
            left = list(ev); err = 0.0
            for z in pe:
                k = min(range(len(left)), key=lambda i: abs(left[i] - z))
                err = max(err, abs(left[k] - z)); left.pop(k)
        else: err = float("nan")
        bad += (tr != trr)
        nz = np.count_nonzero(B) / B.size
        rows.append("  t=%2d Tr %+5d rule %+5d det %+d %s spec_err %.1e nonzero %.4f" % (t, tr, trr, sg, dm, err, nz))
    w("== %s N=%d: ZZ^T=4^N I %s, off-bit-block entries %d, mismatches %d" % (name, N, orth, off, bad))
    for r in rows: w(r)
    tot_bad += bad
w("TOTAL mismatches %d" % tot_bad)
