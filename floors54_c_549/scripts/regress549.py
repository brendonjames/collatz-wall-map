#!/usr/bin/env python3
"""Build 549: compare a chain549 log (early-exit engine) against 522's archived chain482 logs batch by batch.
Survivor counts must be identical at every stage; min-hist must be identical below T and, above T, equal to 522's histogram
with every value >= T collapsed onto T (the early exit only knows 'at least T').  usage: regress549.py NEWLOG T"""
import re, sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..')
def parse(fn):
    B = {}; cur = None
    for l in open(fn):
        m = re.match(r'batch (\d+)\.\.(\d+) .*: (CLEARED|SURVIVORS \d+)', l)
        if m: cur = (int(m.group(1)), int(m.group(2))); B[cur] = {'res': m.group(3)}; continue
        m = re.match(r'\s+L(\d+): surv (\d+) \| min-hist ([^|]*)', l)
        if m and cur: B[cur][int(m.group(1))] = (int(m.group(2)), {int(a): int(b) for a, b in (x.split(':') for x in m.group(3).split())})
    return B
def compare(newlog, T):
    new = parse(newlog); old = {}
    for f in ('E1_chain482_T54_from0.txt', 'E1_chain482_T54_from130.txt', 'E1_chain482_T54_from20000.txt'):
        old.update(parse(os.path.join(ROOT, 'floors54_522', 'raw', f)))
    ok = 0; bad = []; n = 0
    for k, v in new.items():
        if k not in old: continue
        n += 1; o = old[k]; good = v['res'] == o['res']
        for L in (48, 54, 78, 108):
            if (L in v) != (L in o): good = False; continue
            if L not in v: continue
            (sv, hv), (so, ho) = v[L], o[L]; cap = {}
            for a, b in ho.items(): cap[min(a, T)] = cap.get(min(a, T), 0) + b
            if sv != so or hv != cap: good = False
        ok += good
        if not good: bad.append(k)
    return n, ok, bad
if __name__ == '__main__':
    n, ok, bad = compare(sys.argv[1], int(sys.argv[2])); print(f'batches compared {n}, identical {ok}, differing {bad}')
