#!/usr/bin/env python3
"""run423.py W I0 PART LEVELS CHAIN OUT -- Build 423 (copy of run389 driving tb423 = tb389 + weight 10) (I0 = 'none' for 357's i-class mode).
CHAIN: base | cold9.  Prints per-level survivor counts and the last survivors."""
import sys, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/twobit10_423/scripts')
import tb423 as E
w, I0, part, levels, chain, out = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5], sys.argv[6]
I0 = None if I0 == 'none' else int(I0)
o = open(out, 'w')
def log(s): o.write(s + '\n'); o.flush()
P = E.Problem(w, smax=8, base=(E.COLD9_LEVELS if chain == 'cold9' else None), I0=I0)
log(f'w={w} I0={I0} part={part} chain={chain} levels={P.levels[:levels + 1]}')
cls = (E.main_classes(P, 0) if part in ('main', 'both') else []) + (E.tail_classes(P, 0) if part in ('tail', 'both') else [])
t0 = time.time()
st = E.stage1(P, cls, log)
last = 0
for lev in range(1, levels + 1):
    if not st: break
    st = E.lift(P, st, lev, log); last = lev
    for s in st[:6]: log(f'    {s}')
import json
json.dump({'levels': P.levels[:last + 1], 'states': [[list(x[0]), list(x[1]), x[2], list(x[3])] for x in st]}, open(out + '.json', 'w'))
log(f'END w={w} I0={I0} part={part}: {len(st)} survivors after level {last} (L={P.levels[last][0]}, N={E.N_at(P.levels[last][0])}), {time.time() - t0:.1f} s')
