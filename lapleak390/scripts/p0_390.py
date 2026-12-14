#!/usr/bin/env python3
"""p0_390.py -- P0 for Build 390.
  P0.1 realizability: (Kb, U) is the (bits, powers-of-3) count of a nonempty B_{3,2} word iff 3U <= 2Kb (Kb >= 1).
       Proof check by brute force over (h, s, l) for Kb <= 120, and the implication 2^Kb > 3^U  =>  3U < 2Kb.
  P0.2 record table: every Kb <= 500 whose best positive leak Kb - U log2 3 (U = largest with 3^U < 2^Kb)
       beats all smaller Kb; exact sign by integer comparison, value to 30 digits, realizable (h, s, l) triples,
       word counts, D = 2^Kb - 3^U and its factorization, and ord_D(2)."""
import sys
sys.dont_write_bytecode = True
from math import comb
from sympy import factorint, n_order, log, Integer
import mpmath
mpmath.mp.dps = 50
L23 = mpmath.log(3, 2)

def triples(K, U):
    out = []
    for l in range(0, U // 2 + 1):
        s = U - 2 * l; h = K - 2 * s - 3 * l
        if h >= 0: out.append((h, s, l))
    return out

def nwords(h, s, l): return comb(h + s + l, h) * comb(s + l, s) * 2 ** l

def main(out):
    o = open(out, 'w')
    def w(x=''): o.write(x + '\n'); print(x)
    w('== P0.1 realizability check: nonempty (h,s,l) with h + 2s + 3l = Kb, s + 2l = U exists  <=>  3U <= 2Kb')
    bad = 0
    for K in range(1, 121):
        for U in range(0, K + 1):
            if bool(triples(K, U)) != (3 * U <= 2 * K): bad += 1
    w(f'  Kb = 1..120, U = 0..Kb: mismatches = {bad}')
    bad = 0
    for K in range(1, 2001):
        U = 0
        while 3 ** (U + 1) < 2 ** K: U += 1
        if not 3 * U < 2 * K: bad += 1
    w(f'  Kb = 1..2000: max U with 3^U < 2^Kb always has 3U < 2Kb: violations = {bad}')
    w('  (one line: 3^U < 2^Kb gives U < Kb/log2 3 < 2Kb/3 because log2 3 > 3/2, i.e. 9 > 8)')
    w()
    w('== P0.2 record-small positive leaks, Kb <= 500 (U = largest with 3^U < 2^Kb; sign checked on integers)')
    w(f'{"Kb":>4} {"U":>4} {"leak (bits/lap)":>22} {"D = 2^Kb - 3^U":>40}  factorization / ord_D(2) / triples (h,s,l): words')
    best = None; recs = []
    for K in range(1, 501):
        U = 0
        while 3 ** (U + 1) < 2 ** K: U += 1
        assert 2 ** K > 3 ** U and 2 ** K < 3 ** (U + 1)
        lk = K - U * L23
        if best is None or lk < best:
            best = lk; D = 2 ** K - 3 ** U
            f = factorint(D) if D < 10 ** 60 else None
            od = n_order(2, D) if D > 1 else 1
            tr = triples(K, U)
            trs = ', '.join(f'({h},{s},{l}): {nwords(h, s, l)}' for h, s, l in tr)
            tot = sum(nwords(*t) for t in tr)
            recs.append((K, U, lk, D))
            w(f'{K:>4} {U:>4} {mpmath.nstr(lk, 20):>22} {D:>40}  {f}  ord {od}  | {trs} | total {tot}')
    w()
    w('first record below B_5\'s 2^7/5^3 leak log2(128/125) = ' + mpmath.nstr(7 - 3 * mpmath.log(5, 2), 12) + ':')
    b5 = 7 - 3 * mpmath.log(5, 2)
    for K, U, lk, D in recs:
        if lk < b5: w(f'  (Kb, U) = ({K}, {U}), leak {mpmath.nstr(lk, 12)}'); break
    w()
    w('note: (84, 53) has 2^84 < 3^53 (84 - 53 log2 3 = ' + mpmath.nstr(84 - 53 * L23, 12) + '), so it approximates from BELOW and is not a contracting loop.')
    w(f'  exact: 3^53 - 2^84 = {3 ** 53 - 2 ** 84}')
    o.close()

main(sys.argv[1])
