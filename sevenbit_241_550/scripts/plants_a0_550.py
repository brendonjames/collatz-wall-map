#!/usr/bin/env python3
"""Build 550 lethal control for the a = 0 sieve path (W = 2, T = 24): plant exact identities 3^b + 3^c - E = (free powers of 2, all >= 24)
with 5 and 3 free bits, run sieve550 on the single cell b (plant mode) and check the planted state survives every stage including 241;
then nudge E by 2^300 and check it dies.  usage: plants_a0_550.py OUT"""
import sys, subprocess
sys.dont_write_bytecode = True
BIN = '/tmp/sieve550'; MM = 5 * 17 * 257 * 65537; T = 24
def run(nf, mask, E, b):
    a = [BIN, '2', str(nf), str(T), str(mask), '-1', str(E % (1 << T)), str(E % MM), str(E % 41), str(E % 193), str(E % 97), str(E % 414721),
         str(E % 23041), str(E % 241), '1', 'plant', str(b % (1 << (T - 2)))]
    return subprocess.run(a, capture_output=True, text=True, check=True, env={'OMP_NUM_THREADS': '1'}).stdout
PL = [((7, 1001), (25, 40, 77, 300, 1234)), ((12, 31), (24, 29, 33, 88, 501)), ((5, 777), (26, 131, 4000)), ((16, 22), (27, 64, 99))]
o = open(sys.argv[1], 'w'); good = nud = 0
for (b, c), xs in PL:
    nf = len(xs); mask = 1 << sum(x & 1 for x in xs); E = 3 ** b + 3 ** c - sum(2 ** x for x in xs)
    want_e = sorted(t % (135 * (1 << (T - 2))) for t in (b, c)); want_x = ','.join(str(t) for t in sorted(x % 480 for x in xs))
    def hit(out): return any(sorted(int(v) for v in l.split()[1][2:].split(',')) == want_e and l.split()[3][2:] == want_x for l in out.splitlines() if l.startswith('STATE'))
    out = run(nf, mask, E, b); h = hit(out); good += h
    h2 = hit(run(nf, mask, E + 2 ** 300, b)); nud += (not h2)
    o.write(f'plant 3^{b} + 3^{c} - E = ' + ' + '.join(f'2^{x}' for x in xs) + f'  ({nf} free bits, E has {abs(E).bit_length()} bits)\n')
    o.write(''.join('  ' + l + '\n' for l in out.splitlines() if l.startswith('PLANT')))
    o.write(f'  planted state present after 241: {h}; with E + 2^300 gone: {not h2}\n')
o.write(f'A0 PLANTS SURVIVING EVERY STAGE (INCL. 241): {good}/{len(PL)}; LETHAL NUDGES KILLING THEM: {nud}/{len(PL)}\n'); o.close()
print(open(sys.argv[1]).read())
