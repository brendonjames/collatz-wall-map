#!/usr/bin/env python3
"""run357.py W PART LEVELS [SMAX]  -- PART in {main, tail, both}; prints per-level survivor counts and the last survivors."""
import sys, time, json
sys.path.insert(0, '/mnt/project-files/twobit69_357/scripts')
import tb357 as E
w, part, levels = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]); smax = int(sys.argv[4]) if len(sys.argv) > 4 else 8
cold = len(sys.argv) > 5 and sys.argv[5] in ('cold', 'cold9')
P = E.Problem(w, smax=smax, base=(E.COLD9_LEVELS if sys.argv[5] == 'cold9' else E.COLD_LEVELS) if cold else None)
print('level chain:', 'COLD ' if cold else 'HOT ', P.levels[:8])
cls = (E.main_classes(P, 0) if part in ('main', 'both') else []) + (E.tail_classes(P, 0) if part in ('tail', 'both') else [])
t0 = time.time()
st = E.stage1(P, cls)
def show(st, k=12):
    for s in st[:k]: print('   ', s)
show(st)
last = 0
for lev in range(1, levels + 1):
    if not st: break
    st = E.lift(P, st, lev); show(st); last = lev
    sys.stdout.flush()
print(f'END w={w} part={part}: {len(st)} survivors after level {last} (L={P.levels[last][0]}, N={E.N_at(P.levels[last][0])}), {time.time() - t0:.1f} s')
