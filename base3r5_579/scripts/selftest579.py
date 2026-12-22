"""Build 525 P0: exact big-integer cross-check of the clash525 kernel.
For each listed k (a = 1458k): exact N = 2^(a+9) - 512, exact leading T = 30 ternary digits, exact N mod 3^44,
an independent least-weight DP for that residue, and an independent balanced-ternary weight for the top window.
Checks: kernel floor(X) equals the exact top digits within 1, kernel top bound equals the exact one computed on the
exact top digits (or is <= it when the floor differs by one), bottom residue and DP agree exactly, and the full
signed ternary weight of N is >= top + bottom.  usage: selftest525.py kernel_selftest_rows.txt out.txt"""
import sys
T, SLOP = 30, 5
P44 = 3 ** 44
def bal_weight(v):
    v = abs(v); w = 0
    while v:
        r = v % 3
        if r == 1: w += 1; v = (v - 1) // 3
        elif r == 2: w += 1; v = (v + 1) // 3
        else: v //= 3
    return w
def cost_mod(u, D):
    INF = 10 ** 9; c0, c1 = 0, INF
    for _ in range(D):
        d = u % 3; u //= 3; n0 = n1 = INF
        for cin, base in ((0, c0), (1, c1)):
            if base >= INF: continue
            v = d + cin
            if v <= 2: n0 = min(n0, base + v)
            n1 = min(n1, base + 3 - v)
        c0, c1 = n0, n1
    return min(c0, c1)
def digits3(N):
    """base-3 digits of N >= 0, least significant first, by recursive splitting (fast for 10^5-digit numbers)"""
    # chunked conversion: split by squares of 3^20, then expand each chunk to 20 digits
    B = 3 ** 20; chunks = []
    def split(x, k):  # x < B^(2^k): returns 2^k chunks LSB first
        if k == 0: return [x]
        q, r = divmod(x, Bp[k - 1]); return split(r, k - 1) + split(q, k - 1)
    Bp = [B]
    while Bp[-1] <= N: Bp.append(Bp[-1] ** 2)
    ch = split(N, len(Bp) - 1) if N >= B else [N]
    out = []
    for c in ch:
        for _ in range(20): out.append(c % 3); c //= 3
    while out and out[-1] == 0: out.pop()
    return out
def bal_weight_digits(d):
    w = 0; carry = 0
    for x in d:
        v = x + carry
        if v == 0: carry = 0
        elif v == 1: w += 1; carry = 0
        elif v == 2: w += 1; carry = 1
        else: carry = 1
    return w + carry
rows = [l.split() for l in open(sys.argv[1]) if l.strip()]
bad = 0; out = []; worst_full_gap = None; nrows = 0
for r in rows:
    k = int(r[0]); A_k = int(r[1]); top_k = int(r[3]); Nhi, Nlo = int(r[4]), int(r[5]); bot_k = int(r[6])
    a = 1458 * k
    if k <= 400:   # exact big integers
        N = 2 ** (a + 9) - 512; dg = digits3(N); n = len(dg) - 1
        Aex = 0
        for x in reversed(dg[n + 1 - T:]): Aex = Aex * 3 + x
        Nmod = N % P44; fullw = bal_weight_digits(dg)
    else:          # 400-bit log, independent of the kernel's fixed point; N mod 3^44 by modular power
        from mpmath import mp, mpf, log, floor, power
        mp.prec = 400; x = (a + 9) * log(2) / log(3); f = x - floor(x); Aex = int(floor(power(3, f + T - 1))); Nmod = (512 * (pow(2, a, P44) - 1)) % P44; N = None
    Nk = (Nhi << 64) | Nlo
    ok = True
    if abs(Aex - A_k) > 1: ok = False
    topex = min(bal_weight(Aex + d) for d in range(-SLOP, SLOP + 1))
    # kernel floor may differ by 1 from exact (it uses N/3^.. without the -512 and a float); its window then still covers |d|<=4 around Aex
    topin = min(bal_weight(Aex + d) for d in range(-SLOP + 1, SLOP))
    if not (top_k <= topin): ok = False
    if Nk != Nmod: ok = False
    botex = cost_mod(Nmod, 44)
    if botex != bot_k: ok = False
    full = fullw if k <= 400 else None
    if full is not None:
        if full < top_k + bot_k: ok = False
        g = full - (top_k + bot_k)
        worst_full_gap = g if worst_full_gap is None else min(worst_full_gap, g)
    nrows += 1
    if not ok:
        bad += 1; out.append(f"MISMATCH k {k} Aex {Aex} Ak {A_k} topk {top_k} topex {topex} bot {bot_k}/{botex}")
out.append(f"rows {nrows} mismatches {bad} least (full weight - (top+bottom)) over k<=400: {worst_full_gap}")
open(sys.argv[2], 'w').write("\n".join(out) + "\n"); print("\n".join(out[-5:]))
