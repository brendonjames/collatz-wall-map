#!/usr/bin/env python3
"""Build 362 E2: the power-of-2 nullspace theorem, checked.  B = 2^k, g = gcd(W, k), beta = 2^g, e = k/g, l = e(r-1)+1.
Claim (PROVED in build362.md): the x2^W-invariant base-B window sums of radius r are exactly the beta-window sums of length l,
so the nullity is (beta - 1) beta^(l-1) = (2^g - 1) B^(r-1).
Per (B, r, W): (a) rank of the rows Psi(2^W x) - Psi(x), x <= xmax, mod 2^61 - 1 reaches exactly B^r - B^(r-1) - formula (never more);
(b) explicit basis Phi_omega (count of the beta-word omega, leading digit nonzero, length l): invariant under x2^W, equal to the
base-B window sum with weights w(window) = #{offsets s < e : sub-window at offset s = omega}, and of rank = formula (when small).
usage: null362.py Bmax rmax Wmax"""
import sys, math
sys.path.insert(0, '/mnt/project-files/invariance323/scripts')
import invariance323 as I
from invariance323 import diffrow, RankMod, counts, digits

def beta_counts(x, beta, l):
    d = [0] * (l - 1) + digits(x, beta) + [0] * (l - 1)
    c = {}
    for j in range(len(d) - l + 1):
        k = 0
        for i in range(l): k = k * beta + d[j + i]
        if k: c[k] = c.get(k, 0) + 1
    return c

def run(B, r, W, xmax, basis_cap=300):
    k = B.bit_length() - 1; g = math.gcd(W, k); beta = 2 ** g; e = k // g; l = e * (r - 1) + 1
    target = B ** r - B ** (r - 1); f = (beta - 1) * beta ** (l - 1)
    R = RankMod(); x = 0
    while R.rank < target - f and x < xmax:
        x += 1; R.add(diffrow(2 ** W * x, x, B, r))
    reached = R.rank; xneed = x
    # keep adding a few hundred more rows: rank must not exceed target - f
    for _ in range(300):
        x += 1; R.add(diffrow(2 ** W * x, x, B, r))
    over = R.rank > target - f
    # basis
    words = [w for w in range(beta ** (l - 1), beta ** l)]          # leading beta-digit nonzero
    binfo = ''
    if len(words) <= basis_cap:
        # (i) invariance and (ii) base-B window-sum form, on x <= 1500
        bad_inv = bad_form = 0
        def wB(window_value):
            # B-digits in increasing position order (the index reads the lowest position as most significant),
            # each expanded into beta-digits, low sub-digit first: beta-digits in increasing position order
            Bd = [(window_value // B ** (r - 1 - i)) % B for i in range(r)]
            return [(D >> (g * j)) & (beta - 1) for D in Bd for j in range(e)]
        for om in words:
            for xx in range(1, 1501):
                a = beta_counts(xx, beta, l).get(om, 0)
                if beta_counts(2 ** W * xx, beta, l).get(om, 0) != a: bad_inv += 1
                s = 0
                for kk, cnt in counts(xx, B, r).items():
                    bd = wB(kk)
                    for o in range(e):                 # beta-window starting o beta-positions above the B-window's bottom
                        v = 0
                        for dgt in bd[o: o + l]: v = v * beta + dgt
                        if v == om: s += cnt
                if s != a: bad_form += 1
        # (iii) rank of the function rows
        RB = RankMod()
        for om in words:
            RB.add({xx: beta_counts(xx, beta, l).get(om, 0) for xx in range(1, 4 * B ** r + 200) if beta_counts(xx, beta, l).get(om, 0)})
        binfo = f"; basis of {len(words)} beta-words: invariance fails {bad_inv}, base-B form fails {bad_form}, function rank {RB.rank}"
    else:
        binfo = f"; basis of {len(words)} beta-words (too many to tabulate here)"
    ok = reached == target - f and not over
    return f"B={B:2d} r={r} W={W:2d} g={g}: formula (2^g-1)B^(r-1) = {f:4d}; rank {reached}/{target} reached by x = {xneed}, +300 rows: {'no more' if not over else 'MORE (formula wrong)'} -> nullity {target - R.rank} {'OK' if ok else 'MISMATCH'}{binfo}", ok

if __name__ == '__main__':
    Bmax, rmax, Wmax = map(int, sys.argv[1:4])
    tot = good = 0
    for B in (2, 4, 8, 16, 32):
        if B > Bmax: break
        for r in (1, 2, 3):
            if r > rmax or B ** r > 2000: continue
            for W in range(1, Wmax + 1):
                line, ok = run(B, r, W, 4 * B ** r + 500)
                print(line, flush=True); tot += 1; good += ok
    print(f"TOTAL: {good} of {tot} (B, r, W) rows match (2^gcd(W,k) - 1) B^(r-1) exactly")
