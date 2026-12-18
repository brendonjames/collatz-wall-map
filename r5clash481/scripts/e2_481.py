# Build 481 E2: why the lens sieve at clock 18432 struggles on a = 0, 1152 (mod 2304), and what the structured cancellation families do.
#  (a) for each of the 16 sub-classes a mod 18432 (a = 0 or 1152 mod 2304, 1458 | a), which lenses see a nonzero left side
#  (b) counting: tuple space E^6 vs product of the moduli that see a nonzero target (a residue sieve can only empty a class if the
#      non-blind moduli outweigh the tuples, AND the blind lenses' cancellation families die somewhere)
#  (c) PROVED families: telescoping cycles (RHS = 0 identically), cancelling pairs, and "invisible" pairs with c = 0 mod 2304 all leave
#      RHS = 0 mod 1024 (v2(3^c - 1) = 2 + v2(c) >= 10), while the left side has v2 exactly 9; checked on random members
#  (d) the 4608 witnesses of the old clock (x, c) are re-evaluated: which lenses at 18432 they fail
import os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
L = []; out = {}
def p(s): L.append(s); print(s)
E = 18432
lens = [5, 7, 13, 17, 19, 37, 73, 97, 193, 257, 577, 769, 1153, 18433, 12289, 147457]
def ordm(b, p):
    k, x = 1, b % p
    while x != 1: x = x * b % p; k += 1
    return k
o3 = {q: ordm(3, q) for q in lens}; o2 = {q: ordm(2, q) for q in lens}
assert all(E % o3[q] == 0 and E % o2[q] == 0 for q in lens)
p(f'clock E = {E}: 16 odd lenses (3-order | E and 2-order | E) + mod 8192 (3-order 2048)')
subs = sorted({a % E for a in range(0, 1458 * E, 1458) if a % 2304 in (0, 1152)})
p(f'(a) sub-classes a mod {E} with 1458 | a and a = 0 or 1152 mod 2304: {len(subs)}')
rows = []
for a in subs:
    see = [q for q in lens if (512 * (pow(2, a, q) - 1)) % q]
    rows.append((a, see))
    p(f'    a = {a:5d} (mod 2304: {a % 2304:4d}):  lenses that see a nonzero left side: {see}  + mod 8192 (always: target -512)')
out['subs'] = [[a, s] for a, s in rows]
blind = [a for a, s in rows if not s]
p(f'    fully blind at every odd lens: {blind}  (a = 0 mod E itself, as proved in 451)')
p('(b) counting: log10 of the tuple space (x_r, c_r mod E)^3 vs log10 of the moduli that see a nonzero target')
sp = 6 * math.log10(E)
for a, s in rows:
    nb = sum(math.log10(q) for q in s) + math.log10(8192)
    p(f'    a = {a:5d}: tuples 10^{sp:.1f}; non-blind moduli 10^{nb:.1f}; a random-model sieve leaves ~10^{sp - nb:.1f} tuples BEFORE the blind lenses act')
allmod = sum(math.log10(q) for q in lens) + math.log10(8192)
p(f'    all 16 lenses + 8192: 10^{allmod:.1f} > 10^{sp:.1f}: in the random model every class empties, so survival is entirely due to structure')
# (c) structured families
random.seed(481)
def rhs(t, m):  # t = [(x, c)], value mod m with exponents mod E (valid for every lens since 3-orders divide E)
    return sum(pow(3, x, m) * (pow(3, c, m) - 1) for x, c in t) % m
mods = lens + [8192]
ok = {'cycle': True, 'pair': True, 'invisible': True}
for _ in range(3000):
    x1, y1, y2 = (random.randrange(E) for _ in range(3))
    cyc = [(x1, (y1 - x1) % E), (y1, (y2 - y1) % E), (y2, (x1 - y2) % E)]
    ok['cycle'] &= all(rhs(cyc, m) == 0 for m in mods)
    x3 = random.randrange(E); c3 = 2304 * random.randrange(8)
    pr = [(x1, (y1 - x1) % E), (y1, (x1 - y1) % E), (x3, c3)]
    ok['pair'] &= rhs(pr, 1024) == 0
    inv = [(random.randrange(E), 2304 * random.randrange(8)) for _ in range(3)]
    ok['invisible'] &= rhs(inv, 1024) == 0 and all(rhs(inv, q) == 0 for q in lens if 2304 % o3[q] == 0)
p(f'(c) telescoping cycles give RHS = 0 at every modulus: {ok["cycle"]};  cancelling pair + invisible pair (c = 0 mod 2304) give RHS = 0 mod 1024: {ok["pair"]};'
  f'  three invisible pairs vanish at every lens with 3-order | 2304 and RHS = 0 mod 1024: {ok["invisible"]}')
p('    an invisible pair has 3^c - 1 with c = 0 mod 256, so v2 >= 10; a cancelling pair is 0: none of these families can reach -512 (v2 exactly 9): every survivor of the full sieve must be "sporadic"')
out['families'] = ok
# (d) the old-clock witnesses
W = {'a=0': (0, [0, 3464, 2040], [1464, 3456, 3144]), 'a=1152': (1152, [4176, 3744, 869], [1152, 4032, 4032])}
for nm, (a0, xs, cs) in W.items():
    lifts_ok = 0; tot = 0; fail = {}
    for j in range(8):
        a = a0 + 2304 * j
        for dx in range(0, E, 4608):
            pass
        t = list(zip(xs, cs)); tgt = lambda m: (512 * (pow(2, a, m) - 1)) % m
        bad = [m for m in mods if rhs(t, m) != tgt(m) % m] if True else []
        bad = [m for m in lens if rhs(t, m) != tgt(m)] + ([8192] if rhs(t, 8192) != (-512) % 8192 else [])
        tot += 1; lifts_ok += not bad
        for m in bad: fail[m] = fail.get(m, 0) + 1
    p(f'(d) 4608 witness {nm} x = {xs}, c = {cs}, read with the same exponents at the 8 sub-classes mod 18432: alive {lifts_ok}/{tot}; failing lenses {fail}')
    out['wit_' + nm] = [lifts_ok, tot, fail]
json.dump(out, open(os.path.join(RAW, 'E2.json'), 'w'), indent=1)
open(os.path.join(RAW, 'E2.txt'), 'w').write('\n'.join(L) + '\n')
