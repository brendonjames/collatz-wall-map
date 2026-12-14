# Build 384: the finite base-p/q digit expansion (least significant first):
#   q N_i = p N_{i+1} + d_i,  d_i = (q N_i) mod p,  N_{i+1} = (q N_i - d_i) / p  (= floor(q N_i / p)).
# Value: N = (1/q) sum d_i (p/q)^i.  Modes:
#   P0   exhaustive checks for N <= 200000 on (3,2), plus (5,2), (5,4), (4,2)
#   E1   the unit-seed ceil(3k/2) spine to t = 30000: powers of 2, low binary weight, K(1) to 100 digits, mod-M runs
#   E1b  internal 2-count of 2^n in base 3/2, n <= 2000; base-3 {0,1} powers of 2 for comparison
#   E2   exact level counts C(L) and the constant
# usage: ratbase384.py MODE out.txt
import sys, math
from fractions import Fraction as F
from decimal import Decimal, getcontext
MODE, OUT = sys.argv[1], open(sys.argv[2], "w")
def w(s=""): print(s); OUT.write(s + "\n"); OUT.flush()

def digits(N, p, q):
    ds = []
    while N:
        d = (q * N) % p; ds.append(d); N = (q * N - d) // p
    return ds  # least significant first
def value(ds, p, q):
    return F(sum(d * p ** i * q ** (len(ds) - 1 - i) for i, d in enumerate(ds)), q ** len(ds))
def spine(p, q, k0, T):
    k = [k0]
    for _ in range(T): k.append(-(-p * k[-1] // q))
    return k

if MODE == "P0":
    for (p, q, NMAX) in ((3, 2, 200000), (5, 2, 100000), (5, 4, 100000), (4, 2, 100000)):
        bad_val = 0; lead = {}; prev_len = 0; nonmono = 0; spine_bad = 0
        sp = set()
        for k0 in range(1, (p - 1) // q + 1):  # possible last values N_last with q N_last < p
            sp |= set(x for x in spine(p, q, k0, 200) if x <= NMAX)
        for N in range(1, NMAX + 1):
            ds = digits(N, p, q)
            if value(ds, p, q) != N: bad_val += 1
            lead[ds[-1]] = lead.get(ds[-1], 0) + 1
            if len(ds) < prev_len: nonmono += 1
            prev_len = len(ds)
            low = all(d < q for d in ds[:-1])
            if low != (N in sp): spine_bad += 1
        w("(p,q)=(%d,%d), N <= %d: value mismatches %d; leading digits %s; length decreases %d; "
          "'internal digits < q' <=> 'on a ceil(pk/q) spine from N_last' failures %d"
          % (p, q, NMAX, bad_val, sorted(lead.items()), nonmono, spine_bad))
    w()
    for N in range(1, 13):
        w("  %2d = %s" % (N, "".join(map(str, reversed(digits(N, 3, 2))))))
    # least integer of each length vs the spine
    k = spine(3, 2, 1, 40); first = {}
    for N in range(1, 200001):
        L = len(digits(N, 3, 2)); first.setdefault(L, N)
    w("least integer of length L equals k_{L-1}(1) for every L with data: %s" % all(first[L] == k[L - 1] for L in first))
    w("lengths of 8, 9, 10, 11: %s" % [len(digits(N, 3, 2)) for N in (8, 9, 10, 11)])

if MODE == "E1":
    T = 30000
    k = 1; pw = []; low = []; eps = []; mod3 = []
    for t in range(T + 1):
        if k & (k - 1) == 0: pw.append((t, k.bit_length() - 1))
        bc = k.bit_count()
        if bc <= 10: low.append((t, bc))
        eps.append(k & 1); mod3.append(k % 3)
        k = (3 * k + (k & 1)) // 2
    w("powers of 2 on the spine, t <= %d: %s  (t, n)" % (T, pw))
    w("spine values with binary weight <= 10, t <= %d: %d of them: %s" % (T, len(low), low[:40]))
    w("bit length of k_%d(1): %d" % (T, k.bit_length()))
    # K(1) bracket: K in [k_t (2/3)^t, k_t (2/3)^t + (2/3)^t)
    getcontext().prec = 130
    t0 = 700; kk = 1
    for _ in range(t0): kk = (3 * kk + (kk & 1)) // 2
    lo = F(kk * 2 ** t0, 3 ** t0); hi = lo + F(2 ** t0, 3 ** t0)
    def dec(x): return str(Decimal(x.numerator) / Decimal(x.denominator))
    a, b = dec(lo), dec(hi); i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    w("K(1) certified: %s  (%d digits after the point)" % (a[:i], i - 2))
    Kf = lo
    # floor formula check
    kk = 1; ok = 0
    for t in range(0, 600):
        if kk == (Kf * F(3, 2) ** t).__floor__(): ok += 1
        kk = (3 * kk + (kk & 1)) // 2
    w("floor formula k_t = floor(K (3/2)^t), using the lower bracket end, holds for t < 600: %d of 600" % ok)
    # mod 3 encodes parity: k_{t+1} = 2 eps_t mod 3
    enc = all(mod3[t + 1] == (2 * eps[t]) % 3 for t in range(T))
    w("k_{t+1}(1) mod 3 == 2*eps_t mod 3 for all t < %d: %s" % (T, enc))
    # eventual periodicity test of the parity word on the tail: smallest period <= 2000 on t in [10000, 30000]
    tail = eps[10000:]
    per = [P for P in range(1, 2001) if all(tail[i] == tail[i + P] for i in range(len(tail) - P))]
    w("periods P <= 2000 of eps_t on t in [10000, %d]: %s" % (T, per))
    w("ones density of eps on t <= %d: %.5f" % (T, sum(eps) / len(eps)))

if MODE == "E1b":
    rows = []; one = []; ratio = []
    for n in range(0, 2001):
        ds = digits(2 ** n, 3, 2); c2 = ds.count(2)
        if c2 == 1: one.append(n)
        if n >= 100: ratio.append(c2 / len(ds))
        if n in (10, 100, 500, 1000, 2000): rows.append("n=%d len %d twos %d share %.4f" % (n, len(ds), c2, c2 / len(ds)))
    w("2^n with a single 2-digit (the leading one), n <= 2000: %s" % one)
    for r in rows: w("  " + r)
    m = sum(ratio) / len(ratio); sd = (sum((x - m) ** 2 for x in ratio) / (len(ratio) - 1)) ** .5
    w("share of 2-digits over n = 100..2000: mean %.5f, sd %.5f (1/3 = 0.33333)" % (m, sd))
    allds = []
    for n in range(100, 2001): allds += digits(2 ** n, 3, 2)[:-1]
    w("digit frequencies 0/1/2 over all internal digits: %s" % ["%.4f" % (allds.count(d) / len(allds)) for d in (0, 1, 2)])
    b3 = []
    for n in range(0, 5001):
        x = 2 ** n; ok = True
        while x:
            if x % 3 == 2: ok = False; break
            x //= 3
        if ok: b3.append(n)
    w("base-3 comparison: 2^n with ternary digits in {0,1}, n <= 5000: %s" % b3)

if MODE == "E2":
    for (p, q) in ((3, 2), (5, 2), (5, 4), (7, 4)):
        A = spine(p, q, 1, 80)
        C = [A[L] - A[L - 1] for L in range(1, 81)]
        # brute check for small L via tree enumeration: children of M: (p M + d)/q integer, d in 0..p-1
        lvl = [N for N in range(1, (p - 1) // q + 1)]; ok = True; Lc = []
        while len(lvl) < 1000000 and len(Lc) < 40:
            Lc.append(len(lvl))
            lvl = [(p * M + d) // q for M in lvl for d in range(p) if (p * M + d) % q == 0]
        ok = all(Lc[L - 1] == C[L - 1] for L in range(1, len(Lc) + 1)); nL = len(Lc)
        t0 = 400; kk = 1
        for _ in range(t0): kk = -(-p * kk // q)
        K = float(F(kk * q ** t0, p ** t0))
        w("(p,q)=(%d,%d): tree level sizes == A_L - A_{L-1} for L <= %d: %s; K = %.12f; predicted C(L)/(p/q)^L -> K(1 - q/p) = %.12f"
          % (p, q, nL, ok, K, K * (1 - q / p)))
        w("   C(L)/(p/q)^L at L = 10, 20, 32, 60: %s" % ["%.9f" % (C[L - 1] / (p / q) ** L) for L in (10, 20, 32, 60)])
    A = spine(3, 2, 1, 40)
    w("base 3/2: C(L) for L = 1..32: %s" % [A[L] - A[L - 1] for L in range(1, 33)])
    ev = []
    for L in range(20, 33):
        lo, hi = A[L - 1], A[L]; e = sum(1 for N in range(lo, hi) if N % 2 == 0)
        ev.append("%.4f" % (e / (hi - lo)))
    w("even share of level L = 20..32: %s" % ev)
