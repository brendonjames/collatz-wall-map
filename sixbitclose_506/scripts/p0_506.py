"""Build 506 P0: the mod 8 / mod 3 pin table for every a >= 1 slice, the census check, and planted controls for r = 3 and
r = 2 free powers under every (o3, mask) branch, run through 486's sieve486.c (compiled unchanged).
usage: python3 -I -B p0_506.py SIEVE_BIN OUT"""
import sys, os, subprocess, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pins506 import o3_of, cp_of, mask_of, args, census, T
BIN, OUT = sys.argv[1], sys.argv[2]
L = []
def say(x=''): L.append(x); print(x, flush=True)
say('== mod 8 table: RHS = 3 + 2*o3 (mod 8) ==')
for o in range(4): say(f'  o3 = {o}: RHS == {(3 + 2 * o) % 8} (mod 8)')
for L8 in (1, 3, 5, 7): say(f'  LHS == {L8}: o3 = {[o for o in range(4) if (3 + 2 * o) % 8 == L8]}')
say('== pin table for the 136 (g, h) pairs, 1 <= g < h <= 17 (fixed bits >= 3 do not change LHS mod 8) ==')
rows = {}
for g, h in itertools.combinations(range(1, 18), 2):
    L8, o = o3_of((g, h)); rows[(g, h)] = (L8, o, cp_of(o))
from collections import Counter
cnt = Counter((('g>=3' if g >= 3 else ('(1,2)' if (g, h) == (1, 2) else f'g={g},h>=3')), L8, o, cp) for (g, h), (L8, o, cp) in rows.items())
for k, v in sorted(cnt.items()): say(f'  {k[0]:>9}: LHS == {k[1]} (mod 8) -> o3 = {k[2]} -> cell parity {"odd" if k[3] else "even"} pairs; {v} pairs (g, h)')
ok_table = all((L8, o) == ((1, 3) if g >= 3 else (7, 2) if (g, h) == (1, 2) else (3, 0) if g == 1 else (5, 1)) for (g, h), (L8, o, cp) in rows.items())
say(f'pin table equals the brief (g>=3 -> 3 odd; g=1,h>=3 -> 0 odd; g=2,h>=3 -> 1 odd; (1,2) -> 2 odd): {ok_table}')
nC = sum(1 for _ in itertools.combinations(range(1, 18), 2)); nD = sum(1 for _ in itertools.combinations(range(1, 18), 3)); nE = sum(1 for _ in itertools.combinations(range(1, 18), 4))
say(f'slice counts: stage C {nC}, stage D {nD}, stage E {nE}')
TC = 1 << (T - 2); half = TC // 2
say(f'cells per slice (either parity class): {half * (half + 1) // 2:,}')
say('== census check: every a >= 1 census solution obeys the pin table, the mod 3 mask, and has a cell of the chosen parity ==')
C = census(); say(f'census values read from 457: {len(C)}; a = 0: {sum(1 for c in C if c[2][0] == 0)}; a >= 1: {sum(1 for c in C if c[2][0] >= 1)}')
om = 0
for N, bits, trits in C:
    if trits[0] == 0: continue
    assert bits[0] == 0; fixed = bits[1:]
    L8, o = o3_of(fixed[:2]); real_o = sum(t & 1 for t in trits); cp = cp_of(o)
    nodd = sum(x & 1 for x in fixed)
    cell_ok = sum(1 for t in trits if (t & 1) == cp) >= 2
    good = (o == real_o) and nodd in (0, 3) and cell_ok
    om += not good
    say(f'  {N:>8}: (g,h) = {fixed[:2]}, LHS == {L8} (mod 8), table o3 = {o}, actual o3 = {real_o}, odd count of 5 bits = {nodd}, cell of parity {cp} exists: {cell_ok} -> {"OK" if good else "OMISSION"}')
say(f'census omissions: {om}')
say('== planted controls through sieve486 (plant mode), r = 3 and r = 2 free powers, every (o3, mask) branch ==')
# trit triples by o3 (pattern of parities), mixing small and large exponents
TRITS = {3: [(5, 41, 97), (1, 9, 70001)], 0: [(2, 40, 96), (6, 2188, 65540)], 1: [(4, 43, 98), (3, 20, 131074)], 2: [(7, 44, 99), (11, 64, 65551)]}
FREE = {3: {0: (20, 22, 26), 3: (19, 25, 33), 2: (19, 21, 30), 1: (23, 28, 40)},
        2: {0: (18, 26), 1: (21, 30), 2: (19, 45)}}
MASKS = {3: {9: (0, 3), 4: (2,), 2: (1,)}, 2: {1: (0,), 4: (2,), 2: (1,)}}
good = tot = lethal_dead = 0
for NF in (3, 2):
    for o3 in (3, 0, 1, 2):
        cp = cp_of(o3)
        for MASK, ns in MASKS[NF].items():
            for n in ns:
                for v, abc in enumerate(TRITS[o3]):
                    xs = list(FREE[NF][n])
                    if v: xs = [x + 480 * 7 + 1000 * t for t, x in enumerate(xs)]   # second variant: far-out free exponents
                    xs = [x + (1 if (x & 1) != (y & 1) else 0) for x, y in zip(xs, FREE[NF][n])]  # keep the parity pattern
                    assert sum(x & 1 for x in xs) == n and min(xs) >= T and len(set(xs)) == NF and (MASK >> n) & 1
                    assert sum(t & 1 for t in abc) == o3
                    E = sum(3 ** t for t in abc) - sum(2 ** x for x in xs)
                    pair = sorted([t % TC for t in abc if (t & 1) == cp])[:2]
                    out = subprocess.run(args(BIN, 3, NF, MASK, cp, E) + ['plant'] + [str(x) for x in pair], capture_output=True, text=True, check=True).stdout
                    st = [l for l in out.splitlines() if l.startswith('STATE')]
                    want_e = sorted(t % (135 * TC) for t in abc); want_x = ','.join(str(t) for t in sorted(x % 480 for x in xs))
                    hit = any(sorted(int(z) for z in l.split()[1][2:].split(',')) == want_e and l.split()[3][2:] == want_x for l in st)
                    out2 = subprocess.run(args(BIN, 3, NF, MASK, cp, E + (1 << 200)) + ['plant'] + [str(x) for x in pair], capture_output=True, text=True, check=True).stdout
                    st2 = [l for l in out2.splitlines() if l.startswith('STATE')]
                    hit2 = any(sorted(int(z) for z in l.split()[1][2:].split(',')) == want_e and l.split()[3][2:] == want_x for l in st2)
                    tot += 1; good += hit; lethal_dead += not hit2
                    say(f'  r={NF} o3={o3} (cells {"odd" if cp else "even"}) mask={MASK} n_odd_free={n}: 3^{abc[0]} + 3^{abc[1]} + 3^{abc[2]} - E = ' + ' + '.join(f'2^{x}' for x in xs) +
                        f' | final states {len(st)}, own state present {hit} | lethal (E + 2^200): own state present {hit2}, states {len(st2)}')
say(f'PLANTS SURVIVING EVERY STAGE WITH THEIR OWN STATE: {good}/{tot}')
say(f'LETHAL NUDGES KILLED: {lethal_dead}/{tot}')
say(f'P0 VERDICT: {ok_table and om == 0 and good == tot and lethal_dead == tot}')
open(OUT, 'w').write('\n'.join(L) + '\n')
