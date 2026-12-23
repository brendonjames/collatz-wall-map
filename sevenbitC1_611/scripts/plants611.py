"""Build 611 copy of sevenbitw3_581/scripts/plants581.py for the stage-C path: NF = 4 free bits (one dropped from each plant), and 7 more
plants with exactly two odd trits.  Original docstring:
Build 581 lethal control for the stage-B sieve path (NF = 5 free bits >= 18, W = 3 trits, T = 18).
Each plant is an exact identity  3^a + 3^b + 3^c - E = 2^x1 + ... + 2^x5  (x_i >= 18, distinct) with E computed from it, run through
sieve581 in plant mode on its own cell; it must come out of 241 with its own state (trits mod 135 * 2^16, bits mod 480).
The same plant with E moved by 2^200 must die.  Plants cover both cell parities (CP = 1: all trits odd; CP = 0: two trits even)
and free odd counts 1, 2, 4, 5.
usage: plants581.py BIN OUT"""
import sys, subprocess
sys.dont_write_bytecode = True
BIN = sys.argv[1]; MM = 5 * 17 * 257 * 65537; T = 18; M = 135 * 2 ** 16
PL = [((5, 41, 97), (18, 25, 70, 100), 1), ((3, 2187, 65539), (20, 21, 24, 28), 1), ((7, 9, 11), (19, 33, 64, 200), 1),
      ((4, 10, 77), (18, 19, 22, 101), 0), ((2, 6, 13), (19, 21, 30, 77), 0), ((1, 8, 20), (23, 24, 61, 1000), 0),
      ((3, 5, 12), (18, 29, 31, 44), 1)]
def args(E, mask, cp):
    return [BIN, '3', '4', str(T), str(mask), str(cp), str(E % (1 << T)), str(E % MM), str(E % 41), str(E % 193), str(E % 97), str(E % 414721), str(E % 23041), str(E % 241), '1']
def hit(out, abc, xs):
    we = sorted(t % M for t in abc); wx = ','.join(str(x) for x in sorted(x % 480 for x in xs))
    return any(sorted(int(v) for v in l.split()[1][2:].split(',')) == we and l.split()[3][2:] == wx for l in out.splitlines() if l.startswith('STATE'))
o = open(sys.argv[2], 'w'); good = ded = 0
for abc, xs, cp in PL:
    n = sum(x & 1 for x in xs); E = sum(3 ** t for t in abc) - sum(2 ** x for x in xs); mask = 1 << n
    cell = sorted(t % 65536 for t in abc if (t & 1) == cp)[:2] if cp == 1 else sorted(t % 65536 for t in abc if t % 2 == 0)[:2]
    r1 = subprocess.run(args(E, mask, cp) + ['plant'] + [str(c) for c in cell], capture_output=True, text=True).stdout
    r2 = subprocess.run(args(E + 2 ** 200, mask, cp) + ['plant'] + [str(c) for c in cell], capture_output=True, text=True).stdout
    a, b = hit(r1, abc, xs), hit(r2, abc, xs); good += a; ded += (not b)
    o.write(f'plant 3^{abc[0]} + 3^{abc[1]} + 3^{abc[2]} - E = ' + ' + '.join(f'2^{x}' for x in xs) + f'  (cells CP {cp}, cell {cell}, free odd count {n}): own state after 241: {a}; with E + 2^200 gone: {not b}\n')
o.write(f'PLANTS ALIVE WITH THEIR OWN STATE: {good}/{len(PL)}; NUDGED PLANTS DEAD: {ded}/{len(PL)}\n'); o.close(); print(open(sys.argv[2]).read())
