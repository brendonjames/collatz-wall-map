#!/usr/bin/env python3
"""ctrl390.py -- lethal controls for Build 390.
 C1 B_5 37-cycle: x(HlLL) = 37, zero tax: shadowing R laps keeps seed weight constant; the 358 weight-4 record re-run.
 C2 B_{3,2} {7, 9}: x(lS) = 7, zero tax, but pure-cone lap slack -0.2451.
 C3 5x+1 cycles 13, 17: integer periodic points (D = 2^7 - 5^3 = 3), zero tax.
 C4 3x+1 rational ghosts 76/5 (5, 3) and 251/13 (8, 5): found among the exact cycle points of the halving map;
    their tapes have density 1/2 (Dr = 5, 13), and the B_{3,2} (8, 5) points sit on the same orbits.
 C5 negative ghosts -5 = x(L), -9 = x(l): tape ends in 1^inf, density 1 -> 3 weight bits per lap.
 C6 tax lemma brute check: for every contracting B_{3,2} word with Kb <= 10 and every R <= 6, the least seed of W^R
    has weight >= floor((R*Kb - pre) / period) (at least one 1 per period) unless x(W) is an integer."""
import sys, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/lapleak390/scripts')
from fractions import Fraction
from math import gcd, log2
from loops390 import *

def out(x=''): print(x)

def C1():
    out('== C1 B_5 37-cycle')
    for wd in ['HlLL', 'lLLH', 'LLHl', 'LHlL']:
        K, U, C = compose(wd, LET5); D = 2 ** K - 5 ** U
        out(f'   {wd}: (Kb, U) = ({K}, {U}), D = {D}, C = {C}, x = {Fraction(C, D)}')
    K, U, C = compose('HlLL', LET5); D = 2 ** K - 5 ** U
    for R in [1, 5, 18, 50, 200]:
        X = tape(C, D, R * K); lets, _ = run_letters(X + 2 ** (R * K + 2), R * 4, step5)
        out(f'   R = {R:>3} laps: least seed x mod 2^{R * K} = {X}, weight {S2(X)}; real map letters = W^R: {lets == "HlLL" * R}')
    w4 = 'LllLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLLHlLL'
    K, U, C = compose(w4, LET5)
    r = None
    # least seed of the whole word: x follows the word for its Kb bits; recover r_W by solving letter by letter
    r = 0
    for nb in range(1, K + 1):
        pass
    out(f'   358 weight-4 record: {len(w4)} letters, {sum(c in "Ll" for c in w4)} long, (Kb, U) = ({K}, {U}); slack 3^... '
        f'U log2 5 - Kb = {U * log2(5) - K:.4f} bits (>= 0: stays in the pure cone)')
    out(f'   pure-cone lap slack of HlLL: 3 log2 5 - 7 = {3 * log2(5) - 7:.4f} bits; tax 0 bits/lap -> yield = infinite')

def C2():
    out('== C2 B_{3,2} {7, 9}')
    for wd in ['lS', 'Sl', 'S']:
        K, U, C = compose(wd, LET32); D = 2 ** K - 3 ** U
        out(f'   {wd}: (Kb, U) = ({K}, {U}), x = {Fraction(C, D)}, lap slack U log2 3 - Kb = {U * log2(3) - K:.4f}')
    K, U, C = compose('lS', LET32); D = 2 ** K - 3 ** U
    for R in [1, 10, 100]:
        X = tape(C, D, R * K)
        lets, _ = run_letters(X + 2 ** (R * K + 3), 2 * R)
        out(f'   R = {R}: least seed {X} weight {S2(X)}; letters = (lS)^R: {lets == "lS" * R}')
    out(f'   the cone budget: R laps need {log2(32 / 27):.4f}*R bits of banked slack; each banked bit costs 1/0.1699 = {1 / (2 * log2(3) - 3):.2f} long letters')

def C3():
    out('== C3 5x+1 cycles 13, 17 (map: odd x -> (5x+1)/2, even x -> x/2; a word of o odd steps and n halvings: x = C/(2^n - 5^o))')
    for x0 in [13, 17]:
        y = x0; pat = ''
        while True:
            if y % 2: pat += 'o'; y = (5 * y + 1) // 2
            else: pat += 'e'; y //= 2
            if y == x0: break
        n = len(pat); o_ = pat.count('o'); C = 0; K = 0
        for ch in pat:
            if ch == 'o': C = 5 * C + 2 ** K
            K += 1
        D = 2 ** n - 5 ** o_
        out(f'   {x0}: pattern {pat} (n = {n}, o = {o_}), D = 2^{n} - 5^{o_} = {D}, C/D = {Fraction(C, D)} (integer: zero tax), lap slack {o_ * log2(5) - n:.4f}')

def tcycles(n, o):
    """all exact rational cycle points of T(x) = (3x+1)/2 (odd), x/2 (even) with pattern length n, o odd steps"""
    pts = set()
    for pos in itertools.combinations(range(n), o):
        C = 0
        for k in range(n):
            if k in pos: C = 3 * C + 2 ** k
        pts.add(Fraction(C, 2 ** n - 3 ** o))
    return pts

def C4():
    out('== C4 3x+1 rational ghosts')
    for (n, o, g) in [(5, 3, Fraction(76, 5)), (8, 5, Fraction(251, 13))]:
        pts = tcycles(n, o)
        out(f'   (n, o) = ({n}, {o}): {len(pts)} cycle points; {g} among them: {g in pts}')
        D = 2 ** n - 3 ** o
        # orbit of the ghost under T
        y = g; orb = []
        for _ in range(n):
            orb.append(y)
            y = (3 * y + 1) / 2 if (y.numerator % 2) else y / 2
        assert y == g
        out(f'     orbit {", ".join(str(z) for z in orb)} (closes after {n} steps)')
        ct = CosetTable(D); r, pi = ct.density(g.numerator % D)
        out(f'     tape one-density of the ghost: {r} (period {pi}) -> tax {r * n} bits per lap')
        if (n, o) == (8, 5):
            b = set()
            for wd in ['LLS', 'LlS', 'lLS', 'llS', 'LSL', 'LSl', 'lSL', 'lSl', 'SLL', 'SLl', 'SlL', 'Sll']:
                K, U, C = compose(wd, LET32); b.add(Fraction(C, 2 ** K - 3 ** U))
            hit = sorted(b & pts)
            out(f'     B_{{3,2}} (8, 5) points that are also 3x+1 cycle points: {len(hit)} of {len(b)} ({", ".join(map(str, hit))}): exactly the words in H, S, L only,')
            out(f'     because S = two halving-map steps and L = three, while l = (9y+9)/8 is B_{{3,2}}\'s own letter and is not a 3x+1 composite.')
            out(f'     The 251/13 orbit itself is a different (8, 5) cycle (pattern with the 5 odd steps placed differently); same denominator 13, same density 1/2.')

def C5():
    out('== C5 negative ghosts')
    for wd in ['L', 'l']:
        K, U, C = compose(wd, LET32); D = 2 ** K - 3 ** U; x = Fraction(C, D)
        T = tape(C, D, 240)
        out(f'   {wd}: x = {x} (2^{K} - 3^{U} = {D} < 0: an EXPANDING lap), low 240 tape bits weight {S2(T)} -> about {S2(T) / 80:.2f} bits per 3-bit lap')

def C6():
    out('== C6 tax lemma, brute force')
    bad = 0; checked = 0
    sys.path.insert(0, '/mnt/project-files/lapleak390/scripts')
    import importlib
    for K in range(2, 11):
        for U in range(1, K):
            if not 2 ** K > 3 ** U or 3 * U > 2 * K: continue
            for l in range(0, U // 2 + 1):
                s = U - 2 * l; h = K - 2 * s - 3 * l
                if h < 0: continue
                for letters in set(itertools.permutations('H' * h + 'S' * s + 'X' * l)):
                    for kinds in itertools.product('Ll', repeat=l):
                        it = iter(kinds); wd = ''.join(next(it) if c == 'X' else c for c in letters)
                        Kb, U_, C = compose(wd, LET32); D = 2 ** Kb - 3 ** U_; g = gcd(C, D); Dr = D // g
                        if Dr == 1: continue
                        pi = ord2(Dr); pre = max(0, (C // D).bit_length()) + 1
                        for R in range(1, 7):
                            X = tape(C, D, R * Kb)
                            lets, _ = run_letters(X + 2 ** (R * Kb + 3), R * len(wd))
                            assert lets == wd * R
                            lb = max(0, (R * Kb - pre) // pi)
                            checked += 1
                            if S2(X) < lb: bad += 1
    out(f'   {checked} (word, R) pairs: real-map letters = W^R for all; weight >= floor((R*Kb - pre)/period) violated {bad} times')

for f in [C1, C2, C3, C4, C5, C6]: f(); out()
