"""Build 536 E1: re-walk the beam's weight-25 (and 26) witnesses in exact rationals, and check tree membership.
Walk (Fractions, independent of every engine): x = B/D starts at 1/2; e = k mod 2; e = 1: dies iff 3x <= 1, else x -> (3x - 1)/2;
e = 0: x -> min(3x, 1)/2; k -> (3k + e)/2.  Membership: every prefix r_j (lowest j bits) must have T(r_j) > (its next bit), i.e. the
next bit is a legal child position topbit < a <= T - 1.
usage: python3 -I -B e1_536.py BEAMFILE OUT"""
import sys
from fractions import Fraction as Fr
def T_of(n):
    k, x, t = n, Fr(1, 2), 0
    while True:
        e = k & 1
        if e:
            if 3 * x <= 1: return t + 1
            x = (3 * x - 1) / 2
        else: x = min(3 * x, Fr(1)) / 2
        k = (3 * k + e) // 2; t += 1
def main(beam, out):
    L = []
    rows = {int(l.split()[0]): l.split() for l in open(beam) if l[0].isdigit()}
    for K in (24, 25, 26):
        r = rows[K]; Lb = int(r[1]); bits = list(map(int, r[3:])); n = sum(1 << b for b in bits)
        T = T_of(n); legal = all(T_of(sum(1 << b for b in bits[:j])) - 1 >= bits[j] for j in range(1, len(bits)))
        L.append(f'K {K}: beam L = {Lb}; witness bits {" ".join(map(str, bits))}; popcount {bin(n).count("1")}; exact Fraction walk T = {T}; '
                 f'every prefix outlives its next bit: {legal}')
    open(out, 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
