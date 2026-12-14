"""tail375.py: x * P(T > x) from agemc375 TAIL runs (model) next to the real sweeps."""
import sys, bisect, glob, math
xs = (10, 30, 100, 300, 1000, 3000, 10000, 20000, 29999)
def table(vals, cap_alive, label):
    vals = sorted(vals); n = len(vals)
    row = []
    for x in xs:
        k = n - bisect.bisect_right(vals, x); pT = k / n
        se = x * math.sqrt(pT * (1 - pT) / n)
        row.append('%6.2f±%4.2f' % (x * pT, se))
    med = vals[n // 2]
    print('%-34s n=%6d median %3d  ' % (label, n, med) + ' '.join(row))
print('x:' + ' ' * 52 + ' '.join('%11d' % x for x in xs))
for fn in sorted(glob.glob(sys.argv[1] + '/TAIL_*.txt')):
    vals = []
    for ln in open(fn):
        f = ln.split()
        vals.append(int(f[1]) if f[0] == 'T' else 10**9)
    print_label = fn.split('/')[-1].replace('.txt', '').replace('TAIL_9', 'model B32').replace('TAIL_5', 'model B5').replace('_A99', ' A=inf').replace('_A0', ' A=0')
    table(vals, None, print_label)
