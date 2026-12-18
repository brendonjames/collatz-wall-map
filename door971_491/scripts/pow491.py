"""Build 491 E1: exact closure of the (971, 1539) mediant for smooth seeds.
A seed 2^a 3^b x' (x' coprime to 6) with n odd steps and K halvings in total obeys 3^n x' P = 2^(K-a) with P > 1 the drift
product, so its landing pair is (n + b, K - a) and eps = (K - a) - (n + b) log2 3 = log2(P x').  For the pair (971, 1539),
eps = 0.00141 < log2 5, so x' = 1 (PROVED).  The 2^a dial is inert, so only 3^b with b + n = 971 can land there: b <= 970.
This script walks every 3^b, b = 0..970, in exact integers and records each landing pair and door.
usage: python3 -I -B pow491.py OUT"""
import sys, math
from fractions import Fraction
def orbit(x):
    n = K = 0; last_odd = None; odds = []
    while x != 1:
        if x & 1:
            odds.append(x); last_odd = x; x = 3 * x + 1; n += 1
        else:
            s = (x & -x).bit_length() - 1; x >>= s; K += s
    return n, K, last_odd, odds
def main(out):
    L = []; hits = []; pairs = {}
    for b in range(0, 971):
        n, K, door, odds = orbit(3 ** b)
        N = n + b
        # exact identity 3^N * P = 2^K with P = prod (1 + 1/(3x)) over odd values  (checked exactly for small b below)
        pairs.setdefault((N, K), []).append(b)
        if (N, K) == (971, 1539): hits.append(b)
    L.append(f"seeds 3^b, b = 0..970: {len(pairs)} distinct landing pairs")
    best = sorted(pairs.items(), key=lambda kv: kv[0][1] - kv[0][0] * math.log2(3))[:8]
    for (N, K), bs in best:
        L.append(f"  pair ({N}, {K}) eps = {K - N*math.log2(3):.6e} seeds b in [{min(bs)}, {max(bs)}] ({len(bs)})")
    L.append(f"pairs with N = 971: {[k for k in pairs if k[0] == 971]}")
    L.append(f"pairs with K = 1539: {[k for k in pairs if k[1] == 1539]}")
    L.append(f"seeds landing on (971, 1539): {hits}")
    # exact identity check on b = 62 (the (306, 485) landing) with Fractions
    n, K, door, odds = orbit(3 ** 62); P = Fraction(1)
    for x in odds: P *= Fraction(3 * x + 1, 3 * x)
    L.append(f"exact identity at b = 62: pair ({n + 62}, {K}), door {door}, 3^N * P == 2^K: {3 ** (n + 62) * P == 2 ** K}")
    open(out, 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
    return not hits
if __name__ == '__main__':
    main(sys.argv[1])
