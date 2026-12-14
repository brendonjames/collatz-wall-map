# Build 398 E1b: beam-search upper bounds for d(2^n - 1) (w = 1 + d), n <= NMAX; candidates per state: the TOP closest units below R
# and their halves/quarters; states ranked by remaining size. Exact sums asserted.
import sys, math, re
sys.dont_write_bytecode = True
L3 = math.log2(3)
def isunit(x):
    if x <= 0: return False
    while x % 2 == 0: x //= 2
    while x % 3 == 0: x //= 3
    return x == 1
def cands(R, top):
    L = math.log2(R) if R < 2 ** 1000 else None
    out = []
    for b in range(int(L / L3) + 1):
        a = int(math.floor(L - b * L3))
        for x in (a + 1, a, a - 1, a - 2):
            if x >= 0:
                u = (3 ** b) << x
                if u <= R: out.append(u); break
    out.sort(reverse=True)
    return out[:top]
def beam(n, W, top):
    N = 2 ** n - 1
    layer = {N: []}
    for k in range(1, 60):
        nxt = {}
        for R, path in layer.items():
            if isunit(R): return k, path + [R]
            for u in cands(R, top):
                r2 = R - u
                if r2 not in nxt: nxt[r2] = path + [u]
        layer = dict(sorted(nxt.items())[:W])
    return None
out = []
def say(s): out.append(s); print(s, flush=True)
exact = {}
for line in open('/mnt/project-files/exactdbns398/raw/E1_wmin.txt'):
    m = re.match(r'n (\d+) d (\d+) ', line)
    if m: exact[int(m.group(1))] = int(m.group(2))
    m = re.match(r'n (\d+) d >= (\d+)', line)
    if m: exact[int(m.group(1))] = '>=%s' % m.group(2)
NMAX = int(sys.argv[1]); W = int(sys.argv[2]); TOP = int(sys.argv[3])
sys.path.insert(0, '/mnt/project-files/exactdbns398/scripts')
from hybrid398 import run
for n in range(2, NMAX + 1):
    k, path = beam(n, W, TOP)
    assert sum(path) + 1 == 2 ** n
    g, _ = run(n, 'greedy')
    say(f'n = {n}: beam d <= {k} (w <= {k + 1}); greedy w = {g}; exact d = {exact.get(n, "-")}')
open(sys.argv[4], 'w').write('\n'.join(out) + '\n')
