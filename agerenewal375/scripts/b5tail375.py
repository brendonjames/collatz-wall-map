"""b5tail375.py: x * P(T > x) for the B5 fresh-birth sweep (4096, 108253] of Builds 317/330 (holdouts from 330's E2b)."""
import re, sys
T = {}
for ln in open('/mnt/project-files/holdout317/raw/E2_B5_fresh_4096_108253_partial.txt'):
    f = ln.split()
    if len(f) >= 4 and f[3] == 'EXTINCT': T[int(f[1])] = int(f[4])
    elif len(f) >= 4: T[int(f[1])] = ('alive', ln.strip())
alive = {k: v for k, v in T.items() if not isinstance(v, int)}
for ln in open('/mnt/project-files/windowtube330/raw/E2_B5_holdouts.txt'):
    m = re.match(r'\[(\d+),(\d+)\] B5 \(5,2,2\): EXTINCT (\d+)', ln)
    if m: T[int(m.group(1))] = int(m.group(3))
still = [k for k, v in T.items() if not isinstance(v, int)]
fresh = {k: v for k, v in T.items() if k % 5 == 2}
print('cells on file %d, fresh-birth [5k+2,5k+3] %d, still unresolved %s' % (len(T), len(fresh), still))
vals = sorted(v for v in fresh.values() if isinstance(v, int)); n = len(vals)
import bisect
print('median %d' % vals[n // 2])
for x in (10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000):
    pT = (n - bisect.bisect_right(vals, x)) / n
    print('x %6d  P(T>x) %.5f  x*P %.2f  (count %d)' % (x, pT, x * pT, n - bisect.bisect_right(vals, x)))
