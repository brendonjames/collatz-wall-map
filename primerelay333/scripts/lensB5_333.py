#!/usr/bin/env python3
"""lensB5_333: the 5-adic lens on two-bit values  V(m) = 2^i (1 + 2^m) - E   (E = 0 for the real problem; E != 0 plants a solution).
Digits of V(m) mod 5^k depend on m mod 4*5^(k-1) (2 generates the units mod 5^k).  The lens keeps every class of m whose
low k base-5 digits are in {0,1} with at most W ones.
LEMMA (PROVED, and asserted at every node below): for k >= 1, the 5 lifts m0 + t*4*5^(k-1), t = 0..4, of a class give the
5 different values of digit k.  (2^(4*5^(k-1)) = 1 + 5^k u with u a unit, so lifting by t adds t*u*2^i*2^m0*5^k mod 5^(k+1).)
Hence every class has exactly one digit-0 child and one digit-1 child: the lens tree never dies, its width is the
binomial count sum_{w<=W} C(k, w), and each infinite zero-path is a 5-adic ghost exponent.  It can only do finite windows:
EXHAUSTION: at depth K every m < 4*5^(K-1) is the least representative of its class, so testing each surviving
representative digit by digit (exactly) up to its top digit decides every m < 4*5^(K-1).
usage: lensB5_333.py i W K [E]"""
import sys
sys.set_int_max_str_digits(0)
def lens(i, W, K, E=0, quiet=False):
    lvl = [(0, 0)]                          # (m0 mod 4*5^(k-1), weight) ; depth 0: modulus 1
    widths = []
    for k in range(K):
        M = 1 if k == 0 else 4 * 5 ** (k - 1)
        nM = 4 * 5 ** k
        P = 5 ** (k + 1); new = []
        for m0, w in lvl:
            digs = []
            for t in range(nM // M):
                m = m0 + t * M
                d = ((pow(2, i, P) * (1 + pow(2, m, P)) - E) % P) // 5 ** k
                digs.append(d)
                if d <= 1 and w + d <= W: new.append((m, w + d))
            if k >= 1: assert sorted(digs) == [0, 1, 2, 3, 4], (k, m0, digs)
        lvl = new; widths.append(len(lvl))
    M = 4 * 5 ** (K - 1)
    sols = []; longest = 0
    for m, w in lvl:
        if m == 0: continue                 # m >= 1
        V = 2 ** i * (1 + 2 ** m) - E if m < 4000 else None
        d = K; ww = w
        while True:
            if V is not None and 5 ** d > V:
                sols.append((m, ww)); break
            P = 5 ** (d + 1)
            dig = ((pow(2, i, P) * (1 + pow(2, m, P)) - E) % P) // 5 ** d
            if dig > 1 or ww + dig > W: break
            ww += dig; d += 1
            if V is None and d > K + 400: sols.append((m, 'SURVIVES 400 extra digits')); break
        longest = max(longest, d - K)
    return widths, M, sorted(sols), longest
if __name__ == '__main__':
    i, W, K = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); E = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    widths, M, sols, longest = lens(i, W, K, E)
    print(f"i={i} W={W} K={K} E={E}: lens widths by depth {widths}")
    print(f"  exhaustive for all 1 <= m < 4*5^{K-1} = {M:.3e}; longest extra digit run of a dying candidate {longest}")
    print(f"  solutions (m, weight): {sols}")
