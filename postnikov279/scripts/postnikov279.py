# Build 279: higher-moment Cantor energy, split geometry, crossover, odd-prime bases.
# Run: python3 -I scripts/postnikov279.py <P0|E1|E2|E3|CTRL|ALL>   (needs numpy)
# Every assert is a checked claim. Counts are exact integers / Fractions. Character sums are
# float FFTs (complex128), cross-checked against direct sums; float-verified bounds carry an
# explicit safety factor SAFE.
import sys, os, math, time, itertools
import numpy as np
from fractions import Fraction
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
OUT = []
SAFE = 1 + 1e-6
def say(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); OUT.append(s)
def section(name):
    say(""); say("=" * 78); say(f"SECTION {name}"); say("=" * 78)

# ---------------------------------------------------------------- digit sets and energies
def Dm(b, m, D=(0, 1)):
    v = np.zeros(1, dtype=np.int64)
    for i in range(m):
        v = (v[:, None] + np.array(D, dtype=np.int64)[None, :] * b ** i).reshape(-1)
    return v

def qsum_dist(b, m, q, D=(0, 1)):
    """exact distribution (python ints) of x1+...+xq, xi in D_m"""
    vals = Dm(b, m, D)
    base = np.zeros(int(vals.max()) + 1, dtype=object); base[:] = 0
    for v in vals: base[v] += 1
    dist = np.array([1], dtype=object)
    for _ in range(q):
        dist = np.convolve(dist, base)
    return dist

def E_brute(b, m, q, D=(0, 1)):
    d = qsum_dist(b, m, q, D)
    Ez = sum(int(x) * int(x) for x in d)
    M = b ** m
    fold = [0] * M
    for t, x in enumerate(d): fold[t % M] += int(x)
    Em = sum(x * x for x in fold)
    return Ez, Em

def N_digit(q, d):  # number of (x1..xq,y1..yq) in {0,1}^{2q} with sum x - sum y = d
    return comb(2 * q, q + d) if -q <= d <= q else 0

def transfer(b, q):
    cs = list(range(-q, q + 1))
    T = [[N_digit(q, b * c2 - c1) for c2 in cs] for c1 in cs]
    return cs, T

def matmul(A, B):
    n = len(A); k = len(B[0])
    return [[sum(A[i][l] * B[l][j] for l in range(len(B))) for j in range(k)] for i in range(n)]

def E_dp(b, q, m):
    cs, T = transfer(b, q)
    i0 = cs.index(0)
    row = [[1 if j == i0 else 0 for j in range(len(cs))]]
    for _ in range(m): row = matmul(row, T)
    return row[0][i0], sum(row[0])          # (Z-equality count, mod b^m count)

def pf(b, q):
    cs, T = transfer(b, q)
    ev = np.linalg.eigvals(np.array(T, dtype=float))
    return max(abs(ev))

def Rq(b, q):  # max over residue classes a mod b of sum_{j = a mod b} C(2q, j)
    cl = [0] * b
    for j in range(2 * q + 1): cl[j % b] += comb(2 * q, j)
    return max(cl)

def Gm_all(b, m, D=(0, 1)):
    """G_m(u) = sum_{B in D_m} e(uB/b^m) for all u mod b^m (float FFT)"""
    M = b ** m; ind = np.zeros(M); ind[Dm(b, m, D)] = 1.0
    return np.fft.fft(ind).conj()   # sum_B e(+uB/M)

def rate_m(b, q, R):   # per-m Holder rate (b R / 2^(2q+1))^(1/2q)
    return (b * R / 2 ** (2 * q + 1)) ** (1 / (2 * q))

# ================================================================ P0
def P0():
    section("P0")
    say("P0.1  zero-carry energy E_2q(D_m) = C(2q,q)^m for q <= b-1 (Z count and mod-b^m count), brute force")
    for b, qs, ms in [(3, [1, 2], range(1, 8)), (5, [1, 2, 3, 4], range(1, 6)), (7, [1, 2, 3], range(1, 5))]:
        for q in qs:
            for m in ms:
                Ez, Em = E_brute(b, m, q)
                assert Ez == comb(2 * q, q) ** m == Em, (b, q, m, Ez, Em)
            say(f"   b={b} q={q}: E_2q = C({2*q},{q})^m = {comb(2*q,q)}^m exactly, m={min(ms)}..{max(ms)}; mod-b^m count identical")
    say("P0.1b exact unit L^2q energy  sum_{b not | u} |G_m(u)|^2q = (b C - 4^q)(b C)^(m-1)  (q <= b-1), FFT check")
    for b, qs, ms in [(3, [1, 2], range(1, 9)), (5, [1, 2, 3, 4], range(1, 7))]:
        for q in qs:
            C = comb(2 * q, q); worst = 0
            for m in ms:
                G = Gm_all(b, m); u = np.arange(b ** m); unit = (u % b) != 0
                tot = float(np.sum(np.abs(G) ** (2 * q))); un = float(np.sum(np.abs(G[unit]) ** (2 * q)))
                ex_tot = b ** m * C ** m; ex_un = (b * C - 4 ** q) * (b * C) ** (m - 1)
                worst = max(worst, abs(tot / ex_tot - 1), abs(un / ex_un - 1))
            assert worst < 1e-9
            say(f"   b={b} q={q}: unit energy = ({b*C - 4**q})*({b*C})^(m-1)  OK m={min(ms)}..{max(ms)}  (max rel err {worst:.1e})")
    say("P0.1c base 3 with carries (q >= 3): exact E_2q by brute force vs carry-automaton DP; PF eigenvalue lambda_q; max-class R_q")
    say("   q | m: E_Z(brute)=E_Z(DP) ; E_mod(brute)=E_mod(DP) | C(2q,q)^m | lambda_q | R_q | E_mod/E_Z max")
    for q in [1, 2, 3, 4, 5, 6]:
        rows = []; rat = 0
        for m in range(1, 7):
            if q >= 5 and m > 5: break
            Ez, Em = E_brute(3, m, q); Ez2, Em2 = E_dp(3, q, m)
            assert (Ez, Em) == (Ez2, Em2), (q, m)
            rat = max(rat, Em / Ez); rows.append(f"m={m}:{Ez}/{Em}")
        lam = pf(3, q)
        say(f"   q={q}: " + " ".join(rows[:4]) + f" ... | C^m base {comb(2*q,q)} | lambda={lam:.6f} | R_q={Rq(3,q)} | wrap factor <= {rat:.4f}")
    lam3 = pf(3, 3)
    assert abs(lam3 - (13 + math.sqrt(79))) < 1e-9
    say(f"   q=3 closed form: lambda_3 = 13 + sqrt(79) = {13+math.sqrt(79):.6f}  (> 20: carries ADD collisions)")
    say("   DP vs brute agree for every (q, m) above; for q >= 3 the m=6 DP extends (exact ints):")
    for q in [3, 4, 5, 6]:
        say(f"     q={q}: " + ", ".join(f"m={m}:{E_dp(3,q,m)[1]}" for m in range(1, 9)))

    say("P0.2  the brief's Holder numbers. Per-m rate of the half-way split with L^2q: (b E/2^(2q+1))^(1/2q), E = per-digit energy")
    checks = [  # (label, b, q, brief's number)
        ("base 3 L^2", 3, 1, 0.866025), ("base 3 L^4", 3, 2, 0.866025),
        ("base 5 L^2", 5, 1, 1.118), ("base 5 L^4", 5, 2, 0.9840), ("base 5 L^6", 5, 3, 0.9598), ("base 5 L^8", 5, 4, 0.953)]
    for lab, b, q, br in checks:
        r = rate_m(b, q, comb(2 * q, q))
        say(f"   {lab}: exact per-m {r:.6f} (per trit {math.sqrt(r):.6f}); brief {br}  -> {'OK' if abs(r-br) < 6e-4 else 'OFF'}")
    say(f"   base 5 L^8 per trit: (175/256)^(1/16) = {(175/256)**(1/16):.6f}   [brief: 0.9763 in P0.2, 0.9765 later; correct 0.97650]")
    say(f"   base 5 L^6 exact: (25/32)^(1/6) = {(25/32)**(1/6):.6f}  [brief 0.9598 is a rounding of 3.839/4; correct 0.95969]")
    say("   Criterion check. Brief's first form 'L^2q needs C(2q,q) b < |D|^2q' vs the correct 'b E_2q-per-digit < |D|^(2q+1)':")
    for b, q in [(3, 1), (3, 2), (5, 2), (5, 4)]:
        C = comb(2 * q, q)
        say(f"     b={b} q={q}: bC={b*C}, |D|^2q={2**(2*q)}, |D|^(2q+1)={2**(2*q+1)} -> brief form {'passes' if b*C < 4**q else 'FAILS'}, "
            f"correct form {'passes' if b*C < 2**(2*q+1) else 'fails'}, actual rate {rate_m(b,q,C):.4f}")
    say("P0.3  zero-carry thresholds at q = b-1:  b C(2b-2, b-1) / (2 * 4^(b-1))")
    brief = {3: Fraction(9, 16), 5: Fraction(175, 256), 7: Fraction(6468, 8192), 11: Fraction(2032316, 2097152), 13: Fraction(35154028, 33554432)}
    for b in [3, 5, 7, 11, 13, 17, 19]:
        q = b - 1; C = comb(2 * q, q); fr = Fraction(b * C, 2 * 4 ** q)
        tag = ""
        if b in brief: tag = "brief matches" if brief[b] == fr else "BRIEF WRONG"
        say(f"   b={b:2d}: {b}*{C} / {2*4**q} = {float(fr):.5f}  {'<1' if fr < 1 else '>1'}   per-m {float(fr)**(1/(2*q)):.6f} per trit {float(fr)**(1/(4*q)):.6f}  {tag}")
        if b in brief: assert brief[b] == fr
    say("   Note: the brief's very first test 'b C(2(b-1),b-1) < 4^(b-1)' is the wrong inequality (b=3: 18 > 16 'fails' yet the rate is 0.866);")
    say("   the corrected form with 2*4^(b-1) is right, and so is every number the brief then lists for b = 3, 5, 7, 11, 13.")
    say("   Brief's 'q > b^2/pi' heuristic: wrong constant (C/4^q ~ 1/sqrt(pi q) gives b/(2 sqrt(pi q)) < 1, i.e. q > b^2/(4 pi)),")
    say("   and the zero-carry window q <= b-1 is not where the story ends: see P0.4 / E3.")
    say("P0.4  carries are NOT a ceiling. Rigorous bound: E~_2q(D_m) <= R_q^m, R_q = max_a sum_{j=a mod b} C(2q,j).")
    say("      Filter bound (proved in E3): R_q <= (4^q/b)(1 + (b-1) cos(pi/b)^(2q)), so b R_q / 2^(2q+1) -> 1/2 < 1 for EVERY odd b.")
    for b in [3, 5, 7, 11, 13]:
        best = min(((rate_m(b, q, Rq(b, q)), q) for q in range(1, 200)))
        bestpf = min(((rate_m(b, q, pf(b, q)), q) for q in range(1, 60)))
        say(f"   b={b:2d}: best q (proved, R_q) = {best[1]:3d}, per-m {best[0]:.6f}, per trit {math.sqrt(best[0]):.6f} | "
            f"with exact PF eigenvalue: q={bestpf[1]}, per trit {math.sqrt(bestpf[0]):.6f}")
    say("P0.5  base 3 floor: for every q, lambda_q >= 4^q/3 (pigeonhole on classes mod 3^m), so the L^2q half-way rate is")
    say("      >= (1/2)^(1/2q) per m; for q >= 3 that is >= 2^(-1/6) = 0.8909 > 0.8660. Exact rates:")
    for q in range(1, 9):
        lam = pf(3, q); r = rate_m(3, q, lam); assert lam >= 4 ** q / 3 - 1e-9
        say(f"     q={q}: lambda={lam:.4f}  4^q/3={4**q/3:.4f}  per-m {r:.6f}  per trit {math.sqrt(r):.6f}")
        if q >= 3: assert r > math.sqrt(3) / 2
    say("   -> min over q is sqrt(3)/2 per m, attained at q = 1 and q = 2 only (tie: 18/32 = (6/8)^2).")


# ================================================================ shared: Cantor set, logs, primitive maxima
def powtable(g, M, N):
    """g^t mod M for t = 0..N-1 (int64), by doubling"""
    arr = np.array([1], dtype=np.int64)
    while len(arr) < N:
        f = pow(g, len(arr), M)
        arr = np.concatenate([arr, (arr * f) % M])  # M < 2^31 so products fit
    return arr[:N]

def Cset(p, s, D=(0, 1), first=(1,)):
    """{x mod p^s : digit 0 in `first`, digits 1..s-1 in D}"""
    v = np.array(first, dtype=np.int64)
    for i in range(1, s):
        v = (v[:, None] + np.array(D, dtype=np.int64)[None, :] * p ** i).reshape(-1)
    return v

def prim_max(p, s, D=(0, 1), first=(1,), gen=None, order=None):
    """max over p not| h of |F_s(h)| / |E_s|, F_s(h) = sum_{n in E_s} e(h n / order); n <-> gen^n mod p^s"""
    M = p ** s
    tab = powtable(gen, M, order)
    pos = np.full(M, -1, dtype=np.int64); pos[tab] = np.arange(order)
    C = Cset(p, s, D, first); idx = pos[C]; assert (idx >= 0).all()
    ind = np.zeros(order); ind[idx] = 1.0
    F = np.abs(np.fft.fft(ind)); h = np.arange(order)
    prim = (h % p) != 0
    k = int(np.argmax(np.where(prim, F, -1)))
    return F[k] / len(C), k

def M3(s):   # base 3, folded: n = 2j, 4^j mod 3^s, frequencies mod 3^(s-1)
    if s == 1: return 1.0, 0
    return prim_max(3, s, gen=4, order=3 ** (s - 1))

def B278(s):
    return math.sqrt(2 / 3) * (3 / 4) ** ((s // 2) / 2)

# ================================================================ E1
def unitsC(m):     # C_m as residues mod 3^m: 1 + sum_{i=1}^{m-1} eps_i 3^i
    return Cset(3, m)

def Gfun3(m, u):   # G_m(u) = prod_{i<m} (1 + e(u 3^i / 3^m)), vectorised over u
    u = np.asarray(u, dtype=np.int64); G = np.ones(u.shape, dtype=complex)
    for l in range(1, m + 1):
        G *= 1 + np.exp(2j * np.pi * (u % 3 ** l) / 3 ** l)
    return G

def local_energy(j, power=2):
    """max over units beta of W_j(beta) = sum_{A in C_j} |G_j(beta A^-1)|^power, via correlation in log_4 coordinates"""
    M = 3 ** j; N = 3 ** (j - 1)
    u = powtable(4, M, N)
    g = np.ones(N)
    for l in range(1, j + 1):
        g *= 4 * np.cos(np.pi * (u % 3 ** l) / 3 ** l) ** 2
    g = g ** (power // 2)
    pos = np.zeros(M, dtype=np.int64); pos[u] = np.arange(N)
    L = (-pos[unitsC(j)]) % N                     # logs of A^-1
    ind = np.zeros(N); ind[L] = 1.0
    W = np.fft.irfft(np.fft.rfft(g) * np.conj(np.fft.rfft(ind)), n=N)   # W[e] = sum_t ind[t] g[e+t]
    e = int(np.argmax(W))
    direct = math.fsum(g[(e + L) % N])
    assert abs(direct / W[e] - 1) < 1e-8
    return direct, e, W

def E1():
    section("E1")
    say("E1.1  Route 1A (carry-DP L^2q on the half-way split): see P0.5. Base 3 is floored at sqrt(3)/2 per m = 0.930605 per trit")
    say("      for EVERY q: q = 1, 2 tie, q >= 3 strictly worse (lambda_q >= 4^q/3 gives >= 2^(-1/2q) per m). PROVED.")
    say("      Constant, not rate: L^4 beats L^2 by exactly 2^(-1/4) in base 3 (unit energies 2*18^(m-1) vs 2*6^(m-1)):")
    for m in range(1, 9):
        l2 = math.sqrt(2 ** (m + 1) * 2 * 6 ** (m - 1)) / 4 ** m
        l4 = 2 * (2 ** (m - 1)) ** 0.75 * (2 * 18 ** (m - 1)) ** 0.25 / 4 ** m
        assert abs(l4 / l2 - 2 ** -0.25) < 1e-12
    say(f"      checked m = 1..8: (L^4 bound)/(L^2 bound) = 2^(-1/4) = {2**-0.25:.6f}")

    say("")
    say("E1.2  Route 1B, bilinear form on s = 2m.  M[A,B] = e(beta A^-1 B / 3^m), A in C_m (2^(m-1) rows), B in D_m (2^m cols).")
    say("      F_2m = u^T M v with u_A = chi(A), v = all-ones.  Quantities, max over all units beta (m <= 8):")
    say("      m | sigma_max/3^(m/2) | sigma_max/2^(m/2) | Tr((MM*)^2)/8^m | Tr/9^m | ||Mv||^2/unit-energy | ||Mv||^2/(4^m/2) | max_u N_m(u) (unit u) | max_u N(u) all u")
    rows = []
    for m in range(1, 9):
        Q = 3 ** m; C = unitsC(m); Bs = Dm(3, m)
        Ainv = np.array([pow(int(a), -1, Q) for a in C], dtype=np.int64)
        betas = [b for b in range(1, Q) if b % 3]
        best = dict(sig=0, tr=0, mv=0)
        Gall = Gfun3(m, np.arange(Q)); G2 = np.abs(Gall) ** 2
        for beta in betas:
            ph = (beta * Ainv[:, None] % Q) * Bs[None, :] % Q
            Mx = np.exp(2j * np.pi * ph / Q)
            sig = np.linalg.norm(Mx, 2)
            MM = Mx @ Mx.conj().T
            tr = float(np.sum(np.abs(MM) ** 2))
            dif = (beta * (Ainv[:, None] - Ainv[None, :])) % Q
            tr2 = float(np.sum(G2[dif]))
            assert abs(tr / tr2 - 1) < 1e-9          # Tr((MM*)^2) = sum_{A,A'} |G_m(beta(A^-1 - A'^-1))|^2
            mv = float(np.sum(G2[(beta * Ainv) % Q]))
            best['sig'] = max(best['sig'], sig); best['tr'] = max(best['tr'], tr); best['mv'] = max(best['mv'], mv)
            if beta == 1:
                cnt = np.bincount(dif.reshape(-1), minlength=Q)
                uu = np.arange(Q); Nunit = int(cnt[uu % 3 != 0].max()); Nall = int(cnt[1:].max())
                # shell decomposition for beta = 1
                vA = np.zeros(dif.shape, dtype=int); d = dif.copy(); z = d == 0; vA[z] = m
                for jj in range(1, m):
                    mask = (~z) & (d % 3 ** jj == 0); vA[mask] = jj
                shells = [float(np.sum(G2[dif][vA == jj])) / 8 ** m for jj in range(1, m + 1)]
        unitE = 2 * 6 ** (m - 1)
        say(f"      {m} | {best['sig']/3**(m/2):.4f} | {best['sig']/2**(m/2):.4f} | {best['tr']/8**m:.4f} | {best['tr']/9**m:.4f} | "
            f"{best['mv']/unitE:.4f} | {best['mv']/(4**m/2):.4f} | {Nunit} (vs (4/3)^m={(4/3)**m:.2f}) | {Nall}")
        rows.append((m, best, shells))
        assert best['sig'] <= 3 ** (m / 2) + 1e-9 and best['sig'] >= 2 ** (m / 2) - 1e-9
    say("      Shell profile of Tr((MM*)^2)/8^m by j = v_3(A - A') (beta = 1); j = m is the diagonal = 1/2 exactly:")
    for m, b, sh in rows[3:]:
        say(f"        m={m}: " + " ".join(f"j{jj}:{x:.3f}" for jj, x in zip(range(1, m + 1), sh)))
        assert abs(sh[-1] - 0.5) < 1e-12
    say("      PROVED facts used in the write-up:")
    say("       (a) sigma_max >= ||M||_F / sqrt(rank) >= 2^(m/2): the operator-norm route can never beat 2^(-1/4) per trit = 0.8409.")
    say("       (b) Tr((MM*)^2) >= diagonal = 2^(m-1) 4^m = 8^m/2.")
    say("       (c) the honest unconditional bound: for fixed A, A' -> u is injective, so Tr <= 2^(m-1) * (sum_u |G_m(u)|^2) = 12^m/2 > 9^m: useless.")
    say("       (d) v = all-ones, so ||Mv|| is the real object; ||Mv|| <= sigma ||v|| only loses. ||Mv||^2 = W_m(beta) is exactly Build 278's")
    say("           sum_A |G_m(beta A^-1)|^2, and 278 bounded it by the unit energy 2*6^(m-1).")

    say("")
    say("E1.3  Where the room is: triangle-inequality value T(split) = max_h sum_{A in C_(k+1)} |sum_{B in D_(s-k-1)} chi(A + 3^(k+1) B)| / |E_s|")
    for s in [10, 12]:
        Q = 3 ** s; N = 3 ** (s - 1)
        u = powtable(4, Q, N); pos = np.zeros(Q, dtype=np.int64); pos[u] = np.arange(N)
        C = Cset(3, s); logs = pos[C]
        Mexact, hstar = M3(s)
        if s == 10: hs = [h for h in range(1, N) if h % 3]
        else:
            rng = np.random.default_rng(279); hs = sorted(set([hstar] + [int(x) for x in rng.integers(1, N, 1500) if x % 3]))
        out = []
        for kp1 in range(1, s):
            m = s - kp1
            # C ordered with digit 0 fastest: index = sum eps_i 2^(i-1); bottom kp1 digits = low bits
            nA = 2 ** (kp1 - 1); nB = 2 ** m
            vals = []
            for h0 in range(0, len(hs), 400):
                hh = np.array(hs[h0:h0 + 400], dtype=np.int64)
                ch = np.exp(2j * np.pi * ((hh[:, None] * logs[None, :]) % N) / N)
                ch = ch.reshape(len(hh), nA, nB)    # Cset: top digits vary fastest -> (bottom A, top B)
                vals.append(np.abs(ch.sum(axis=2)).sum(axis=1).max())
            out.append((kp1, max(vals) / 2 ** (s - 1)))
        say(f"   s={s} (exact M_s = {Mexact:.4f}{', h sample of '+str(len(hs)) if s==12 else ', all primitive h'}):  " +
            "  ".join(f"k+1={k}:{v:.3f}" for k, v in out))
    say("      (k+1 = s: no split, T = 1. k+1 = 1: T = M_s exactly.) The half-way value is what Build 278 bounds; everything")
    say("      below it lives in splits where B is longer than A and multiplication is no longer addition.")

    say("")
    say("E1.4  Unbalanced split (m > s/2) inside the energy framework: moving one trit from A to B multiplies the Holder bound")
    say("      by (6 lambda_q / 4^q)^(1/2q) >= 2^(1/2q) > 1 (lambda_q >= 4^q/3), even if the quadratic phase cost nothing. PROVED.")
    for q in [1, 2, 3, 4]:
        lam = pf(3, q); say(f"      q={q}: factor per trit moved = {(6*lam/4**q)**(1/(2*q)):.4f}")
    say("      The brief's square-term phase, checked at the brief's edge 3(k+1) = s, log_4(1 + 3^(k+1) w) / 3^k = kappa (w - 3^(k+1) w^2 / 2) mod 3^m,")
    say("      kappa a unit, m = s - k - 1 (asserted for every w mod 3^m):")
    for st in [9, 12, 15]:
        kp1 = -(-st // 3)                  # smallest k+1 with 3(k+1) >= s; at equality the cubic term 3^(3k+2) w^3 = 3^(3k+2) w mod 3^s folds into the linear term
        m = st - kp1; Q = 3 ** st; N = 3 ** (st - 1)
        tab = powtable(4, Q, N); pos = np.zeros(Q, dtype=np.int64); pos[tab] = np.arange(N)
        w = np.arange(3 ** m, dtype=np.int64)
        f = pos[(1 + 3 ** kp1 * w) % Q]; assert np.all(f % 3 ** (kp1 - 1) == 0)
        f = (f // 3 ** (kp1 - 1)) % 3 ** m
        inv2 = pow(2, -1, 3 ** m)
        Lq = (w - (3 ** kp1 % 3 ** m) * (w * w % 3 ** m) % 3 ** m * inv2) % 3 ** m
        kappa = int(f[1]) * pow(int(Lq[1]), -1, 3 ** m) % 3 ** m
        assert kappa % 3 and np.all((kappa * Lq) % 3 ** m == f)
        lin = np.all((int(f[1]) * w) % 3 ** m == f)
        say(f"        s={st}: k+1={kp1}, m={m}: quadratic law exact; pure linear law {'holds' if lin else 'FAILS'} (as expected for m > k+1)")

    say("")
    say("E1.5  Local energy W*_j = max_beta sum_{A in C_j} |G_j(beta A^-1)|^2 and V*_j (4th powers), exact-in-float, all units beta")
    say("      j | W*_j | /unit-energy 2*6^(j-1) | /(4^j/2) | V*_j/(2*18^(j-1)) | V*_j/4^(2j) | M_s bound at s=2j from W*_j | exact M_2j")
    LE = {}
    for j in range(1, 17):
        W, e, _ = local_energy(j, 2); V, e4, _ = local_energy(j, 4)
        LE[j] = (W, V)
        bnd = math.sqrt(2 ** (j + 1) * W) / 4 ** j
        ex = M3(2 * j)[0] if 2 * j <= 16 else float('nan')
        if 2 * j <= 16: assert bnd >= ex - 1e-9
        say(f"      {j:2d} | {W:.6e} | {W/(2*6**(j-1)):.5f} | {W/(4**j/2):.4f} | {V/(2*18**(j-1)):.5f} | {V/16**j:.4f} | {bnd:.5f} | {ex:.5f}")
    with open(os.path.join(RAW, "local_energy.txt"), "w") as f:
        for j, (W, V) in LE.items(): f.write(f"{j} {W!r} {V!r}\n")
    say("      -> W*_j / (4^j/2) stays O(1)-ish while W*_j / unit-energy falls like (2/3)^j: 278 paid (3/2)^j for extending A to all units.")

# ================================================================ E2
_EXACT_M = {}
def exact_M_table(smax=16):
    if not _EXACT_M:
        for s in range(2, smax + 1): _EXACT_M[s] = M3(s)[0]
    return _EXACT_M

_LE = {}
def load_local_energy():
    if not _LE:
        fn = os.path.join(RAW, "local_energy.txt")
        if not os.path.exists(fn):
            for j in range(1, 17): _LE[j] = (local_energy(j, 2)[0], local_energy(j, 4)[0])
        else:
            for line in open(fn):
                j, W, V = line.split(); _LE[int(j)] = (float(W), float(V))
    return _LE

def B_star(s, mode):
    """proved / computer-assisted upper bound on M_s.
       mode '278': Build 278 formula.  mode 'CA': min of 278, L^4 unit formula, local-energy L^2 / L^4, exact table (s<=16)."""
    b = B278(s)
    if mode == '278': return b
    if mode == 'P': return b / math.sqrt(2)     # one residue class mod 3: PROVED by hand (j = 1 local energy)
    m = s // 2
    cands = [b, 2 ** -0.25 * b]                       # L^4 with exact unit energy 2*18^(m-1): PROVED
    LE = load_local_energy()
    j = min(m, max(LE))
    if j >= 1:
        W, V = LE[j]
        cands.append(math.sqrt(2 ** (m + 1) * 6 ** (m - j) * W) / 4 ** m)
        cands.append(2 * (2 ** (m - 1)) ** 0.75 * (18 ** (m - j) * V) ** 0.25 / 4 ** m)
    if s <= 16: cands.append(exact_M_table()[s])
    return min(cands) * SAFE

class Kern:
    """sums over h' <= X of w(h')/h', w(h') = |sin(pi h'/p)| [3 not| h'], period p = 3^e; exact prefix to X0, Abel tail"""
    X0 = 2_000_000
    def __init__(self, p):
        self.p = p
        h = np.arange(1, self.X0 + 1, dtype=np.float64)
        w = np.abs(np.sin(np.pi * (np.arange(1, self.X0 + 1) % p) / p)) * ((np.arange(1, self.X0 + 1) % 3) != 0)
        self.pref = np.concatenate([[0.0], np.cumsum(w / h)])
        per = w[:p] if p <= self.X0 else None
        self.c = float(np.sum(np.abs(np.sin(np.pi * np.arange(1, p + 1) / p)) * (np.arange(1, p + 1) % 3 != 0))) / p
        P = np.cumsum(w[:p] - self.c); self.Pmax = float(np.max(np.abs(P))) + 1e-12
        self.cnt_frac = 1.0
    def S(self, X):
        X = int(X)
        if X <= self.X0: return float(self.pref[X]) * SAFE
        return (float(self.pref[self.X0]) + self.c * math.log(X / self.X0) + 2 * self.Pmax / (self.X0 + 1)) * SAFE

class Sin2:
    """bound on sum_{h > H} sin^2(pi h / 3^g) / h^2 <= 1/(2H) + 2 P2 / H^2"""
    def __init__(self, g):
        p = 3 ** g; w = np.sin(np.pi * np.arange(1, p + 1) / p) ** 2
        self.P2 = float(np.max(np.abs(np.cumsum(w - 0.5)))) + 1e-12
    def tail(self, H): return 1 / (2 * H) + 2 * self.P2 / H ** 2

_K = {}
def kern(p):
    if p not in _K: _K[p] = Kern(p)
    return _K[p]

def rel_error(r, g, variant):
    """proved bound on |Delta(r,g)| / main term, main = 2^(r-1) (2/3)^g"""
    R = r + g
    if variant == 'V0':      # Build 278 exactly
        return B278(r + 1) * (1 + (R - 1) * math.log(3)) * 3 ** g
    mode = {'V4': 'CA', 'V3P': 'P'}.get(variant, '278')
    lnQ = (R - 1) * math.log(3)
    Qhalf_log = lnQ - math.log(2)
    tower = variant in ('V2', 'V3', 'V3P', 'V4')
    use_tail = variant in ('V3', 'V3P', 'V4')
    Bs = [B_star(R - v if tower else r + 1, mode) for v in range(g)]
    s2 = Sin2(g)
    def core(H):        # H given as float (may be astronomically large); counts via logs
        tot = 0.0
        for v in range(g):
            K = kern(3 ** (g - v)); X = H / 3 ** v
            Xi = min(X, 1e300)
            if X <= K.X0: Sv = K.S(X)
            else: Sv = (float(K.pref[K.X0]) + K.c * (math.log(X) - math.log(K.X0)) + 2 * K.Pmax / (K.X0 + 1)) * SAFE
            extra = 2 * (1 - 2 / math.pi) * X * math.exp(-lnQ)     # count/Q term
            tot += Bs[v] * (2 / (math.pi * 3 ** v) * Sv + extra)
        return tot * 3 ** g
    def tail(H):
        return 3 ** g * math.sqrt(math.exp((R - 1) * math.log(1.5)) * (s2.tail(H) / 2))
    Hmax = math.exp(Qhalf_log)
    if not use_tail:
        return core(Hmax)
    best = core(Hmax)
    lo, hi = 0.0, Qhalf_log
    for k in range(400):
        lh = lo + (hi - lo) * k / 399
        H = math.exp(lh)
        if H < 1: continue
        best = min(best, core(H) + tail(H))
    return best

def first_cert(g, variant, rmax=260):
    ok = [rel_error(r, g, variant) <= 0.5 for r in range(1, rmax + 1)]
    for r0 in range(1, rmax + 1):
        if all(ok[r0 - 1:]): return r0
    return None

def E2():
    section("E2")
    say("E2.1  folding n = 2j onto Z/3^(R-1): exact identity Delta = (1/Q) sum_{3^g not| h mod Q} F(h) conj(S~(h)), Q = 3^(R-1),")
    say("      S~(h) = sum_{j < 3^(r-1)} e(hj/Q).  Checked exactly against the direct count for r + g <= 12:")
    for r, g in [(4, 1), (5, 2), (6, 3), (8, 2), (9, 3), (10, 1), (11, 1)]:
        R = r + g; Q = 3 ** (R - 1)
        tab = powtable(4, 3 ** R, Q); pos = np.zeros(3 ** R, dtype=np.int64); pos[tab] = np.arange(Q)
        J = pos[Cset(3, R)]
        direct = int(np.sum(J < 3 ** (r - 1)))
        ind = np.zeros(Q); ind[J] = 1
        F = np.fft.fft(ind)                     # sum_j e(-hj/Q)
        jj = np.arange(3 ** (r - 1)); blk = np.zeros(Q); blk[jj] = 1; S = np.fft.fft(blk)
        h = np.arange(Q); keep = (h % 3 ** g) != 0
        val = float(np.real(np.sum(F[keep] * np.conj(S[keep])))) / Q
        main = Fraction(2 ** (R - 1), 3 ** g)
        assert abs(direct - float(main) - val) < 1e-6
        say(f"      r={r} g={g}: count {direct}, main {float(main):.3f}, Delta {direct-float(main):+.3f}, identity gives {val:+.3f}")
    say("E2.2  kernel ingredients (PROVED in the write-up): 1/sin(pi x) <= 1/(pi x) + (1 - 2/pi) on (0, 1/2];")
    xs = np.linspace(1e-6, 0.5, 2_000_001); f = 1 / np.sin(np.pi * xs) - 1 / (np.pi * xs)
    assert np.all(np.diff(f) > -1e-12) and abs(f[-1] - (1 - 2 / math.pi)) < 1e-12
    say(f"      grid check: 1/sin(pi x) - 1/(pi x) increasing, max {f[-1]:.6f} = 1 - 2/pi")
    for g in range(1, 6):
        K = kern(3 ** g)
        say(f"      g={g}: |sin(pi h/3^g)| weight on 3 not| h: mean c = {K.c:.6f} (vs 1 in Build 278), partial-sum swing {K.Pmax:.4f}")
    say("E2.3  the ladder of improvements: first r0(g) from which the proved |Delta| <= (1/2) * main term, and stays so to r = 260")
    say("      V0 = Build 278 (max x kernel mass, 1 + (R-1) ln 3)")
    say("      V1 = fold mod 3^(R-1) + sharp kernel (1/(pi x) + 0.3634, sin weights, 3^g | h dropped), still max over levels")
    say("      V2 = V1 + level tower per shell v = v_3(h): level R - v gets its own bound B(R - v)")
    say("      V3 = V2 + exact-energy square-root tail for |h| > H (optimised H)")
    say("      V3P = V3 + one-class energy (A^-1 = 1 mod 3, |G(-u)| = |G(u)|): B278/sqrt2, all PROVED by hand")
    say("      V4 = V3 + COMPUTER-ASSISTED M-bounds: exact M_s (s <= 16), local energy W*_j (j <= 16), L^4 constant 2^(-1/4)")
    res = {}
    for var in ['V0', 'V1', 'V2', 'V3', 'V3P', 'V4']:
        res[var] = [first_cert(g, var) for g in range(1, 6)]
        say(f"      {var}: r0(g=1..5) = {res[var]}")
    assert res['V0'] == [85, 103, 121, 139, 155]
    say("      V0 reproduces Build 278's 85, 103, 121, 139, 155 exactly.")
    say("E2.4  proved relative error at the exact-data rows (g = 1), measured |Delta|/main from Build 278 for scale:")
    meas = {9: 0.0065, 11: 0.0016, 13: 0.0004, 14: 0.0008, 15: 0.0010}
    for r in [9, 11, 13, 14, 15, 20, 30, 40]:
        say(f"      r={r:2d}: V0 {rel_error(r,1,'V0'):8.3f}  V3 {rel_error(r,1,'V3'):8.3f}  V3P {rel_error(r,1,'V3P'):8.3f}  V4 {rel_error(r,1,'V4'):8.4f}" +
            (f"   measured |Delta|/main {1.5*meas[r]:.4f}" if r in meas else ""))
    say("E2.5  uniform range: with the tower, the error is 3^g B(R) x (linear in R); B(R) ~ (3/4)^(R/4) gives o(main) iff")
    c_old = math.log(4 / 3) / (4 * math.log(3)); c_new = (math.log(4 / 3) / 4) / (math.log(3) - math.log(4 / 3) / 4)
    say(f"      g <= c r with c < {c_new:.5f} (Build 278: {c_old:.5f}).")
    with open(os.path.join(RAW, "E2_r0.txt"), "w") as fo:
        for var in res: fo.write(f"{var} {res[var]}\n")

# ================================================================ E3
def ordp(p, a=2):
    k, x = 1, a % p
    while x != 1: x = x * a % p; k += 1
    return k

def best_q(p, qmax=400):
    return min(((rate_m(p, q, Rq(p, q)), q) for q in range(1, qmax)))

def E3():
    section("E3")
    say("E3.1  every odd prime base, digits {0,1}: proved per-trit rate from L^2q with R_q (max residue-class binomial mass)")
    say("      p | ord_p(2) | 2^ord != 1 mod p^2 | best q | per-m theta | per-trit rate | filter q* (proves <1) | uniform slope c_p | zero-carry q=p-1 ratio")
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
        o = ordp(p); good = pow(2, o, p * p) != 1; assert good
        th, q = best_q(p)
        # filter bound check: R_q <= (4^q/p)(1 + (p-1) cos(pi/p)^(2q))
        for qq in range(1, 120):
            assert Rq(p, qq) <= (4 ** qq / p) * (1 + (p - 1) * math.cos(math.pi / p) ** (2 * qq)) * (1 + 1e-12)
        qstar = next(qq for qq in range(1, 10 ** 5) if (p - 1) * math.cos(math.pi / p) ** (2 * qq) < 1)
        ts = math.sqrt(th); c = -math.log(ts) / (math.log(p) + math.log(ts))
        zc = Fraction(p * comb(2 * (p - 1), p - 1), 2 * 4 ** (p - 1))
        say(f"      {p:2d} | {o:2d} | {good} | {q:3d} | {th:.6f} | {ts:.6f} | {qstar:4d} | {c:.5f} | {float(zc):.4f}")
    say("      filter bound R_q <= (4^q/p)(1 + (p-1)cos(pi/p)^(2q)) asserted for q < 120 and every p listed.")

    say("E3.2  measured primitive maxima vs the proved bound M_s <= 2^(1/2q) theta_q^floor(s/2) (best q per s)")
    for p, smax in [(3, 14), (5, 10), (7, 8), (11, 7), (13, 7)]:
        o = ordp(p); g0 = pow(2, o)
        line = []
        for st in range(2, smax + 1):
            Mm, _ = prim_max(p, st, gen=g0 % p ** st, order=p ** (st - 1))
            m = st // 2
            bnd = min(2 ** (1 / (2 * q)) * rate_m(p, q, Rq(p, q)) ** m for q in range(1, 200))
            assert Mm <= bnd + 1e-9, (p, st, Mm, bnd)
            line.append(f"s={st}:{Mm:.3f}/{min(bnd,9.99):.3f}")
        say(f"      base {p:2d}: " + "  ".join(line))
    say("      (measured / proved; every proved value is >= measured, asserted.)")
    say("      Base 13 {0,1} decays in reality (above) and the carry-DP bound proves it (q = 33, 0.99666 per trit): no ceiling at b = 11.")

    say("E3.3  base 5, digits {0,1,2}: two-coset proof.  Unit L^2 energy of G_m (digits 0,1,2): 15^m - 9*15^(m-1) = 6*15^(m-1)")
    for m in range(1, 7):
        G = Gm_all(5, m, (0, 1, 2)); u = np.arange(5 ** m)
        un = float(np.sum(np.abs(G[u % 5 != 0]) ** 2)); assert abs(un / (6 * 15 ** (m - 1)) - 1) < 1e-10
    say("      checked m = 1..6.  Bound: M_s <= (3 sqrt12 / (2 sqrt45)) (sqrt45/9)^floor(s/2) = 0.7746 * 0.74536^m (0.86334 per trit).")
    line = []
    for st in range(2, 10):
        Mm, _ = prim_max(5, st, D=(0, 1, 2), first=(1, 2), gen=2, order=4 * 5 ** (st - 1))
        bnd = 3 * math.sqrt(12) / (2 * math.sqrt(45)) * (math.sqrt(45) / 9) ** (st // 2)
        assert Mm <= bnd + 1e-12
        line.append(f"s={st}:{Mm:.4f}/{bnd:.4f}")
    say("      " + "  ".join(line))
    say("      block law check, base 5 {0,1,2}: |E_(r+g) & [0,P_r)| vs 2*3^(r-1)*(3/5)^g")
    for r, g in [(3, 1), (4, 1), (5, 1), (4, 2), (5, 2), (6, 1)]:
        R = r + g; P = 4 * 5 ** (R - 1); tab = powtable(2, 5 ** R, P)
        x = tab.copy(); okk = np.ones(P, bool)
        for i in range(R):
            d = x % 5; okk &= (d <= 2); x //= 5
        okk &= (tab % 5 != 0)
        cnt = int(np.sum(okk[:4 * 5 ** (r - 1)])); main = 2 * 3 ** (r - 1) * (3 / 5) ** g
        assert int(np.sum(okk)) == 2 * 3 ** (R - 1)
        say(f"        r={r} g={g}: count {cnt}, main {main:.2f}, ratio {cnt/main:.4f}")

def CTRL():
    section("CTRL")
    say("Base 4 #406: 2 is not a unit mod 4^s; there is no cyclic unit group for n -> 2^n to walk, no characters, nothing to bound.")
    say("   (2^n mod 4^s = 0 for n >= 2s; the survivor proportion tends to 1.)  The engine is silent: PASSED.")
    for s_ in range(1, 6):
        surv = [n for n in range(0, 200) if all(((2 ** n) // 4 ** i) % 4 in (0, 1) for i in range(s_))]
        assert all(n in surv for n in range(2 * s_, 200))
    say("   checked: every n >= 2s survives s base-4 digits, s = 1..5.")
    say("Base 5 {0,1} (|D|^2 = 4 < 5): Build 278's L^2 engine fails, the L^8 / L^10 engine works: PROVED decay 0.97639 per trit (E3.1).")
    say("Base 5 {0,1,2} two-coset: PROVED 0.86334 per trit (E3.3).")
    say("Base 7 {0,1} (4 < 7, 2 has index 2 mod 7^s): C_s sits in 1 + 7Z, which <2^3> covers; PROVED 0.98824 per trit (E3.1).")
    say("Collatz multiplicative-character twin: not applicable. In base 2 the only proper digit restrictions are {0} or {1},")
    say("   which leave one residue per level; there is no Cantor set for the engine to act on.")

SECS = {"P0": P0, "E1": E1, "E2": E2, "E3": E3, "CTRL": CTRL}
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ALL"
    names = list(SECS) if which == "ALL" else [which]
    os.makedirs(RAW, exist_ok=True)
    for n in names:
        OUT.clear(); t0 = time.time(); SECS[n]()
        say(f"[{n} done in {time.time()-t0:.1f}s]")
        with open(os.path.join(RAW, f"{n}.txt"), "w") as f: f.write("\n".join(OUT) + "\n")
