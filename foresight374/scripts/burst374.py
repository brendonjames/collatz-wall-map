"""burst374.py: narrow three-bit bursts. From a start x (weight K, life L) try every b1 in [L - w, L], then for x' = x + 2^b1 every
b2 in [L1 - w, L1] and b3 in [L2 - w, L2] (the scan() of foresight374 does the last two levels in C).  Reports the best life at
weight K+3 and the bits it used, and the best K+1 and K+2 lives seen on the way."""
import sys, importlib.util
sys.argv = [sys.argv[0], '1', '0', '-1', '-1', 'burst_dummy', '27'] + sys.argv[1:]
spec = importlib.util.spec_from_file_location('f', '/mnt/project-files/foresight374/scripts/foresight374.py'); f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
starts = {8: [0, 1, 2, 6, 39, 47, 98, 339], 9: [0, 1, 2, 6, 39, 47, 98, 339, 440], 10: [0, 1, 2, 6, 39, 47, 98, 339, 530, 592],
          11: [0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518], 12: [0, 1, 2, 6, 39, 47, 98, 339, 501, 509, 518, 950]}
out = open('/mnt/project-files/foresight374/raw/E1_burst3.txt', 'w')
for w in (60, 120):
    for K, bs in starts.items():
        x = sum(1 << b for b in bs); L = f.life(x)
        best3 = (-1, None); best1 = (-1, None); best2 = (-1, None)
        for b1 in range(max(x.bit_length(), L - w), L + 1):
            xp = x + (1 << b1); L1 = f.life(xp)
            if L1 > best1[0]: best1 = (L1, [b1])
            Lr, res = f.scan(xp, b1 + 1, w, w)
            for b2, L2, L3, b3 in res:
                if L2 > best2[0]: best2 = (L2, [b1, b2])
                if L3 > best3[0]: best3 = (L3, [b1, b2, b3])
        s = (f'w {w} start K={K} L={L}: best +1 bit {best1[0]} {best1[1]} | best +2 bits {best2[0]} {best2[1]} | '
             f'best +3 bits (weight {K + 3}) {best3[0]} {best3[1]}')
        print(s, flush=True); out.write(s + '\n')
