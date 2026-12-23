# Build 601: exact k-step corner multipliers for the borrow wave (both machines).
# State after the first switch: carry B (only B mod 8^k matters for the next k digits) and the clock factor 9^s mod 8^k.
# One step with switch bit e:  B32 : Q = (-B - e) mod 8, B' = (9B + e + 9^s Q)/8
#                              B32P: Q = (3e - B) mod 8, B' = (9B - 3e + 9^s Q)/8
# The k-step multiplier at a state is the sum over the 2^k bit strings of x^(sum of pop(Q)).  M_k = max over all states,
# m_k = min over all states (a superset of the reachable states, so both bounds are valid).  Exact Fractions, x = 16/49.
# usage: python3 kstep601.py KMAX OUTJSON
import sys, json
from fractions import Fraction as F
x = F(16, 49); POP = [bin(i).count('1') for i in range(8)]
def table(mach, k):
    mod = 8 ** k; best = {}
    # the multiplier only depends on (B mod 8^k, 9^s mod 8^k); 9^s mod 8^k runs over the odd residues = 1 mod 8
    # that are powers of 9; enumerate them
    pw = []; v = 1
    while True:
        pw.append(v); v = v * 9 % mod
        if v == 1: break
    # polynomial in x: represent multiplier as count vector over total popcount 0..3k
    Mx, mn = None, None; argM = argm = None
    for B in range(mod):
        for c in pw:
            vec = [0] * (3 * k + 1)
            stack = [(B, c, 0, 0)]
            while stack:
                b, cc, depth, S = stack.pop()
                if depth == k: vec[S] += 1; continue
                for e in (0, 1):
                    if mach == 0: Q = (-b - e) % 8; nb = (9 * b + e + cc * Q)
                    else: Q = (3 * e - b) % 8; nb = (9 * b - 3 * e + cc * Q)
                    # nb is divisible by 8 as an integer for the true B; mod 8^k we keep nb/8 mod 8^(k-1) which is all later steps need
                    stack.append(((nb // 8) % (8 ** k), cc * 9 % mod, depth + 1, S + POP[Q]))
            val = sum(n * x ** S for S, n in enumerate(vec) if n)
            if Mx is None or val > Mx: Mx, argM = val, (B, c)
            if mn is None or val < mn: mn, argm = val, (B, c)
    return Mx, mn, argM, argm
if __name__ == '__main__':
    K = int(sys.argv[1]); out = {}
    for mach, name in ((0, 'B32'), (1, 'B32P')):
        out[name] = {}
        for k in range(1, K + 1):
            M, m, aM, am = table(mach, k)
            out[name][k] = dict(M=str(M), m=str(m), argM=aM, argm=am)
            print(name, k, 'M_k^(1/k) =', float(M) ** (1 / k), 'm_k^(1/k) =', float(m) ** (1 / k), flush=True)
    json.dump(out, open(sys.argv[2], 'w'), indent=1)
