#!/usr/bin/env python3
"""drive486.py -- big-int front end for sieve486: computes E residues and runs plants.
usage: drive486.py plants OUT          (4 planted five-free-exponent stage A solutions, W = 3)
       drive486.py run W NF T MASK CP E STEP [plant e...]   (prints sieve output)"""
import sys, subprocess
sys.dont_write_bytecode = True
BIN = '/tmp/sieve486'; MM = 5 * 17 * 257 * 65537
def args(W, NF, T, MASK, CP, E, STEP):
    return [BIN, str(W), str(NF), str(T), str(MASK), str(CP), str(E % (1 << T)), str(E % MM),
            str(E % 41), str(E % 193), str(E % 97), str(E % 414721), str(E % 23041), str(STEP)]
def run(W, NF, T, MASK, CP, E, STEP, plant=None):
    a = args(W, NF, T, MASK, CP, E, STEP)
    if plant is not None: a += ['plant'] + [str(x) for x in plant]
    return subprocess.run(a, capture_output=True, text=True, check=True).stdout
PLANTS = [((5, 41, 97), (18, 25, 70, 73, 101)),         # odd count 3
          ((131075, 7, 9), (41, 1001, 3003, 5000, 77776)),
          ((3, 2187, 65539), (20, 22, 24, 26, 28)),       # odd count 0
          ((1, 9, 11), (19, 33, 64, 90, 111))]
if __name__ == '__main__':
    if sys.argv[1] == 'plants':
        o = open(sys.argv[2], 'w'); good = 0
        for (abc, xs) in PLANTS:
            nodd = sum(x & 1 for x in xs); assert nodd in (0, 3) and min(xs) >= 18 and all(t & 1 for t in abc)
            E = sum(3 ** t for t in abc) - sum(2 ** x for x in xs)
            a, b = sorted([abc[0] % 65536, abc[1] % 65536])
            out = run(3, 5, 18, 9, 1, E, 1, (a, b))
            st = [l for l in out.splitlines() if l.startswith('STATE')]
            want_e = sorted(t % (135 * 65536) for t in abc); want_x = ','.join(str(t) for t in sorted(x % 480 for x in xs))
            # cell (a, b) mod 2^16 fixes the order of the first two lifts; c is the forced one
            hit = any(sorted(int(v) for v in l.split()[1][2:].split(',')) == want_e and l.split()[3][2:] == want_x for l in st)
            good += hit
            o.write(f'plant 3^{abc[0]} + 3^{abc[1]} + 3^{abc[2]} - E = ' + ' + '.join(f'2^{x}' for x in xs) + f'  (odd count {nodd}, E has {E.bit_length()} bits)\n')
            o.write(''.join('  ' + l + '\n' for l in out.splitlines() if l.startswith('PLANT')))
            o.write(f'  final states {len(st)}; planted state (exponents mod {135 * 65536}, tuple mod 480 = {want_x}) present: {hit}\n')
        o.write(f'PLANTS SURVIVING EVERY STAGE WITH THEIR OWN STATE: {good}/{len(PLANTS)}\n'); o.close()
        print(open(sys.argv[2]).read())
    else:
        W, NF, T, MASK, CP, E, STEP = map(int, sys.argv[2:9]); pl = [int(x) for x in sys.argv[10:]] if len(sys.argv) > 9 else None
        print(run(W, NF, T, MASK, CP, E, STEP, pl), end='')
