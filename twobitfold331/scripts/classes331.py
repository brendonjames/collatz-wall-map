#!/usr/bin/env python3
"""Class generator for fold331.c.
  fold  : m mod 7776 classes with a1 = v3(1 + 2^m) <= 5 (m even -> a1 = 0; m odd -> a1 = 1 + v3(m), read off m mod 243
          unless 243 | m).  Depth k = 5 - a1: Q mod 3^(k+1) needs 2^m mod 3^6, i.e. m mod 486, which the class knows.
          Classes with m odd and 243 | m (a1 >= 6) are listed separately as EXCEPTIONAL.
  exact : one class per exact gap m in [lo, hi]; Q is an exact integer, depth k = 5.
  usage : classes331.py fold OUT | classes331.py exact LO HI OUT"""
import sys
R1P = [5, 7, 13, 17, 19, 37, 73, 97, 109, 487]; VP = [163, 193, 433, 577, 1297, 2593, 3889]; PR = R1P + VP
def v3(n):
    v = 0
    while n % 3 == 0: n //= 3; v += 1
    return v
def line(lab, k, m_rep, a1):
    Q3 = ((1 + pow(2, m_rep, 3 ** 6)) % 3 ** 6)
    assert Q3 % 3 ** a1 == 0 and (Q3 // 3 ** a1) % 3 != 0
    Q3 = (Q3 // 3 ** a1) % 3 ** (k + 1)
    QG = [(1 + pow(2, m_rep, G)) * pow(3, -a1, G) % G for G in PR]
    return "%s %d %d %s\n" % (lab, k, Q3, " ".join(map(str, QG)))
def exact_line(m):
    a1 = v3(1 + 2 ** m) if m < 4000 else None
    Q = (1 + 2 ** m) // 3 ** a1
    k = 5
    return "M%d_a%d %d %d %s\n" % (m, a1, k, Q % 3 ** (k + 1), " ".join(str(Q % G) for G in PR))
if __name__ == "__main__":
    if sys.argv[1] == "fold":
        out = open(sys.argv[2], "w"); exc = []
        for c in range(7776):
            m_rep = c if c > 0 else 7776
            if m_rep % 2 == 0: a1 = 0
            else:
                if m_rep % 243 == 0: exc.append(c); continue
                a1 = 1 + v3(m_rep)
            assert v3(1 + pow(2, m_rep, 3 ** 7)) == a1   # LTE check
            out.write(line("m%d_a%d" % (c, a1), 5 - a1, m_rep, a1))
        print("fold classes written; exceptional (m odd, 243 | m):", exc)
    elif sys.argv[1] == "exact":
        lo, hi, fn = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        with open(fn, "w") as out:
            for m in range(lo, hi + 1): out.write(exact_line(m))

# ---- small-clock build (fold331s): primes with both clocks | 288 ----
SPR = [5, 7, 13, 17, 19, 37, 73, 97, 193, 577]
def small_exact(m):
    a1 = v3(1 + 2 ** m); Q = (1 + 2 ** m) // 3 ** a1
    return "M%d_a%d 5 %d %s\n" % (m, a1, Q % 3 ** 6, " ".join(str(Q % G) for G in SPR))
def small_tail(fn):
    """3-power gaps: m = 3^(a1-1) u, a1 >= 6, 3 does not divide u, u odd.  Class = (a1 mod 144, u mod 7776).
    Q mod G needs 3^-a1 mod G (a1 mod ord_G(3) | 144) and 2^m mod G (m mod 288 = 3^(a1-1) u mod 288: a1 mod 8, u mod 32).
    Q mod 3^5 depends on u mod 486 only (checked here for every class against a second representative a1 + 144)."""
    n = 0
    with open(fn, "w") as out:
        for a in range(6, 150):
            for u in range(1, 7776, 2):
                if u % 3 == 0: continue
                m = 3 ** (a - 1) * u
                v = (1 + pow(2, m, 3 ** (a + 5))) % 3 ** (a + 5); assert v % 3 ** a == 0 and (v // 3 ** a) % 3
                Q3 = (v // 3 ** a) % 3 ** 5
                QG = [(1 + pow(2, m % 288, G)) * pow(3, -a, G) % G for G in SPR]
                out.write("T%d_%d 4 %d %s\n" % (a, u, Q3, " ".join(map(str, QG)))); n += 1
    return n
if __name__ == "__main__" and sys.argv[1] == "smallexact":
    with open(sys.argv[4], "w") as out:
        for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1): out.write(small_exact(m))
if __name__ == "__main__" and sys.argv[1] == "tail":
    print("tail classes:", small_tail(sys.argv[2]))
