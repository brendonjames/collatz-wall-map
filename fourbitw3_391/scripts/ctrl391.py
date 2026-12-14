#!/usr/bin/env python3
"""ctrl391.py -- controls for Build 391.
 C1 planted large-i identities for stage 1 (NF = 3): E = 3^a + 3^b + 3^c - (2^i + 2^j + 2^k), i >= 18, one of i, j, k even.
 C2 planted large-j identities for stage 2 (NF = 2): E = 3^a + 3^b + 3^c - (2^j + 2^k), j >= 18.
 C3 planted lens identities: C = 2^k - (3^a + 3^b + 3^c) with k ~ 100-150.
 C4 base-4 control.
 C5 refine391 must keep a planted surviving cell alive (runs refine on the C1 plants)."""
import sys, subprocess, os
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/twobit318/scripts')
import lens318 as L
ps = [5, 17, 41, 193, 257, 59393, 65537]
def run(NF, PAT, CP, E, a, b):
    args = ['/tmp/ibound391', str(NF), str(PAT), str(CP), str(E % 2 ** 18)] + [str(E % p) for p in ps] + ['0', str(a % 65536), str(b % 65536)]
    r = subprocess.run(args, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS='4'))
    return [l for l in r.stdout.splitlines() if l.startswith('planted') or l.startswith('SURVIVOR') or 'BUG' in l]
print('== C1 planted stage-1 identities (NF = 3, all of a, b, c odd, exactly one of i, j, k even)')
P1 = [((5, 41, 97), (18, 25, 71)), ((13, 29, 100001), (21, 34, 401)), ((1, 3, 70001), (19, 20, 23)), ((131075, 7, 9), (40, 1001, 3003))]
for (a, b, c), (i, j, k) in P1:
    E = 3 ** a + 3 ** b + 3 ** c - (2 ** i + 2 ** j + 2 ** k)
    out = run(3, 1, 1, E, a, b)
    print(f'   plant (a, b, c) = {(a, b, c)}, (i, j, k) = {(i, j, k)}:'); [print('     ' + l) for l in out]
    # write the cell for C5
    with open('/tmp/plant_cells.txt', 'a') as f:
        for l in out:
            if l.startswith('SURVIVOR'): f.write(l + "\n")
print('== C2 planted stage-2 identities (NF = 2)')
P2 = [((5, 41, 97), (18, 77), 2, 1), ((13, 29, 1001), (19, 40), 2, 1), ((2, 4, 70000), (21, 23), 3, 0), ((7, 9, 65547), (31, 61), 3, 1)]
for (a, b, c), (j, k), PAT, CP in P2:
    E = 3 ** a + 3 ** b + 3 ** c - (2 ** j + 2 ** k)
    out = run(2, PAT, CP, E, a, b)
    print(f'   plant (a, b, c) = {(a, b, c)}, (j, k) = {(j, k)}, PAT {PAT}:'); [print('     ' + l) for l in out]
print('== C3 planted lens identities (w = 3)')
for k, Ex in ((103, (3, 41, 64)), (127, (1, 13, 79)), (151, (5, 77, 94))):
    C = 2 ** k - sum(3 ** e for e in Ex)
    Lz = L.Lens(C, 3, 6, log=lambda s: None); r = Lz.run(2, max(Ex) + 2, 600)
    ok = (k, list(Ex)) in [(s[0], s[1]) for s in r['sols'] if isinstance(s, tuple)]
    print(f'   2^{k} = C + 3^{Ex[0]} + 3^{Ex[1]} + 3^{Ex[2]}: lens solutions {r["sols"]}, open {len(r["open"])} -> {"FOUND" if ok else "MISSED (BUG)"}')
print('== C4 base 4')
fam = [(a, b, c, d) for a in range(0, 8) for b in range(a + 1, 9) for c in range(b + 1, 10) for d in range(c + 1, 11)]
ok = all(bin(sum(4 ** e for e in q)).count('1') == 4 for q in fam)
print(f'   four-bit numbers that are sums of FOUR distinct powers of 4: every (a<b<c<d) <= 10 works: {ok} ({len(fam)} of {len(fam)}) -> an infinite family')
print('   four-bit = sum of THREE distinct powers of 4: impossible (binary weight of 4^a + 4^b + 4^c is exactly 3) -> base 4 weight 3 is empty for a trivial reason')
try:
    pow(4, -1, 2 ** 18); print('   NOT REFUSED (BUG)')
except ValueError as e:
    print(f'   the ghost step refuses in base 4: 4 has no 2-adic log/inverse ({e}); the mod-3 pin has no analogue (4 = 1 mod 3 gives no parity split)')
