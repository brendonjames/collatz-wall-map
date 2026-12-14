#!/usr/bin/env python3
"""Weight 6, fixed i, every j: 2^j = -2^i + (six powers of 3), with 318's lens engine (relaxed, all j >= max(6, i+1));
j < 6 is covered by the direct census.  usage: w6sweep331.py ILO IHI STRIDE OFFSET OUT"""
import sys, time, json; sys.path.insert(0, '/tmp/b318')
import lens318 as L
lo, hi, st, off, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
res = {}
for i in range(lo + off, hi + 1, st):
    Lz = L.Lens(-2 ** i, 6, max(6, i + 1), log=lambda s: None); r = Lz.run(2, 18, 1200)
    res[i] = dict(cert=r['cert'], open=r['open'], sols=r['sols'], secs=r['secs'])
    print(i, r['cert'], len(r['open']), r['sols'], r['secs'], flush=True)
json.dump(res, open(out, 'w'))
