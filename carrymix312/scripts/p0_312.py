"""Build 312 P0: regenerate and decode Build 298's K1 (wire) and K1L (3x+1) Farkas certificates, W = 1..12.
Uses Build 298's own engine (fullcollatz298.run_family) unchanged; prints every certificate seed in base 6 before/after W steps,
its 1-cell count change vector (digits 1..5) and cell-count change, and its multiplicity."""
import sys, random, collections, io
sys.path.insert(0, '/mnt/project-files/fullcollatz298/scripts')
import fullcollatz298 as F
F._out = io.StringIO()
out = []
def say(s=''): print(s, flush=True); out.append(s)
def b6(x):
    d = []
    while x: d.append('012345'[x % 6]); x //= 6
    return ''.join(reversed(d)) or '0'
def cnt(x):
    c = collections.Counter(F.b6d(x)); return [c[d] for d in range(1, 6)]
rng = random.Random(298)
for mach, lam in (('wire', False), ('3x+1', True)):
    for W in range(1, 13):
        res = F.run_family(mach, W, 1, lam, rng)
        say(f'== {mach} W={W} K1{"L" if lam else ""}: {res["status"]}, verified {res.get("verified")}')
        if res['status'] != 'DEAD': continue
        tot = [0] * 5; tc = 0
        for y, m in sorted(res['cert'].items()):
            z = F.MACHINES[mach](y, W)
            dv = [a - b for a, b in zip(cnt(z), cnt(y))]; dc = len(F.b6d(z)) - len(F.b6d(y))
            tot = [t + m * v for t, v in zip(tot, dv)]; tc += m * dc
            say(f'   y = {y}  [{b6(y)}_6]  ->  {z}  [{b6(z)}_6]   d(counts 1..5) = {dv}  d(cells) = {dc}   x {m}')
        say(f'   total: {tot}  cells {tc}')
open('/mnt/project-files/carrymix312/raw/P0_decode298.txt', 'w').write('\n'.join(out) + '\n')
