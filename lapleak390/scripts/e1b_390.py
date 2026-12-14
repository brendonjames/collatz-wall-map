#!/usr/bin/env python3
"""e1b_390.py -- sampled weight tax at (46, 29) and (65, 41), and long-tape checks at (27, 17).
For each sampled word: x(W) = C/D, gcd, the one-density of its 2-adic tape measured over NBITS bits past the preperiod
(MEASURED), plus the exact density whenever the reduced denominator is small enough to enumerate its coset.
usage: python3 -I -B e1b_390.py OUT NSAMP NBITS SEED"""
import sys, random, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/lapleak390/scripts')
from fractions import Fraction
from math import comb
from loops390 import *
import mpmath
L23 = mpmath.log(3, 2)

def triples(K, U):
    out = []
    for l in range(0, U // 2 + 1):
        s = U - 2 * l; h = K - 2 * s - 3 * l
        if h >= 0: out.append((h, s, l))
    return out

def rand_word(K, U, rng):
    tr = triples(K, U); wts = [comb(h + s + l, h) * comb(s + l, s) * 2 ** l for h, s, l in tr]
    h, s, l = rng.choices(tr, weights=wts)[0]
    letters = ['H'] * h + ['S'] * s + [rng.choice('Ll') for _ in range(l)]
    rng.shuffle(letters); return ''.join(letters)

def main():
    outp, NS, NB, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(seed); o = open(outp, 'w')
    def w(x=''): o.write(x + '\n'); o.flush(); print(x)
    for K, U in [(27, 17), (46, 29), (65, 41)]:
        D = 2 ** K - 3 ** U; t0 = time.time()
        w(f'== (Kb, U) = ({K}, {U}), D = {D}, leak {mpmath.nstr(K - U * L23, 10)}; {NS} random words (uniform over all words), tape measured over {NB} bits')
        ys = []; rhos = []
        for k in range(NS):
            wd = rand_word(K, U, rng)
            K_, U_, C, D_, g, Dr, a = periodic_point(wd)
            l = wd.count('L') + wd.count('l')
            pre = K + 8
            T = tape(C, D, pre + NB) >> pre
            rho = Fraction(S2(T), NB)
            ex = ''
            if Dr <= 2 * 10 ** 6:
                r, pi = CosetTable(Dr).density(a); ex = f' exact rho {r} (period {pi})'
            ys.append(l / (float(rho) * K)); rhos.append(float(rho))
            if k < 8 or g > 1:
                w(f'   {wd}: l={l} gcd(C,D)={g} Dr={Dr} measured rho={float(rho):.5f}{ex} tax {float(rho) * K:.3f} bits/lap yield {ys[-1]:.4f}')
        import statistics as st
        w(f'   rho over {NS} words: min {min(rhos):.5f} mean {st.mean(rhos):.5f} max {max(rhos):.5f}; '
          f'yield min {min(ys):.4f} mean {st.mean(ys):.4f} max {max(ys):.4f} long steps per weight bit ({time.time() - t0:.1f} s)')
        # the most long-heavy word possible at this (K, U): the triple with largest l
        h, s, l = max(triples(K, U), key=lambda t: t[2])
        w(f'   ceiling with rho = 1/2: l_max / (Kb/2) = {l}/{K / 2} = {l / (K / 2):.4f}')
        w()
    o.close()

main()
