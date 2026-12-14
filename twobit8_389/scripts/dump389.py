#!/usr/bin/env python3
"""Build 389 P0.2: rerun Build 357's engine (unchanged, imported) on weight 8 main to level LEV and dump every state.
usage: python3 -I dump389.py LEV OUT.json"""
import sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/twobit69_357/scripts')
import tb357 as E
lev_to, out = int(sys.argv[1]), sys.argv[2]
P = E.Problem(8, smax=8)
st = E.stage1(P, E.main_classes(P, 0))
for lev in range(1, lev_to + 1):
    st = E.lift(P, st, lev)
json.dump({'levels': P.levels[:lev_to + 1], 'states': [[list(s[0]), list(s[1]), s[2], list(s[3])] for s in st]}, open(out, 'w'))
print('states', len(st))
