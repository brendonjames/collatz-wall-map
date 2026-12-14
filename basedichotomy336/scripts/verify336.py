#!/usr/bin/env python3
"""Build 336: replay of the odd-base proof ('the 2-part sink'). Exact integers only.
Psi = base-B window sum of length r (weights w on length-r strings, w(0^r) = 0).
Psi_cyc(b) for an L-digit cyclic string b (b in [1, B^L - 1]; the residue 0 is the all-(B-1) string).
Steps checked:
 S1 cyclic lemma: Psi(2^W * P_k(b)) - k * Psi_cyc(b'') is independent of k (b'' = 2^W b mod* (B^L - 1)), any weights;
 S2 sink: for B odd, v = v2(B^L - 1) >= 1 and N = (B^L - 1)/2^v: 2^(Wk)(b + jN) = 2^(Wk) b mod (B^L - 1) once Wk >= v;
 S3 coverage: an L with 2^v > B^(2r-1) exists (v2(B^L - 1) grows by 1 each time L doubles, L even);
 S4 the cyclic invariance rows at that single L already have full rank B^r - B^(r-1) (small cases).
usage: verify336.py"""
import sys, random
sys.path.insert(0, '/mnt/project-files/invariance323/scripts')
from invariance323 import counts, cyc_counts, RankMod, target_rank

def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
def psi_w(x, w, B, r): return sum(w.get(k, 0) * v for k, v in counts(x, B, r).items())
def psic_w(b, L, w, B, r): return sum(w.get(k, 0) * v for k, v in cyc_counts(b, L, B, r).items())
def modstar(a, M):
    m = a % M
    return M if m == 0 else m

def S1(rnd, out):
    bad = 0; n = 0
    for _ in range(300):
        B = rnd.choice([3, 5, 6, 7, 9, 10, 12, 15]); r = rnd.randint(1, 3); L = rnd.randint(r + 1, 6); W = rnd.randint(1, 9)
        w = {k: rnd.randint(-9, 9) for k in range(1, B ** r)}
        b = rnd.randint(1, B ** L - 1); M = B ** L - 1; b2 = modstar(2 ** W * b, M)
        vals = []
        for k in (6, 9, 14):
            P = b * (B ** (L * k) - 1) // M
            vals.append(psi_w(2 ** W * P, w, B, r) - k * psic_w(b2, L, w, B, r))
        bad += len(set(vals)) != 1; n += 1
    out.append(f"S1 cyclic lemma: Psi(2^W P_k(b)) - k Psi_cyc(2^W b mod* (B^L-1)) independent of k: {n - bad}/{n} random (B, r, L, W, w, b)")
    return bad == 0

def S2(out):
    ok = True
    for B in (3, 5, 7, 9, 11, 15, 21, 25):
        for L in range(1, 7):
            M = B ** L - 1; v = v2(M); N = M >> v
            for W in (1, 2, 3, 5):
                k = -(-v // W)
                for b in range(0, min(M, 400)):
                    for j in range(1 << v):
                        ok &= (pow(2, W * k, M) * (b + j * N) - pow(2, W * k, M) * b) % M == 0
    out.append(f"S2 sink: for odd B, x 2^(Wk) kills every multiple of N = (B^L-1)/2^v once Wk >= v (B <= 25, L <= 6, W in 1,2,3,5): {ok}")
    return ok

def chooseL(B, r):
    """smallest L = 2^t (t >= 1) with 2^v >= 2 B^(2r-1), v = v2(B^L - 1) = v2(B^2 - 1) + t - 1 (exact, by doubling)"""
    t = 1
    while (1 << (v2(B * B - 1) + t - 1)) < 2 * B ** (2 * r - 1): t += 1
    return 1 << t, v2(B * B - 1) + t - 1

def S3(out):
    out.append("S3 coverage: smallest L = 2^t with 2^v >= 2 B^(2r-1)  [v = v2(B^L - 1)]; then B^(L-2r+1) - 1 >= N = (B^L-1)/2^v, so [1, B^(L-2r+1)) meets every class mod N")
    ok = True
    for t in range(1, 7):                       # the doubling formula itself, checked exactly
        for B in (3, 5, 7, 9, 11, 13, 15, 21, 25, 27):
            ok &= v2(B ** (1 << t) - 1) == v2(B * B - 1) + t - 1
    out.append(f"  v2(B^(2^t) - 1) = v2(B^2 - 1) + t - 1 exactly for t <= 6 and all B listed: {ok}")
    for B in (3, 5, 7, 9, 11, 13, 15, 21, 25, 27):
        row = []
        for r in (1, 2, 3, 4):
            L, v = chooseL(B, r)
            row.append(f"r={r}: L=2^{L.bit_length() - 1}, v={v}")
        out.append(f"  B = {B:2d}: " + ";  ".join(row))
    return ok

def S4(out):
    ok = True
    for B, r, W in ((3, 1, 1), (3, 1, 2), (3, 1, 6), (5, 1, 1), (5, 1, 4), (7, 1, 1), (7, 1, 3), (9, 1, 1), (15, 1, 1), (15, 1, 4), (3, 2, 1), (3, 2, 2), (3, 2, 6)):
        L, _v = chooseL(B, r); M = B ** L - 1; R = RankMod(); tgt = target_rank(B, r)
        for b in range(1, M + 1):
            b2 = modstar(2 ** W * b, M)
            a = cyc_counts(b2 if b2 != M else 0, L, B, r) if False else None
            ca = cyc_counts(b2, L, B, r); cb = cyc_counts(b, L, B, r)
            row = dict(ca)
            for k, v in cb.items(): row[k] = row.get(k, 0) - v
            R.add({k: v for k, v in row.items() if v})
            if R.rank == tgt: break
        ok &= R.rank == tgt
        out.append(f"S4 B={B:2d} r={r} W={W}: cyclic rows at the single length L={L} give rank {R.rank}/{tgt}")
    return ok

if __name__ == '__main__':
    rnd = random.Random(336); out = []
    res = [S1(rnd, out), S2(out), S3(out), S4(out)]
    print("\n".join(out)); print("ALL PASS" if all(res) else "FAIL")
