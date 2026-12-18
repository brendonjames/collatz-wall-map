# Build 479 verifier. Writes raw/verify.txt.  python3 -I -B scripts/verify479.py
import os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
L = []; npass = nfail = 0
def chk(name, c):
    global npass, nfail
    L.append(f"[{'PASS' if c else 'FAIL'}] {name}"); npass += bool(c); nfail += (not c)
A = json.load(open(os.path.join(RAW, 'ana.json'))); C = json.load(open(os.path.join(RAW, 'cube.json')))
for name, v in C.items():
    chk(f'{name}: F_K equals the projected cube r_0 + sum eps_j D_j mod 2^(3K-1), K = 2..12; generators sum to -(e7-e3) mod 8^(K-1)', v['cube'][0] == v['cube'][1] and v['dsum'])
    chk(f'{name}: ghost identity 9^K u + C_w = 8^K u_K with u = y*_w mod 8^K on all {v["ghost_identity"][1]} words, K <= 11; y*_w in the hull', v['ghost_identity'][0] == v['ghost_identity'][1] and v['hull'])
# independent Python enumeration of F_K vs the C tail
def step(y, e3, e7): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def fl(y, e3, e7, cap):
    k = 0
    while k < cap and y % 4 == 3: y = step(y, e3, e7); k += 1
    return k
for name, (e3, e7) in {'B32': (5, 9), 'gap12': (5, 17), 'B32P': (5, -7)}.items():
    ok = True
    for K in range(2, 13):
        lev = [3]
        for k in range(1, K): mod = 1 << (3*k - 1); lev = [r + a*mod for r in lev for a in range(8) if fl(r + a*mod, e3, e7, k + 1) == k + 1]
        s = sorted(lev); ok &= s[:16] == A[name][str(K)]['tail'][:16] and min(b - a for a, b in zip(s, s[1:])) == A[name][str(K)]['mingap']
    chk(f'{name}: independent Python F_K (K <= 12) matches the C lower tail and min gap', ok)
for name, d in (('B32', 4), ('p5p1', 4), ('gap12', 12)):
    chk(f'{name}: overall min gap = |e7 - e3| = {d} at every K = 2..23 (classes of -e3, -e7, mod 2^(3K-1))', all(A[name][str(K)]['mingap'] == d for K in range(2, 24)))
    chk(f'{name}: initial-run law r + e_first = 0 mod 8^a and >= 4*8^a on every class, K <= 23', all(A[name][str(K)]['initok'] == 1 for K in range(2, 24)))
chk('letter-swap conjugacy y -> y + 4 maps (e3, e7) to (e7 - 4, e3 - 4): (+5,+1) tails = B32 tails + 4 for every K', all(all(b - a == 4 for a, b in zip(A['B32'][str(K)]['tail'], A['p5p1'][str(K)]['tail'])) for K in range(2, 24)))
for name in ('B32', 'gap12'):
    f = A[name + '_fit']
    chk(f'{name}: bulk min-gap slope {f["gapslope"]:.3f} within 0.06 of the cube count log2(8/3) = 1.415 (not 2.0, not 1.0)', abs(f['gapslope'] - math.log2(8/3)) < 0.06)
    chk(f'{name}: smallest bulk gap at K = 23 occurs >= 7 times (one difference vector, many pairs)', sum(1 for g, b in A[name]['23']['gaps8'] if g == A[name]['23']['bulkgap']) >= 7)
chk('lethal control B32P: r_(1) = 7 for every K >= 3 and the initial-run law fails', all(A['B32P'][str(K)]['tail'][0] == 7 for K in range(3, 24)) and all(A['B32P'][str(K)]['initok'] == 0 for K in range(3, 24)))
chk('lethal control: B32P bulk gaps equal the gap-12 relay\'s (gaps depend on |e7 - e3| only; the ghost lives in r_0)', all(A['B32P'][str(K)]['bulkgap'] == A['gap12'][str(K)]['bulkgap'] for K in range(8, 24)))
L.append(f'\nverify479: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
