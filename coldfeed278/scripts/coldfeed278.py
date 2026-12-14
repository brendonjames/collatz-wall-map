# Build 278: cold-feed slice, post-seam coalescence, block equidistribution of E_{r+g}.
# Run: python3 -I scripts/coldfeed278.py <P0|E1|E2|E3|CTRL|ALL>   (needs numpy)
# Every assert is a checked claim.  Exact integers everywhere except the float FFTs in E3
# (which are cross-checked by direct fsum evaluation and by an exact F_q transform).
import sys, os, math, time
import numpy as np
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "..", "raw")
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s)
def section(name):
    say(""); say("=" * 78); say(f"SECTION {name}"); say("=" * 78)

# ---------------------------------------------------------------- machines
# All maps act on numerators N of y = N/d (d odd).  d = 1: integers.  Parity of y = parity of N.
#   T3 : N -> N/2 | (3N+d)/2         (3x+1 on y = N/d)
#   T5 : N -> N/2 | (5N+d)/2
#   B3 : state machine of Build 235 (cooling step (y+1)/2 after a 3x+1-type step)
#   HALF: N -> N >> 1 (floor), the plain wire
BIG = 1 << 60
def run(mach, N0, tmax, d=1, keep=(), use_obj=False):
    """Return parity matrix P[x, t] for t = 0..tmax, plus dict t -> (values, states) at times in keep."""
    if use_obj:
        y = np.array([int(v) for v in N0], dtype=object)
    else:
        y = np.array(N0, dtype=np.int64)
    s = np.zeros(len(N0), dtype=np.int8)
    par = np.zeros((len(N0), tmax + 1), dtype=np.uint8)
    snap = {}
    for t in range(tmax + 1):
        odd = (y % 2 == 1) if use_obj else ((y & 1) == 1)
        par[:, t] = odd.astype(np.uint8)
        if t in keep:
            snap[t] = (y.copy(), s.copy())
        if t == tmax: break
        if mach == "HALF":
            y = y // 2
        elif mach == "T3":
            y = np.where(odd, (3 * y + d) // 2, y // 2)
        elif mach == "T5":
            y = np.where(odd, (5 * y + d) // 2, y // 2)
        elif mach == "B3":
            hot = odd & (s == 0); cool = odd & (s == 1)
            y = np.where(hot, (3 * y + d) // 2, np.where(cool, (y + d) // 2, y // 2))
            s = hot.astype(np.int8)
        if not use_obj:
            assert np.abs(y).max() < BIG, "int64 overflow risk"
    return par, snap

def T3i(y, d=1): return (3 * y + d) // 2 if y & 1 else y // 2
def T5i(y, d=1): return (5 * y + d) // 2 if y & 1 else y // 2

# ---------------------------------------------------------------- Boolean tools
def anf(f):
    g = np.array(f, dtype=np.uint8).copy(); n = int(round(math.log2(len(g))))
    for i in range(n):
        g = g.reshape(-1, 2, 1 << i); g[:, 1, :] ^= g[:, 0, :]; g = g.reshape(-1)
    return g
POPC = {}
def popc(n):
    if n not in POPC:
        POPC[n] = np.array([bin(i).count("1") for i in range(1 << n)], dtype=np.int64)
    return POPC[n]
def anf_stats(f):
    n = int(round(math.log2(len(f)))); g = anf(f)
    nz = np.nonzero(g)[0]
    if len(nz) == 0: return -1, 0
    return int(popc(n)[nz].max()), int(len(nz))
def walsh(f):
    w = 1 - 2 * np.array(f, dtype=np.int64); n = int(round(math.log2(len(w))))
    for i in range(n):
        w = w.reshape(-1, 2, 1 << i); a = w[:, 0, :].copy(); b = w[:, 1, :].copy()
        w[:, 0, :] = a + b; w[:, 1, :] = a - b; w = w.reshape(-1)
    return w
def walsh_max(f):
    w = np.abs(walsh(f)); return float(w[1:].max()) / len(f), float(w[0]) / len(f)

def window_codes(par, t, m):
    sub = par[:, t:t + m].astype(np.int64)
    return (sub << np.arange(m, dtype=np.int64)).sum(axis=1)
def image_and_H2(codes):
    _, cnt = np.unique(codes, return_counts=True)
    p = cnt / cnt.sum()
    return len(cnt), float(-math.log2((p * p).sum()))

# ---------------------------------------------------------------- feeds
def ghost_cycle(n, d, steps=200):
    y = Fraction(n, d); seen = [y]
    for _ in range(steps):
        y = y / 2 if y.numerator % 2 == 0 else (3 * y + 1) / 2
        if y == seen[0]: return seen
        seen.append(y)
    return None
def feed_numerators(feed, L):
    """Seeds a in [0, 2^(L+1)) with tail bits above L copied from the feed.  Returns (numerators, d)."""
    Nbox = 1 << (L + 1)
    a = np.arange(Nbox, dtype=np.int64)
    if feed == "cold": return a, 1
    if feed == "warm": return a - Nbox, 1           # tail 1^inf: x = a - 2^(L+1), a negative integer
    n, d = feed
    r = (n * pow(d, -1, Nbox)) % Nbox               # 2-adic n/d mod 2^(L+1)
    # y = a + (n/d - r)  ->  numerator d*a + n - d*r
    return d * a + (n - d * r), d

# ================================================================ P0
def P0():
    section("P0")
    say("P0.1  {1,2} arrival-phase trap on the cold slice (3x+1, T = shortcut map)")
    # stopping times tau(x) = first t with T^t(x) = 1, for 1 <= x < 2^12
    tau = [None, 0]
    for x in range(2, 1 << 15):
        y, t = x, 0
        while y != 1: y = T3i(y); t += 1
        tau.append(t)
    tmax_box = {L: max(tau[1:1 << (L + 1)]) for L in range(4, 15)}
    say("  max arrival time tau over [1, 2^(L+1)):", {L: tmax_box[L] for L in range(4, 15)})
    assert tmax_box[11] < 300
    for L in (6, 8, 10):
        N = 1 << (L + 1)
        par, _ = run("T3", list(range(N)), 300)
        b = par[:, 300]
        chi = np.array([0] + [tau[x] & 1 for x in range(1, N)], dtype=np.uint8)
        brief = chi ^ (300 & 1)                     # the brief's chi xor (t mod 2)
        truth = np.array([0] + [1 ^ (tau[x] & 1) ^ (300 & 1) for x in range(1, N)], dtype=np.uint8)
        assert (b == truth).all()
        const = (b[1:] == b[1]).all()
        say(f"  L={L}: b~(L,300) constant on x>=1? {bool(const)} | equals brief's chi xor (t mod 2) on x>=1? "
            f"{bool((b[1:] == brief[1:]).all())} | equals 1 xor chi xor (t mod 2)? True (asserted)")
        # periodicity in t once everyone has arrived
        assert (par[:, 300] == par[:, 298]).all() and (par[1:, 300] != par[1:, 299]).all()
    say("  => past the last arrival, b~ alternates in t with period 2 and b~(x) = 1 + chi(x) + t (mod 2), x >= 1;")
    say("     the brief's sign is off by one complement (T^t(x) = 1 iff t = tau(x) mod 2).")
    say("  ANF of the arrival-parity bit chi(x) = tau(x) mod 2 (chi(0) := 0) and of b~(L, t*) on F_2^(L+1):")
    say("   L | weight(chi) | P(chi=1) on [1,2^(L+1)) | deg chi | #monomials | deg b~(even t) | deg b~(odd t)")
    for L in range(4, 15):
        N = 1 << (L + 1)
        chi = np.array([0] + [tau[x] & 1 for x in range(1, N)], dtype=np.uint8)
        dg, mc = anf_stats(chi)
        be = np.array([0] + [1 ^ (tau[x] & 1) for x in range(1, N)], dtype=np.uint8)  # t even
        bo = np.array([0] + [(tau[x] & 1) for x in range(1, N)], dtype=np.uint8)      # t odd
        de, _ = anf_stats(be); do, _ = anf_stats(bo)
        w = int(chi.sum())
        # full degree L+1 iff odd weight (top ANF coefficient = sum of all values)
        assert (dg == L + 1) == (w % 2 == 1)
        say(f"  {L:2d} | {w:6d} | {w/(N-1):.4f} | {dg:2d} | {mc:6d} | {de:2d} | {do:2d}")
    say("  (deg = L+1 exactly when the weight is odd: the top ANF coefficient is the XOR of all values.)")

    say("")
    say("P0.2  coset separation at L = 8: cold 0^inf, warm 1^inf, 76/5-tail, 251/13-tail")
    c1 = ghost_cycle(76, 5); c2 = ghost_cycle(251, 13)
    say(f"  76/5 is a T-cycle of length {len(c1)}: {[str(v) for v in c1]}")
    say(f"  251/13 is a T-cycle of length {len(c2)}: {[str(v) for v in c2]}")
    L = 8; N = 1 << (L + 1); tmax = 16 * L
    pars = {}
    for name, feed in (("cold", "cold"), ("warm", "warm"), ("76/5", (76, 5)), ("251/13", (251, 13))):
        Nn, d = feed_numerators(feed, L)
        pars[name], _ = run("T3", Nn, tmax, d=d)
    names = list(pars)
    for t in range(0, L + 1):
        assert all((pars[n][:, t] == pars["cold"][:, t]).all() for n in names)
    say(f"  t <= L: all four slices identical (asserted t = 0..{L}); b_t reads only bits 0..t.")
    def tailbit(feed, i):
        if feed == "cold": return 0
        if feed == "warm": return 1
        n, d = feed; return ((n * pow(d, -1, 1 << (i + 1))) >> i) & 1
    for name, feed in (("warm", "warm"), ("76/5", (76, 5)), ("251/13", (251, 13))):
        tb = tailbit(feed, L + 1)
        assert (pars[name][:, L + 1] == (pars["cold"][:, L + 1] ^ tb)).all()
        say(f"  t = L+1: {name}-slice = cold-slice xor tail bit x_(L+1) = {tb} (asserted: flip identity)")
    first_diff = {}
    for i, a in enumerate(names):
        for b2 in names[i + 1:]:
            ts = [t for t in range(tmax + 1) if (pars[a][:, t] != pars[b2][:, t]).any()]
            first_diff[(a, b2)] = ts[0]
            same_after = sum(1 for t in range(L + 1, tmax + 1) if (pars[a][:, t] == pars[b2][:, t]).all())
            say(f"  {a:6s} vs {b2:6s}: first differ at t = {ts[0]}; identical at {same_after} of {tmax-L} post-seam steps")
    hp, _ = run("HALF", list(range(N)), tmax)
    assert (hp[:, L + 1:] == 0).all()
    say(f"  plain halving, cold feed: identically 0 for every t >= L+1 (asserted to t = {tmax})")
    # eventual attractors
    for name, feed in (("cold", "cold"), ("warm", "warm"), ("76/5", (76, 5)), ("251/13", (251, 13))):
        Nn, d = feed_numerators(feed, L)
        cyc = {}
        for N0 in Nn.tolist():
            y = N0
            for _ in range(2000): y = T3i(y, d)
            orb = [y]; z = T3i(y, d)
            while z != y: orb.append(z); z = T3i(z, d)
            key = min(orb); cyc[key] = cyc.get(key, 0) + 1
        say(f"  {name:6s}: attractors (min numerator/d : count, cycle length) = " +
            ", ".join(f"{k}/{d}:{v}" for k, v in sorted(cyc.items())))

    say("")
    say("P0.3  exact block-discrepancy Fourier identity (r = 4,5,6; g = 1,2,3) -- see E3 for the code")
    E3_identity(check_only=True)

# ================================================================ E1 / E2
def mach_runs(L, tmax, extra=()):
    N = 1 << (L + 1)
    out = {}
    out["halving"] = run("HALF", list(range(N)), tmax)[0]
    out["B3"] = run("B3", list(range(N)), tmax)[0]
    out["3x+1"] = run("T3", list(range(N)), tmax)[0]
    out["5x+1"] = run("T5", list(range(N)), tmax, use_obj=True)[0]
    Nw, _ = feed_numerators("warm", L); out["3x+1 warm"] = run("T3", Nw, tmax)[0]
    Ng, d = feed_numerators((76, 5), L); out["3x+1 76/5"] = run("T3", Ng, tmax, d=d)[0]
    Ng, d = feed_numerators((251, 13), L); out["3x+1 251/13"] = run("T3", Ng, tmax, d=d)[0]
    return out

def E1():
    section("E1")
    say("E1.1  single-bit cold-slice invariants: ANF degree / #monomials, Walsh max |corr| (a != 0), bias")
    for L in (8, 10, 12):
        N = 1 << (L + 1)
        ts = [L, L + 1, L + 2, (3 * L) // 2, 2 * L, 4 * L, 8 * L, 16 * L, 25 * L]
        runs = mach_runs(L, 25 * L)
        say(f"  L = {L} (box 2^{L+1} = {N})")
        for name, par in runs.items():
            row = []
            for t in ts:
                f = par[:, t]; dg, mc = anf_stats(f); wm, bias = walsh_max(f)
                row.append(f"t={t}:{dg}/{mc}/{wm:.3f}")
            say(f"    {name:12s} " + "  ".join(row))
    say("  (format deg/#monomials/max Walsh correlation; deg -1 = identically 0)")

    say("")
    say("E1.2  degree trajectory across all t, L = 10: first t from which deg is eventually periodic")
    L = 10; N = 1 << (L + 1); tmax = 25 * L
    runs = mach_runs(L, tmax)
    for name, par in runs.items():
        degs = [anf_stats(par[:, t])[0] for t in range(tmax + 1)]
        # find eventual period of the whole function (not just degree)
        per, start = None, None
        for p in range(1, 120):
            ok = [t for t in range(tmax - p + 1) if not (par[:, t] == par[:, t + p]).all()]
            st = (ok[-1] + 1) if ok else 0
            if st < tmax - 2 * p:
                per, start = p, st; break
        say(f"  {name:12s} max deg {max(degs[L+1:])}, min deg (t>L) {min(degs[L+1:])}, "
            f"deg at t=L+1..L+4: {degs[L+1:L+5]}, eventual period {per} from t = {start} (t/L = {start/L if start is not None else float('nan'):.2f}), "
            f"final degrees {sorted(set(degs[-12:]))}")

    say("")
    say("E1.3  eventual phase for 3x+1 and B3 (cold), L = 4..14: attractor split, P(chi=1) on [1,2^(L+1)), degrees")
    say("      (B3 has TWO terminal 2-cycles: (1,s=0)<->(2,s=1) with parities 1,0 and (3,s=0)<->(5,s=1) with parities 1,1)")
    for mach in ("T3", "B3"):
        for L in range(4, 15):
            N = 1 << (L + 1); tmax = 1200
            par, snap = run(mach, list(range(N)), tmax + 1, keep=(tmax,))
            y, s = snap[tmax]
            vals = set(np.unique(y[1:]).tolist())
            assert vals <= ({1, 2} if mach == "T3" else {1, 2, 3, 5})
            in12 = np.isin(y[1:], [1, 2]); in35 = np.isin(y[1:], [3, 5])
            chi = np.concatenate([[0], ((y[1:] == 2)).astype(np.uint8)])   # odd-phase arrival into {1,2}
            dchi, mchi = anf_stats(chi)
            de, _ = anf_stats(par[:, tmax]); do, _ = anf_stats(par[:, tmax + 1])
            say(f"  {mach} L={L:2d}: share in {{1,2}} = {in12.mean():.4f}, in {{3,5}} = {in35.mean():.4f}; "
                f"P(chi=1 | {{1,2}}) = {chi[1:][in12].mean():.4f}; deg chi = {dchi} (L+1 = {L+1}); "
                f"deg b~ at even/odd t = {de}/{do}")

def coalesce_exact_T3(N):
    """Proved closed forms for |T(B)| and |T^2(B)|, B = [0, N), N = 2^(L+1), 3x+1."""
    O = lambda X: (X + 1) // 2 if X >= 0 else 0
    I1 = N - O((N - 2) // 3)
    up = sum(1 for y in range(N // 2, 3 * N // 2) if y % 3 == 2)   # count, checked by formula below
    S = N // 2 + up
    I2 = S - O((N // 2 - 2) // 3)
    return I1, I2
def coalesce_exact_T5(N):
    O = lambda X: (X + 1) // 2 if X >= 0 else 0
    I1 = N - O((N - 2) // 5)
    up = sum(1 for y in range(N // 2, 5 * N // 2) if y % 5 == 3 and y <= (5 * (N - 1) + 1) // 2)
    S = N // 2 + up
    I2 = S - O((N // 2 - 2) // 5)
    return I1, I2

def E2():
    section("E2")
    say("E2.1  exact local coalescence, B = [0, 2^(L+1)): true image |T^t(B)| for t = 1, 2, 3")
    say("  merge rule: T(a) = T(b), a != b  <=>  {a, b} = {x, 3x+1} with x odd   (5x+1: {x, 5x+1})")
    say("   L | 3x+1: I1/N  I2/N  I3/N (exact formula = brute force) | 5x+1: I1/N  I2/N  I3/N | B3: I1/N I2/N I3/N | halving I1/N I2/N")
    for L in range(3, 17):
        N = 1 << (L + 1)
        B = range(N)
        def imgs(f, k):
            cur = set(B); res = []
            for _ in range(k):
                cur = set(f(v) for v in cur); res.append(len(cur))
            return res
        i3 = imgs(T3i, 3); i5 = imgs(T5i, 3)
        f1, f2 = coalesce_exact_T3(N); g1, g2 = coalesce_exact_T5(N)
        assert (f1, f2) == (i3[0], i3[1]) and (g1, g2) == (i5[0], i5[1])
        # B3 on (y, s) pairs
        def b3(p):
            y, s = p
            if y & 1: return ((3 * y + 1) // 2, 1) if s == 0 else ((y + 1) // 2, 0)
            return (y // 2, 0)
        cur = set((v, 0) for v in B); ib = []
        for _ in range(3): cur = set(b3(p) for p in cur); ib.append(len(cur))
        ih = imgs(lambda v: v >> 1, 2)
        assert ih == [N // 2, N // 4]
        say(f"  {L:2d} | {i3[0]/N:.5f} {i3[1]/N:.5f} {i3[2]/N:.5f} | {i5[0]/N:.5f} {i5[1]/N:.5f} {i5[2]/N:.5f} | "
            f"{ib[0]/N:.5f} {ib[1]/N:.5f} {ib[2]/N:.5f} | {ih[0]/N:.3f} {ih[1]/N:.3f}")
    say("  limits (PROVED in build278.md): 3x+1: 5/6, 3/4 ; 5x+1: 9/10, 0.85 ; halving: 1/2, 1/4")

    say("")
    say("E2.2  window image I(L,t) = |Im Phi_(L,t,L+4)| / 2^(L+1), collision entropy H2 (bits), true image |T^t(B)|/2^(L+1)")
    for L in (6, 8, 10, 12, 14):
        N = 1 << (L + 1); m = L + 4
        tfr = [0, 0.5, 1, 1 + 1 / L, 1 + 2 / L, 1 + 3 / L, 1.5, 2, 3, 4, 4.8, 6, 8, 12, 16]
        ts = sorted(set(int(round(f * L)) for f in tfr))
        tmax = max(ts) + m
        say(f"  L = {L}, m = {m}, t in {ts}")
        runs = mach_runs(L, tmax)
        for name, par in runs.items():
            row = []
            for t in ts:
                I, H = image_and_H2(window_codes(par, t, m))
                row.append(f"{I/N:.3f}/{H:.2f}")
            say(f"    {name:12s} " + " ".join(row))
    say("  (format image-fraction / H2; H2 max = L+1)")

    say("")
    say("E2.3  monotonicity right after the seam (window image, m = L+4), and true-image curve, L = 12")
    L = 12; N = 1 << (L + 1); m = L + 4; tmax = 16 * L + m
    runs = mach_runs(L, tmax)
    for name in ("3x+1", "B3", "5x+1", "halving", "3x+1 warm", "3x+1 76/5"):
        par = runs[name]
        I = [image_and_H2(window_codes(par, t, m))[0] for t in range(0, 16 * L + 1)]
        ups = [t for t in range(1, len(I)) if I[t] > I[t - 1]]
        say(f"    {name:12s} I(t)/N at t = L-1..L+3: {[round(I[t]/N, 4) for t in range(L-1, L+4)]}; "
            f"ratio I(L+1)/I(L) = {I[L+1]/I[L]:.4f}; # of increases over t<=16L: {len(ups)}; final I = {I[-1]}")
    # true image curve for 3x+1 / 5x+1 / B3
    for mach in ("T3", "T5"):
        cur = set(range(N)); curve = []
        f = T3i if mach == "T3" else T5i
        for t in range(1, 16 * L + 1):
            cur = set(f(v) for v in cur); curve.append(len(cur))
        sel = [1, 2, 3, L, L + 1, L + 2, 2 * L, 4 * L, 5 * L, 8 * L, 16 * L]
        say(f"    true |T^t(B)|/N, {mach}: " + ", ".join(f"t={t}:{curve[t-1]/N:.4f}" for t in sel)
            + f"  (final count {curve[-1]})")
        rat = [curve[t] / curve[t - 1] for t in range(1, len(curve))]
        say(f"      step ratio at seam t=L+1: {curve[L]/curve[L-1]:.4f}; mean step ratio t=2..L: "
            f"{np.mean(rat[:L-1]):.4f}; t=L+1..2L: {np.mean(rat[L-1:2*L-1]):.4f}")
    say("  B3 true image (pairs (y, s)):")
    def b3(p):
        y, s = p
        if y & 1: return ((3 * y + 1) // 2, 1) if s == 0 else ((y + 1) // 2, 0)
        return (y // 2, 0)
    cur = set((v, 0) for v in range(N)); curve = []
    for t in range(1, 16 * L + 1):
        cur = set(b3(p) for p in cur); curve.append(len(cur))
    sel = [1, 2, 3, L, L + 1, L + 2, 2 * L, 4 * L, 8 * L, 16 * L]
    say("    " + ", ".join(f"t={t}:{curve[t-1]/N:.4f}" for t in sel) + f" (final {curve[-1]}: {sorted(cur)})")

    say("")
    say("E2.4  box-free coalescence profile c_t = |T^t([0,N))| / N at N = 2^21 (box exponent 21: t <= 21 never passes this box's seam)")
    N = 1 << 21
    for mach, a in (("3x+1", 3), ("5x+1", 5)):
        y = np.arange(N, dtype=np.int64); cs = []
        for t in range(1, 22):
            y = np.where(y & 1, (a * y + 1) >> 1, y >> 1); cs.append(len(np.unique(y)) / N)
        say(f"    {mach}: " + " ".join(f"{t+1}:{c:.4f}" for t, c in enumerate(cs)))
        say(f"      step ratios c_(t+1)/c_t: " + " ".join(f"{cs[t+1]/cs[t]:.3f}" for t in range(len(cs) - 1)))

# ================================================================ E3
def trit(x, i): return (x // 3 ** i) % 3
_EC = {}
def E_set(R):
    """E_R = {n in [0, P_R): trits 0..R-1 of 2^n mod 3^R in {0,1}} via two-of-three lifting (sorted int64)."""
    if R in _EC: return _EC[R]
    if R == 1:
        _EC[1] = np.array([0], dtype=np.int64); return _EC[1]
    prev = E_set(R - 1); P = 2 * 3 ** (R - 2); M = 3 ** R
    out = []
    for e in prev.tolist():
        k = 0
        for j in range(3):
            n = e + j * P
            if trit(pow(2, n, M), R - 1) != 2: out.append(n); k += 1
        assert k == 2
    _EC[R] = np.array(sorted(out), dtype=np.int64); return _EC[R]
def P_(R): return 2 * 3 ** (R - 1)

def prim_spectrum(s):
    """|F_s(h)| / |E_s| for h mod 3^(s-1) via FFT on j = n/2 (all n in E_s are even)."""
    E = E_set(s); assert (E % 2 == 0).all()
    Q = 3 ** (s - 1); ind = np.zeros(Q); ind[E // 2] = 1.0
    F = np.fft.fft(ind)          # sum_j ind[j] e(-hj/Q): modulus same as e(+)
    return np.abs(F) / len(E)
def exact_abs(s, h):
    E = E_set(s); Q = 3 ** (s - 1)
    ph = [((h * (n // 2)) % Q) for n in E.tolist()]
    c = math.fsum(math.cos(2 * math.pi * p / Q) for p in ph); d = math.fsum(math.sin(2 * math.pi * p / Q) for p in ph)
    return math.hypot(c, d) / len(E)

def proved_M_bound(s):
    m = s // 2
    return math.sqrt(2 / 3) * (0.75 ** (m / 2))

def E3_identity(check_only=False):
    # exact in F_q with q = 1 mod P_R, for R <= 8 ; float FFT for R <= 13
    say("  identity: |E_R & [0,P_r)| = 2^(r-1) (2/3)^g + (1/P_R) sum_{3^g not | h} F_R(h) conj(S(h)),  R = r+g")
    say("  where S(h) = sum_{n<P_r} e(hn/P_R); modes 3^g | h, h != 0 have S(h) = 0 exactly (full period).")
    cases = [(r, g) for r in (4, 5, 6) for g in (1, 2, 3)]
    for (r, g) in cases:
        R = r + g; P = P_(R); Pr = P_(r)
        E = E_set(R)
        cnt = int((E < Pr).sum())
        # exact check in F_q
        q = None
        k = 1
        while True:
            c = k * P + 1
            if c > 2 ** 20 and all(c % p for p in range(2, int(c ** 0.5) + 1)): q = c; break
            k += 1
        # generator of order P
        gq = None
        for a in range(2, 200):
            w = pow(a, (q - 1) // P, q)
            if all(pow(w, P // p, q) != 1 for p in (2, 3)): gq = w; break
        exact_ok = None
        if R <= 8:
            hs = np.arange(P, dtype=np.int64)
            wp = np.array([pow(gq, i, q) for i in range(P)], dtype=np.int64)
            Fq = np.zeros(P, dtype=np.int64); Sq = np.zeros(P, dtype=np.int64)
            for n in E.tolist():
                Fq = (Fq + wp[(hs * n) % P]) % q
            for n in range(Pr):
                Sq = (Sq + wp[(-hs * n) % P]) % q      # conj = inverse root
            keep = np.array([(h % 3 ** g) != 0 for h in range(P)])
            assert all(Sq[h] == 0 for h in range(1, P) if h % 3 ** g == 0)
            tot_all = int(sum(int(a) * int(b) % q for a, b in zip(Fq, Sq)) % q)
            tot_hi = int(sum(int(a) * int(b) % q for a, b, kk in zip(Fq, Sq, keep) if kk) % q)
            Pinv = pow(P, -1, q)
            lhs = cnt % q
            main = (len(E) * Pr) // P               # exact integer? only if 3^g | |E_R| P_r / P_R
            exact_ok = (tot_all * Pinv) % q == lhs
            # main term as rational |E_R|/3^g; check P*cnt == |E_R|*P_r + tot_hi in F_q
            exact_ok &= (P * cnt - len(E) * Pr - tot_hi) % q == 0
            assert exact_ok
        # float check
        n = np.arange(P); F = np.zeros(P, complex)
        Fv = np.fft.ifft(np.bincount(E, minlength=P).astype(float)) * P     # sum e(+hn/P)
        h = np.arange(1, P)
        S = np.where(h % 3 ** g == 0, 0, (1 - np.exp(2j * np.pi * h * Pr / P)) / (1 - np.exp(2j * np.pi * h / P)))
        rhs = 2 ** (r - 1) * (2 / 3) ** g + (Fv[1:] * np.conj(S)).sum().real / P
        err = abs(rhs - cnt)
        assert err < 1e-8
        say(f"    r={r} g={g}: count = {cnt}, main 2^(r-1)(2/3)^g = {2**(r-1)*(2/3)**g:.4f}, "
            f"Delta = {cnt - 2**(r-1)*(2/3)**g:+.4f}, float RHS error {err:.1e}"
            + (f", exact in F_{q}: {exact_ok}" if exact_ok is not None else ""))

def E3():
    section("E3")
    say("E3.0  Fourier identity check")
    E3_identity()
    say("")
    say("E3.1  primitive maxima M_s = max_{3 not | h} |F_s(h)| / |E_s|  (level tower: max over 3^g not | h at level R")
    say("      equals max_{s in [r+1, R]} M_s)   -- FFT, top value re-evaluated by fsum direct sum")
    Ms = {}
    for s in range(2, 17):
        A = prim_spectrum(s); Q = 3 ** (s - 1)
        idx = np.arange(Q); prim = (idx % 3 != 0)
        hh = int(idx[prim][np.argmax(A[prim])])
        top = exact_abs(s, hh)
        assert abs(top - A[hh]) < 1e-9
        Ms[s] = top
        rnd = math.sqrt(math.log(Q) / 2 ** (s - 1))
        kappa = -math.log(top, 3) / s
        bnd = proved_M_bound(s)
        assert top <= bnd
        say(f"    s={s:2d}: M_s = {top:.12f} at h = {hh}; proved bound sqrt(2/3)(3/4)^(floor(s/2)/2) = {bnd:.4f}; "
            f"kappa_mult = {kappa:.4f}; sqrt(ln Q/|E|) = {rnd:.4f}")
        del A
    ss = np.array(sorted(Ms)); lv = np.log(np.array([Ms[s] for s in ss]))
    fit = np.polyfit(ss[ss >= 6], lv[ss >= 6], 1)
    say(f"  fit s>=6: M_s ~ exp({fit[1]:.3f}) * {math.exp(fit[0]):.4f}^s ; proved rate (3/4)^(1/4) = {0.75**0.25:.4f}; "
        f"random-set rate 2^(-1/2) = {2**-0.5:.4f}")

    say("")
    say("E3.2  the proof's engine, checked numerically: above the half-way trit, multiplication is addition")
    for s in (4, 5, 6, 7, 8, 9, 10, 11, 12):
        m = s // 2; k1 = s - m; M = 3 ** s; Q = 3 ** (s - 1)
        # pick primitive h = 1 and a few others: chi(4^j) = e(h j / Q); discrete log table on U_1
        dl = {}
        x = 1
        for j in range(Q): dl[x] = j; x = x * 4 % M
        for h in (1, 2, 4, 5, 7):
            chi = lambda x: complex(math.cos(2 * math.pi * h * dl[x % M] / Q), math.sin(2 * math.pi * h * dl[x % M] / Q))
            # psi(w) = chi(1 + 3^k1 w) additive in w mod 3^m with unit beta
            psi1 = chi(1 + 3 ** k1)
            ang = (math.atan2(psi1.imag, psi1.real) / (2 * math.pi)) % 1.0
            beta = round(ang * 3 ** m) % 3 ** m
            assert beta % 3 != 0
            for w in range(3 ** m):
                z = chi(1 + 3 ** k1 * w); t = complex(math.cos(2 * math.pi * beta * w / 3 ** m), math.sin(2 * math.pi * beta * w / 3 ** m))
                assert abs(z - t) < 1e-9
            # full decomposition F = sum_A chi(A) G_m(beta * A^{-1})
            E = E_set(s)
            Fdir = sum(complex(math.cos(2 * math.pi * h * (n // 2) / Q), math.sin(2 * math.pi * h * (n // 2) / Q)) for n in E.tolist())
            Fdec = 0
            Aset = [1 + sum(((a >> i) & 1) * 3 ** (i + 1) for i in range(k1 - 1)) for a in range(1 << (k1 - 1))]
            Dm = [sum(((b >> i) & 1) * 3 ** i for i in range(m)) for b in range(1 << m)]
            sqsum = 0.0; l1 = 0.0
            for A in Aset:
                bb = beta * pow(A, -1, 3 ** m) % 3 ** m
                G = sum(complex(math.cos(2 * math.pi * bb * B / 3 ** m), math.sin(2 * math.pi * bb * B / 3 ** m)) for B in Dm)
                Fdec += chi(A) * G; sqsum += abs(G) ** 2; l1 += abs(G)
            assert abs(Fdir - Fdec) < 1e-7
            fib = 2 ** (k1 - m)
            assert sqsum <= fib * 2 * 6 ** (m - 1) + 1e-6
            if h == 1:
                say(f"    s={s:2d} (k+1={k1}, m={m}) h=1: beta = {beta}; |F| = {abs(Fdir):.4f} <= sum_A|G| = {l1:.2f} "
                    f"<= sqrt(#A * sum|G|^2) = {math.sqrt(len(Aset)*sqsum):.2f} <= bound {math.sqrt(len(Aset)*fib*2*6**(m-1)):.2f}; |E_s| = {len(E)}")
    say("  asserted for h in {1,2,4,5,7}: psi(w) = chi(1+3^(k+1) w) = e(beta w / 3^m), 3 not | beta; F = sum_A chi(A) G_m(beta/A);")
    say("  sum_A |G|^2 <= 2^(k+1-m) * 2 * 6^(m-1)   (units-only Parseval).")
    # units-only Parseval exact check
    for m in range(1, 9):
        Dm = [sum(((b >> i) & 1) * 3 ** i for i in range(m)) for b in range(1 << m)]
        ind = np.zeros(3 ** m); ind[Dm] = 1
        G2 = np.abs(np.fft.fft(ind)) ** 2
        units = sum(G2[b] for b in range(3 ** m) if b % 3)
        assert abs(units - 2 * 6 ** (m - 1)) < 1e-6 and abs(G2.sum() - 6 ** m) < 1e-6
    say("  units-only Parseval sum_{3 not | b} |G_m(b)|^2 = 2 * 6^(m-1): asserted m = 1..8")

    say("")
    say("E3.3  kernel mass K(R, g) = (1/P_R) sum_{3^g not | h} |S(h)|  vs proved bound 1 + (R-1) ln 3 and the brief's 'g log 3'")
    for (r, g) in ((4, 1), (6, 2), (8, 3), (10, 1), (10, 5), (11, 3), (12, 2), (13, 1)):
        R = r + g; P = P_(R); Pr = P_(r)
        h = np.arange(1, P)
        S = np.abs(np.sin(np.pi * h * Pr / P) / np.sin(np.pi * h / P))
        K = S[(h % 3 ** g) != 0].sum() / P
        assert K <= 1 + (R - 1) * math.log(3)
        say(f"    r={r:2d} g={g}: K = {K:.4f}; 1+(R-1)ln3 = {1+(R-1)*math.log(3):.4f}; (2/pi) ln P_R = {2/math.pi*math.log(P):.4f}; g ln 3 = {g*math.log(3):.4f}")

    say("")
    say("E3.4  exact block discrepancies Delta(r,g) = |E_(r+g) & [0,P_r)| - 2^(r-1)(2/3)^g, r + g <= 16")
    say("   r  g | count | main | Delta/|E_r| | Fourier bound (measured M) / |E_r| | proved bound / |E_r|")
    rows = []
    for r in range(2, 16):
        for g in (1, 2, 3, 4, 5):
            R = r + g
            if R > 16: continue
            E = E_set(R); Pr = P_(r)
            cnt = int((E < Pr).sum()); main = Fraction(2 ** (r - 1) * 2 ** g, 3 ** g)
            D = cnt - main
            Mmax = max(Ms[s] for s in range(r + 1, R + 1))
            P = P_(R)
            Kb = 1 + (R - 1) * math.log(3)
            fb = 2 ** (R - 1) * Mmax * Kb / 2 ** (r - 1)
            pb = 2 ** (R - 1) * proved_M_bound(r + 1) * Kb / 2 ** (r - 1)
            assert abs(float(D)) / 2 ** (r - 1) <= fb
            rows.append((r, g, float(D) / 2 ** (r - 1)))
            if g in (1, 3, 5) or r in (5, 10, 15):
                say(f"  {r:3d} {g} | {cnt:6d} | {float(main):9.2f} | {float(D)/2**(r-1):+.5f} | {fb:.4f} | {pb:.3f}")
    for g in (1, 2, 3):
        xs = [(r, abs(d)) for (r, gg, d) in rows if gg == g and r >= 5]
        say(f"  g={g}: |Delta|/|E_r| for r = {[x[0] for x in xs]}: {[round(x[1], 5) for x in xs]}")
    say("  where the PROVED bound first certifies the main term (bound < (2/3)^g / 2):")
    for g in (1, 2, 3, 4, 5):
        r = 1
        while True:
            pb = 2 ** g * proved_M_bound(r + 1) * (1 + (r + g - 1) * math.log(3))
            if pb < (2 / 3) ** g / 2: break
            r += 1
        say(f"    g={g}: r >= {r}")
    say("  uniform range: the proved error is o(main) as long as g <= c r with c < ln(4/3)/(8 ln 3)*2 = "
        f"{math.log(4/3)/(4*math.log(3)):.4f}")

# ================================================================ CTRL
def CTRL():
    section("CTRL")
    say("C1  #406 base 4, digits {0,1}: 2^n mod 4^s is 0 for n >= 2s, so E^(4)_s is not a coset of anything")
    for s in range(1, 7):
        M = 4 ** s
        ok = [n for n in range(4 * s + 4) if all(((pow(2, n, M) // 4 ** i) % 4) in (0, 1) for i in range(s))]
        say(f"    s={s}: n with bottom {s} base-4 digits in {{0,1}}, n < {4*s+4}: {ok}")
    say("    2 is not a unit mod 4: no multiplicative character, no level tower, the identity has no content.")
    say("C2  #406 base 5: 2 is a primitive root mod 5^s; survivors live in 1 + 5Z (D = {0,1}) ")
    for D in ((0, 1), (0, 1, 2)):
        for s in range(2, 9):
            M = 5 ** s; P = 4 * 5 ** (s - 1)
            surv = [n for n in range(P) if all(((pow(2, n, M) // 5 ** i) % 5) in D for i in range(s))]
            ind = np.zeros(P); ind[surv] = 1
            A = np.abs(np.fft.fft(ind)) / len(surv)
            h = np.arange(P); prim = (h % 5 != 0)
            Mx = A[prim].max()
            say(f"    D={D} s={s}: |E| = {len(surv)}, primitive max = {Mx:.4f}")
        say(f"    proof engine decays iff |D|^2 > p: |D|^2 = {len(D)**2} vs p = 5 -> {'works (two cosets)' if len(D)**2 > 5 else 'FAILS: Parseval gain (p/|D|^2)^(m/2) > 1'}")
    say("C3  Collatz-side controls are inside E1/E2 (halving, B3, 5x+1, warm feed = negative cycles, 76/5 and 251/13 feeds).")

SECS = {"P0": P0, "E1": E1, "E2": E2, "E3": E3, "CTRL": CTRL}
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ALL"
    todo = list(SECS) if which == "ALL" else [which]
    for w in todo:
        OUT.clear(); t0 = time.time(); SECS[w]()
        say(f"[{w} done in {time.time()-t0:.1f} s]")
        with open(os.path.join(RAW, f"{w}.txt"), "w") as fh: fh.write("\n".join(OUT) + "\n")
