"""Build 506 E2, stage E and the small box.
Stage E: every slice 1 <= g < h < i < j <= 17 (2,380 slices), one free bit k >= 18:
    2^k = C + 3^a + 3^b + 3^c,  C = -(1 + 2^g + 2^h + 2^i + 2^j),  0 <= a < b < c,
solved by 318's weight-3 lens (twobit318/scripts/lens318.py, imported unchanged and read-only, no bytecode written),
JMIN = 18, start level 2, depth cap 40, 1500 s budget per slice -- the same call 425 used for its stage D.
The lens covers a >= 0, so it sees both the a = 0 and the a >= 1 branch.
Small box: every 1 + 2^g + 2^h + 2^i + 2^j + 2^k with k <= 17, enumerated directly in exact integers.
usage: python3 -I -B stageE506.py OUT"""
import sys, time, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/twobit318/scripts')
import lens318 as L
OUT = sys.argv[1]
o = open(OUT, 'w')
def w(x=''): o.write(x + '\n'); o.flush()
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
T0 = time.time(); nopen = 0; ns = 0; sols = []; ncert = 0; slow = []
for fixed in itertools.combinations(range(1, 18), 4):
    ns += 1; C = -(1 + sum(1 << x for x in fixed)); t = time.time()
    Lz = L.Lens(C, 3, 18, log=lambda s: None); r = Lz.run(2, 40, 1500)
    nopen += len(r['open']); ncert += r['cert']
    for k, E in r['sols']: sols.append((fixed, k, tuple(E)))
    dt = time.time() - t
    if r['sols'] or r['open'] or fixed == (2, 7, 10, 13) or dt > 2:
        w(f'(g, h, i, j) = {fixed}: certified leaves {r["cert"]}, open {len(r["open"])}, solutions {r["sols"]}, {dt:.2f} s')
w(f'STAGE E: {ns} slices, certified leaves {ncert}, open leaves {nopen}, {time.time() - T0:.1f} s')
w('STAGE E solutions (k >= 18): ' + '; '.join(f'1 + ' + ' + '.join(f'2^{x}' for x in f) + f' + 2^{k} = ' + ' + '.join(f'3^{e}' for e in E) + f' = {1 + sum(1 << x for x in f) + (1 << k)}' for f, k, E in sols))
VE = sorted(1 + sum(1 << x for x in f) + (1 << k) for f, k, E in sols)
for f, k, E in sols: assert 1 + sum(1 << x for x in f) + (1 << k) == sum(3 ** e for e in E)
# the box k <= 17
box = []; nb = 0
for bits in itertools.combinations(range(1, 18), 5):
    nb += 1; N = 1 + sum(1 << x for x in bits); d = tern(N)
    if max(d) <= 1 and sum(d) == 3: box.append((N, bits, tuple(t for t, x in enumerate(d) if x)))
w(f'BOX k <= 17: {nb} six-bit numbers (bit 0 set), weight-3 hits {len(box)}')
for N, b, e in box: w(f'  {N} = 1 + ' + ' + '.join(f'2^{x}' for x in b) + ' = ' + ' + '.join(f'3^{t}' for t in e) + ('   (a = 0)' if e[0] == 0 else '   (a >= 1)'))
w('VALUES_STAGE_E: ' + ' '.join(map(str, VE)))
w('VALUES_BOX: ' + ' '.join(str(x[0]) for x in box))
w(f'{time.time() - T0:.1f} s')
o.close(); print(open(OUT).read())
