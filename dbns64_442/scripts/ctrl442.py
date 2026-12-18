# Build 442 lethal controls.  usage: ctrl442.py WMIN_BIN OUT
import sys, subprocess, re, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
WMIN = sys.argv[1]; OUT = sys.argv[2]
out = []; fails = 0
def say(s): out.append(s); print(s, flush=True)
def check(name, ok, detail=''):
    global fails
    fails += (not ok); say(f'{"PASS" if ok else "FAIL"} {name} {detail}')
# C1: the new engine reproduces every exact value archived by 398 (n <= 52 and 54)
old = {}
for line in open('/mnt/project-files/exactdbns398/raw/E1_wmin.txt'):
    m = re.match(r'n (\d+) d (\d+) w_min (\d+)', line)
    if m: old[int(m.group(1))] = int(m.group(3))
res = subprocess.run([WMIN, '1', '54', '1', '8', '10', '5', '20000000000'], capture_output=True, text=True).stdout
new = {}
for line in res.split('\n'):
    m = re.match(r'n (\d+) k (\d+) WITNESS', line)
    if m: new[int(m.group(1))] = int(m.group(2)) + 1
same = all(new.get(n) == w for n, w in old.items())
check('C1 engine reproduces all archived 398 minima', same and len(old) >= 50, f'({len(old)} values; first mismatch {[n for n in old if new.get(n) != old[n]][:3]})')
# C2: every witness line sums exactly, and no witness repeats a term (u + u = 2u would merge)
wl = [l for l in res.split('\n') if 'WITNESS' in l]
ok = all(l.endswith('sumcheck 1') for l in wl)
rep = 0
for l in wl:
    t = re.findall(r'2\^\d+\*3\^\d+', l)
    rep += len(t) != len(set(t))
check('C2 all witnesses sum to 2^n exactly; no repeated term', ok and rep == 0, f'({len(wl)} witnesses, repeats {rep})')
# C3: residue lower bound is sound: c[R mod M] <= exact d(R) for every R < 2^16 (M = 2^6 3^3); a doctored table must break it
LIM = 1 << 16
units = sorted({(1 << a) * 3 ** b for a in range(17) for b in range(11) if (1 << a) * 3 ** b < LIM})
d = [0] + [99] * (LIM - 1)
import bisect
for r in range(1, LIM):
    best = 99
    for u in units[:bisect.bisect_right(units, r)]:
        v = d[r - u] + 1
        if v < best: best = v
    d[r] = best
M = 64 * 27
gens = sorted({u % M for u in [(1 << a) * 3 ** b for a in range(70) for b in range(45)]} - {0})
def table(gs):
    c = [99] * M; c[0] = 0; fr = [0]
    while fr:
        nf = []
        for r in fr:
            for g in gs:
                s = (r + g) % M
                if c[s] == 99: c[s] = c[r] + 1; nf.append(s)
        fr = nf
    return c
c = table(gens)
viol = sum(1 for R in range(1, LIM) if c[R % M] > d[R])
check('C3a residue bound c[R mod M] <= d(R) for all R < 2^16', viol == 0, f'(max cost {max(c)}, violations {viol})')
bad = table([g for g in gens if g % 2 == 0 or g % 3 == 0])     # drop the odd residues coprime to 6: unsound
viol2 = sum(1 for R in range(1, LIM) if bad[R % M] > d[R])
check('C3b doctored table (odd unit residues removed) is caught overclaiming', viol2 > 0, f'({viol2} violations)')
# C4: lookahead with TOP = 1 is the greedy; greedy reproduces the archived 365/398 counts
from look442 import run
check('C4a la2 with TOP = 1 equals greedy at n = 1000, 5000', all(run(n, 'la2', 1) == run(n, 'greedy', 1) for n in (1000, 5000)))
check('C4b greedy w = 106 at n = 1000, 830 at n = 10000 (archived)', run(1000, 'greedy', 1) == 106 and run(10000, 'greedy', 1) == 830)
say(f'CTRL SUMMARY: {"ALL PASS" if fails == 0 else f"{fails} FAIL"}')
open(OUT, 'w').write('\n'.join(out) + '\n')
