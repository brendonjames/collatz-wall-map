#!/usr/bin/env python3
"""Lifter for the 3-power-gap tail (fold331s survivors, labels T<a1>_<u>).  State at level e:
   a1 residue mod 2^e * 9 (>= 6), exponent residues mod 2^e * 9, with u (mod 7776) and i (mod 2592) fixed by the survivor.
e -> e+1 lifts a1 and every free exponent by 0 or 2^e * 9.  Tests at level e (valid for i >= e + 2):
   2-adic : 1 + T + sum 3^x = 0 mod 2^(e+2)
   primes : G with ord_G(3) | 2^e * 9 (so 3^x and 3^-a1 are known), ord_G(2) | 2592 (2^i known) and the 2-part of
            ord_G(2) <= 32 (2^m known: m = 3^(a1-1) u, m mod 2^5 needs a1 mod 8 and u mod 32; the 3-part of m is 0 mod 9).
usage: lifttail331.py tail_output.txt EMAX"""
import sys, re
def main(fn, EMAX):
    cand = [5, 7, 13, 17, 19, 37, 73, 97, 193, 577, 257, 1153, 65537, 41, 109, 163, 433, 1297, 2593, 3889, 10369, 487]
    PR = []
    for G in cand:
        o2 = next(d for d in range(1, G) if pow(2, d, G) == 1); o3 = next(d for d in range(1, G) if pow(3, d, G) == 1)
        two2 = o2 & -o2
        if 2592 % o2 == 0 and two2 <= 32 and (o2 // two2) % 1 == 0 and 9 % (o3 // (o3 & -o3)) == 0:
            PR.append((G, o2, o3))
    print("tail lifting primes (G, ord2, ord3):", PR)
    surv = []
    for l in open(fn):
        mm = re.match(r'SURV T(\d+)_(\d+) k=(\d+) E=\{([\d,]*)\} i%2592=(\d+) free=([\d,]*)', l)
        if mm: surv.append(mm)
    print(len(surv), "tail survivors")
    alive_total = 0; deaths = {}
    for mm in surv:
        a, u, k, E, i, fr = int(mm[1]), int(mm[2]), int(mm[3]), mm[4], int(mm[5]), mm[6]
        E = [int(x) for x in E.split(',')] if E else []; fr = [int(x) for x in fr.split(',')] if fr else []
        T = sum(3 ** x for x in E)
        def ok(st, e):
            a1 = st[0]; xs = st[1:]; mod2 = 2 ** (e + 2)
            if (1 + T + sum(pow(3, x, mod2) for x in xs)) % mod2: return False
            per = 2 ** e * 9
            for G, o2, o3 in PR:
                if per % o3: continue
                m = pow(3, a1 - 1, 2592 * 32) * u % (2592 * 32)    # m mod a multiple of o2 (valid: a1 >= 6 so 3^(a1-1) = 0 mod 9)
                Q = (1 + pow(2, m % o2, G)) * pow(3, -a1, G) % G
                if (1 + T + sum(pow(3, x, G) for x in xs) - Q * pow(2, i, G)) % G: return False
            return True
        e = 4; states = [tuple([a] + fr)]; states = [s for s in states if ok(s, 4)]; hist = [(4, len(states))]
        while states and e < EMAX:
            step = 2 ** e * 9; e += 1; new = []
            for st in states:
                for b in range(1 << len(st)):
                    c = tuple(x + step * ((b >> t) & 1) for t, x in enumerate(st))
                    if ok(c, e): new.append(c)
            states = new; hist.append((e, len(states)))
        d = hist[-1][0] if not states else None
        deaths[d] = deaths.get(d, 0) + 1
        if states: alive_total += 1; print("ALIVE", mm[0], hist, states[:2], flush=True)
    print("death level histogram (e: count; None = alive at EMAX):", sorted(deaths.items(), key=lambda t: (t[0] is None, t[0] or 0)))
    print("SUMMARY: %d tail survivors, %d alive at e = %d" % (len(surv), alive_total, EMAX))
if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]))
