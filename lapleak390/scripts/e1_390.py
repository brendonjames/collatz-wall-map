#!/usr/bin/env python3
"""e1_390.py -- E1 for Build 390: exact weight tax of every B_{3,2} loop at (Kb, U) = (8, 5) and (27, 17);
small-Kb complete spectrum (every contracting word with Kb <= KMAX); real-map shadow checks.
usage: python3 -I -B e1_390.py OUTDIR KMAX"""
import sys, itertools, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/lapleak390/scripts')
from fractions import Fraction
from loops390 import *
import mpmath
mpmath.mp.dps = 30
L23 = mpmath.log(3, 2)
SADDLE = Fraction(42553, 10000)

def words_for(K, U):
    for l in range(0, U // 2 + 1):
        s = U - 2 * l; h = K - 2 * s - 3 * l
        if h < 0: continue
        n = h + s + l
        for pos in itertools.combinations(range(n), l):
            rest = [i for i in range(n) if i not in pos]
            for spos in itertools.combinations(rest, s):
                base = ['H'] * n
                for i in spos: base[i] = 'S'
                for kinds in itertools.product('Ll', repeat=l):
                    wd = base[:]
                    for i, k in zip(pos, kinds): wd[i] = k
                    yield ''.join(wd)

def census(K, U, out, tables, show=20):
    D = 2 ** K - 3 ** U; t0 = time.time()
    rows = []; ints = 0
    for wd in words_for(K, U):
        K_, U_, C, D_, g, Dr, a = periodic_point(wd)
        assert (K_, U_) == (K, U) and D_ == D
        l = wd.count('L') + wd.count('l')
        if Dr == 1:
            ints += 1; rows.append((wd, l, g, Dr, Fraction(0), 1, None)); continue
        if Dr not in tables: tables[Dr] = CosetTable(Dr)
        rho, pi = tables[Dr].density(a)
        tax = rho * K
        rows.append((wd, l, g, Dr, rho, pi, Fraction(l) / tax))
    nz = [r for r in rows if r[6] is not None]
    best = max(nz, key=lambda r: r[6]); worst = min(nz, key=lambda r: r[6])
    from collections import Counter
    rc = Counter((r[3], r[4]) for r in nz)
    out(f'== (Kb, U) = ({K}, {U}): D = {D}, leak {mpmath.nstr(K - U * L23, 12)} bits/lap, {len(rows)} words, '
        f'{ints} with integer x(W), {time.time() - t0:.1f} s')
    out(f'   (Dr, one-density rho) classes: ' + ', '.join(f'(Dr={d}, rho={r}): {c}' for (d, r), c in sorted(rc.items(), key=lambda z: (z[0][0], z[0][1]))))
    out(f'   BEST yield  {best[0]}: l={best[1]}, gcd={best[2]}, Dr={best[3]}, period {best[5]}, rho={best[4]} -> tax {best[4] * K} bits/lap, '
        f'yield l/tax = {best[6]} = {float(best[6]):.4f} long steps per weight bit  (cone saddle 4.2553: ratio {float(SADDLE / best[6]):.2f}x)')
    out(f'   WORST yield {worst[0]}: rho={worst[4]}, yield {float(worst[6]):.4f}')
    for r in rows[:show]:
        out(f'     {r[0]:<12} l={r[1]} gcd(C,D)={r[2]} Dr={r[3]} period={r[5]} rho={r[4]} yield={"inf" if r[6] is None else f"{float(r[6]):.4f}"}')
    return rows

def shadow_check(wd, R, out):
    K, U, C, D, g, Dr, a = periodic_point(wd)
    X = tape(C, D, R * K)
    X2 = X + 2 ** (R * K + 3)          # a seed above the tape with one extra bit
    lets, y = run_letters(X2, R * len(wd))
    ok = lets == wd * R
    out(f'   real-map shadow {wd} x {R} laps: X = x(W) mod 2^{R * K} + 2^{R * K + 3}, letters match W^R: {ok}; '
        f'weight of X = {S2(X2)} = {S2(X2) / R:.3f} per lap (Kb = {K}); x(W) = {C}/{D}')
    return ok

def main():
    od, KMAX = sys.argv[1], int(sys.argv[2])
    o = open(od + '/E1_census.txt', 'w')
    def out(x=''): o.write(x + '\n'); o.flush(); print(x)
    tables = {}
    out('#### E1 exact weight tax of B_{3,2} loops.  rho = one-density of the 2-adic tape of x(W) (exact), tax = rho*Kb per lap,')
    out('#### yield = long steps per lap / tax.  Integer x(W) (Dr = 1) pays zero tax.')
    r85 = census(8, 5, out, tables, show=12)
    for wd, *_ in r85:
        shadow_check(wd, 12, out)
    out()
    r27 = census(27, 17, out, tables, show=10)
    for wd in [r27[0][0], max((r for r in r27 if r[6] is not None), key=lambda r: r[6])[0]]:
        shadow_check(wd, 8, out)
    out()
    out(f'#### complete small spectrum: every contracting word (2^Kb > 3^U, at least one S/L letter) with Kb <= {KMAX}')
    out(f'{"Kb":>3} {"U":>3} {"leak":>8} {"words":>9} {"int x(W)":>8} {"best yield":>11} {"best word":<18} {"Dr":>8} {"rho":>8}   min rho')
    glob = []
    for K in range(1, KMAX + 1):
        for U in range(1, K + 1):
            if not 2 ** K > 3 ** U or 3 * U > 2 * K: continue
            best = None; n = 0; ints = 0; minrho = None
            for wd in words_for(K, U):
                n += 1
                K_, U_, C, D, g, Dr, a = periodic_point(wd)
                l = wd.count('L') + wd.count('l')
                if Dr == 1: ints += 1; continue
                if Dr not in tables: tables[Dr] = CosetTable(Dr)
                rho, pi = tables[Dr].density(a)
                if minrho is None or rho < minrho: minrho = rho
                if l == 0: continue
                y = Fraction(l) / (rho * K)
                if best is None or y > best[0]: best = (y, wd, Dr, rho)
            if best:
                glob.append((best[0], K, U, best[1], best[2], best[3]))
                out(f'{K:>3} {U:>3} {mpmath.nstr(K - U * L23, 4):>8} {n:>9} {ints:>8} {float(best[0]):>11.4f} {best[1]:<18} {best[2]:>8} {str(best[3]):>8}   {minrho}')
    g = max(glob)
    out(f'GLOBAL best yield for Kb <= {KMAX}: {float(g[0]):.4f} long steps per weight bit, word {g[3]} at ({g[1]}, {g[2]}), Dr {g[4]}, rho {g[5]}')
    out('integer periodic points found (Dr = 1), all Kb <= KMAX: listed in E1_integer_loops.txt')
    o.close()
    o2 = open(od + '/E1_integer_loops.txt', 'w')
    seen = set()
    for K in range(1, KMAX + 1):
        for U in range(0, K + 1):
            if not 2 ** K > 3 ** U or 3 * U > 2 * K: continue
            for wd in words_for(K, U):
                K_, U_, C, D, g, Dr, a = periodic_point(wd)
                if Dr == 1 and C // D not in seen:
                    seen.add(C // D); o2.write(f'x = {C // D} from word {wd} (Kb={K}, U={U})\n')
    o2.write(f'distinct integer periodic points: {sorted(seen)}\n'); o2.close()
    print('integers', sorted(seen))

main()
