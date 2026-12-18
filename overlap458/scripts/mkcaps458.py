"""Build 458: merge caps into raw/E1_caps_best.txt (format of 426's file).  For each d the per-class cap is the smaller of 426's
(allones426/raw/E1_caps_best.txt) and 458's ladder caps (raw/E1_caps_d8_15.txt, E1_caps_d16_19.txt, E1_caps_d18_19.txt);
mu = 2 + u 3^d mod 3^(d+1) for u = 1, 2 (u = 2 is the mirror class of 3^d - 2).  Ridge rows are copied from 426 where present."""
import re, sys, os
sys.dont_write_bytecode = True
R = '/mnt/project-files/overlap458/raw/'; R426 = '/mnt/project-files/allones426/raw/E1_caps_best.txt'
caps = {}; ridge = {}; src = {}
cur = None
for line in open(R426):
    if line.startswith('# d'): w = line.split(); cur = int(w[2]); continue
    w = line.split()
    if len(w) >= 2 and cur is not None and not line.startswith('DONE'):
        mu, b = int(w[0]), float(w[1]); n = cur + 1
        if mu == 2: ridge[cur] = b
        else:
            u = 1 if mu % 3 ** n == (2 + 3 ** cur) % 3 ** n else 2
            caps.setdefault(cur, {})[u] = (b, '426')
for fn in ('E1_caps_d8_15.txt', 'E1_caps_d16_19.txt', 'E1_caps_d18_19.txt'):
    if not os.path.exists(R + fn): continue
    for line in open(R + fn):
        m = re.match(r'd (\d+) u (\d+) .*?cap ([0-9.]+) .*?FAIL (\d+)', line)
        if not m or int(m.group(4)) != 0: continue
        d, u, b = int(m.group(1)), int(m.group(2)), float(m.group(3))
        if d not in caps or u not in caps[d] or b < caps[d][u][0]: caps.setdefault(d, {})[u] = (b, '458')
out = open(R + 'E1_caps_best.txt', 'w')
for d in sorted(caps):
    if len(caps[d]) < 2: continue
    n = d + 1; out.write(f'# d {d} n {n} N 0 (sources: u1 {caps[d][1][1]}, u2 {caps[d][2][1]})\n')
    if d in ridge: out.write(f'2 {ridge[d]:.10f} -1 0\n')
    for u in (1, 2): out.write(f'{(2 + u * 3 ** d) % 3 ** n} {caps[d][u][0]:.10f} -1 0\n')
out.write('DONE\n'); out.close(); print(open(R + 'E1_caps_best.txt').read())
