#!/usr/bin/env python3
"""Exact comparison of a 317 checkpoint ("T t n peak" + "Lhex tbL Rhex tbR", state AFTER step t,
x = p^(J-1) X0 / q^J with J = t - tb + 1) against a 330 checkpoint ("W t n peak BLK 0" + "H ageL ML ageR MR",
state BEFORE step t, x = q^BLK H + M / 2^(s age)). Both sides turn into exact rationals as (numerator, power of 2)."""
import sys
def main(f317, f330, p, s):
    q = 1 << s
    a = open(f317); T, n, pk = a.readline().split()[1:4]; T = int(T); n = int(n)
    b = open(f330); hd = b.readline().split(); t2, n2, BLK = int(hd[1]), int(hd[2]), int(hd[4])
    print("317: t=%d n=%d | 330: next=%d n=%d BLK=%d" % (T, n, t2, n2, BLK))
    assert t2 == T + 1 and n == n2, "state times/counts differ"
    pw = {}
    def P(e):
        if e not in pw: pw[e] = p ** e
        return pw[e]
    def x317(hx, tb):
        J = T - tb + 1; return (P(J - 1) * int(hx, 16), s * J)        # value = num / 2^den
    def x330(H, age, M):
        e = s * age; return ((H << (s * BLK + e)) + int(M, 16), e)
    def same(u, v):
        (a1, e1), (a2, e2) = u, v
        return a1 << max(0, e2 - e1) == a2 << max(0, e1 - e2)
    A1 = []; A2 = []; maxbits = 0
    def key(u):  # floor and 512 fractional bits: a sort key only; equality is checked exactly below
        n, e = u; return n >> max(0, e - 512) if e >= 512 else n << (512 - e)
    for i in range(n):
        L1, tL, R1, tR = a.readline().split(); H, aL, ML, aR, MR = b.readline().split()
        H = int(H, 16)
        u, w = x317(L1, int(tL)), x317(R1, int(tR)); v, z = x330(H, int(aL), ML), x330(H, int(aR), MR)
        maxbits = max(maxbits, u[0].bit_length())
        A1.append((key(u), key(w), u, w)); A2.append((key(v), key(z), v, z))
    A1.sort(key=lambda r: (r[0], r[1])); A2.sort(key=lambda r: (r[0], r[1]))
    bad = 0
    for r1, r2 in zip(A1, A2):
        if not (same(r1[2], r2[2]) and same(r1[3], r2[3])):
            bad += 1
    print("pieces compared %d (as sorted sets), mismatches %d, max numerator bits %d" % (n, bad, maxbits))
    print("STATE_IDENTICAL" if bad == 0 else "STATE_DIFFERS")
if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
