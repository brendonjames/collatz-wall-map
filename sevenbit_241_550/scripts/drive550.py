"""Build 550: copy of drive528.py for sieve550 (241 welded in as stage 6, STEP:OFFSET stripes).
Build 528 original: big-int front end for sieve528 (NF = 6), after 486's drive486.py.  Plants are exact identities
3^a + 3^b + 3^c - E = (six powers of 2, all exponents >= 18), trits all odd (the stage-A cell parity), free odd count 2 or 5.
usage: drive528.py plants OUT       |   drive528.py run W NF T MASK CP E STEP"""
import sys, subprocess
sys.dont_write_bytecode = True
BIN = '/tmp/sieve550'; MM = 5 * 17 * 257 * 65537
def args(W, NF, T, MASK, CP, E, STEP):
    return [BIN, str(W), str(NF), str(T), str(MASK), str(CP), str(E % (1 << T)), str(E % MM),
            str(E % 41), str(E % 193), str(E % 97), str(E % 414721), str(E % 23041), str(E % 241), str(STEP)]
def run(W, NF, T, MASK, CP, E, STEP, plant=None):
    a = args(W, NF, T, MASK, CP, E, STEP)
    if plant is not None: a += ['plant'] + [str(x) for x in plant]
    return subprocess.run(a, capture_output=True, text=True, check=True, env={'OMP_NUM_THREADS': '2'}).stdout
PLANTS = [((5, 41, 97), (18, 19, 25, 70, 72, 100)),            # odd count 2
          ((131075, 7, 9), (41, 1001, 3003, 5000, 77777, 80000)),   # odd count 5? 41, 1001, 3003, 77777 -> 4: fixed below
          ((3, 2187, 65539), (20, 21, 24, 26, 28, 33)),           # odd count 2
          ((1, 9, 11), (19, 33, 64, 90, 111, 201))]               # odd count 4 -> fixed below
def fix(xs):
    """flip the parity of free exponents (from the top, by +1) until the odd count is 2 or 5, keeping them >= 18 and distinct"""
    xs = list(xs); i = len(xs) - 1
    while sum(x & 1 for x in xs) not in (2, 5):
        xs[i] += 1
        if len(set(xs)) < len(xs): xs[i] += 1
        i = (i - 1) % len(xs)
    return tuple(xs)
if __name__ == '__main__':
    if sys.argv[1] == 'plants':
        o = open(sys.argv[2], 'w'); good = 0; nudged = 0
        for (abc, xs) in PLANTS:
            xs = fix(xs); nodd = sum(x & 1 for x in xs); assert nodd in (2, 5) and min(xs) >= 18 and all(t & 1 for t in abc)
            E = sum(3 ** t for t in abc) - sum(2 ** x for x in xs)
            a, b = sorted([abc[0] % 65536, abc[1] % 65536])
            out = run(3, 6, 18, 36, 1, E, 1, (a, b))
            st = [l for l in out.splitlines() if l.startswith('STATE')]
            want_e = sorted(t % (135 * 65536) for t in abc); want_x = ','.join(str(t) for t in sorted(x % 480 for x in xs))
            hit = any(sorted(int(v) for v in l.split()[1][2:].split(',')) == want_e and l.split()[3][2:] == want_x for l in st)
            good += hit
            # lethal nudge: move E by 2^200, the plant must die
            out2 = run(3, 6, 18, 36, 1, E + 2 ** 200, 1, (a, b)); st2 = [l for l in out2.splitlines() if l.startswith('STATE')]
            hit2 = any(sorted(int(v) for v in l.split()[1][2:].split(',')) == want_e and l.split()[3][2:] == want_x for l in st2)
            nudged += (not hit2)
            o.write(f'plant 3^{abc[0]} + 3^{abc[1]} + 3^{abc[2]} - E = ' + ' + '.join(f'2^{x}' for x in xs) + f'  (odd count {nodd}, E has {E.bit_length()} bits)\n')
            o.write(''.join('  ' + l + '\n' for l in out.splitlines() if l.startswith('PLANT')))
            o.write(f'  final states {len(st)}; planted state present: {hit}; with E + 2^200 the planted state is gone: {not hit2}\n')
        o.write(f'PLANTS SURVIVING EVERY STAGE WITH THEIR OWN STATE: {good}/{len(PLANTS)}; LETHAL NUDGES KILLING THEM: {nudged}/{len(PLANTS)}\n'); o.close()
        print(open(sys.argv[2]).read())
    else:
        W, NF, T, MASK, CP, E = map(int, sys.argv[2:8]); STEP = sys.argv[8]; print(run(W, NF, T, MASK, CP, E, STEP), end='')
