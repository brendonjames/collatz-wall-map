#!/usr/bin/env python3
"""2-adic / Fermat lifter for fold331 survivors (valid for i >= 301, so the bracket 1 + 3^x + 3^y + 3^z is 0 mod 2^N
for every N <= 301).  A survivor gives exponent residues mod 7776 = 2^5 * 243; level e means residues mod 2^e * 243.
Going e -> e+1 each free residue x becomes x or x + 2^e*243.  Tests at level e:
   2-adic : 1 + T + sum 3^x = 0 (mod 2^(e+2))          (3^x mod 2^(e+2) depends on x mod 2^e)
   primes : 1 + T + sum 3^x = Q 2^i (mod G) for every prime G with ord_G(2) | 7776 (so Q mod G and 2^i mod G are
            fixed by the class) and ord_G(3) | 2^e * 243.
usage: lift331.py fold_output.txt classes.txt EMAX [PLIM]"""
import sys, re, time, math
sys.path.insert(0, '/mnt/project-files/twobitfold331/scripts')
def primes_upto(n):
    import numpy as np
    s = np.ones(n // 2, dtype=bool); s[0] = False
    for k in range(3, int(n ** 0.5) + 1, 2):
        if s[k // 2]: s[k * k // 2::k] = False
    return (2 * np.nonzero(s)[0] + 1).tolist()
def order(a, p, cands):
    for d in cands:
        if pow(a, d, p) == 1: return d
def divisors(n):
    ds = [1]
    for q, e in ((2, 0), (3, 0)): pass
    return sorted(d for d in range(1, n + 1) if n % d == 0)
def main(fout, fcls, EMAX, PLIM=10 ** 7):
    cls = {}
    for l in open(fcls):
        w = l.split(); cls[w[0]] = (int(w[1]),)
    BIG3 = 2 ** EMAX * 243
    D2 = divisors(7776); 
    PR = []
    for p in primes_upto(PLIM):
        if p < 5: continue
        if pow(2, 7776, p) != 1 or pow(3, BIG3, p) != 1: continue
        o2 = order(2, p, D2)
        o3 = min(d for d in [2 ** a * 3 ** b for a in range(EMAX + 1) for b in range(6)] if pow(3, d, p) == 1)
        PR.append((p, o2, o3))
    print("lifting primes (p, ord2, ord3):", PR)
    surv = []
    for l in open(fout):
        mm = re.match(r'SURV (m(\d+)_a(\d+)) k=(\d+) E=\{([\d,]*)\} i%7776=(\d+) free=([\d,]*)', l)
        if mm: surv.append(mm)
    print(len(surv), "survivors to lift")
    out = []
    for mm in surv:
        lab, mc, a1, k, E, i, fr = mm[1], int(mm[2]), int(mm[3]), int(mm[4]), mm[5], int(mm[6]), mm[7]
        E = [int(x) for x in E.split(',')] if E else []; fr = [int(x) for x in fr.split(',')] if fr else []
        m_rep = mc if mc > 0 else 7776
        T = sum(3 ** x for x in E)
        def Qmod(G): return (1 + pow(2, m_rep, G)) * pow(3, -a1, G) % G
        tgt = {G: (Qmod(G) * pow(2, i, G) - 1 - T) % G for G, _, _ in PR}
        states = [tuple(fr)]; e = 5; hist = []
        def ok(st, e):
            mod2 = 2 ** (e + 2)
            if (1 + T + sum(pow(3, x, mod2) for x in st)) % mod2: return False
            per = 2 ** e * 243
            for G, o2, o3 in PR:
                if per % o3: continue
                if (sum(pow(3, x, G) for x in st) - tgt[G]) % G: return False
            return True
        states = [s for s in states if ok(s, 5)]
        hist.append((5, len(states)))
        while states and e < EMAX:
            step = 2 ** e * 243; e += 1; new = []
            for st in states:
                r = len(st)
                for b in range(1 << r):
                    cand = tuple(x + step * ((b >> t) & 1) for t, x in enumerate(st))
                    if ok(cand, e): new.append(cand)
            states = new; hist.append((e, len(states)))
        out.append((lab, E, i, fr, hist, states[:3]))
        print("%-12s E=%-10s i=%-5d free=%-18s levels:" % (lab, E, i, fr), " ".join("e%d:%d" % h for h in hist),
              "-> DEAD at e=%d" % hist[-1][0] if not states else "-> ALIVE at e=%d (%d)" % (e, len(states)), flush=True)
    alive = [o for o in out if o[5]]
    print("SUMMARY: %d survivors lifted to e <= %d, %d still alive" % (len(out), EMAX, len(alive)))
if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 7)
