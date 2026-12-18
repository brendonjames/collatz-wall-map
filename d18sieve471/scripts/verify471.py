# Build 471 verifier. Writes ONLY d18sieve471/raw/verify.txt. Run from /mnt/project-files with python3 -I -B.
import sys, re, random
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
R = 'd18sieve471/raw/'; M = 'mirrorbreak386/raw/'
res = []
def chk(name, ok, info=''): res.append(f'{"PASS" if ok else "FAIL"}  {name}  {info}')
def lines(f): return open(f).read().split('\n')
def hdr(f):
    L = lines(f); h = L[0].split(); return (h[8], h[10]), [l for l in L if l.startswith('hist')][0], [l for l in L if l.startswith('champion')][0]
ok1 = ok2 = True; bad = []
for d in range(1, 17):
    a = hdr(R + f'P0_m0_d{d}.txt'); b = hdr(M + f'E1_upper_d{d}.txt'); c = hdr(R + f'P0_m1_d{d}.txt')
    if a[1] != b[1] or a[2] != b[2] or a[0] != b[0]: ok1 = False; bad.append(d)
    if c[2] != b[2] or c[0][0] != b[0][0]: ok2 = False; bad.append(-d)
chk('C1 mirror engine MODE 0 = 386 upper tube: histogram, Tmax, champion, decades 1-16', ok1, str(bad))
chk('C2 mirror legal-birth MODE 1 (LAZY, EMPTYCUT): Tmax and champion = 386, decades 1-16', ok2, str(bad))
chk('C3 mirror record list (MODE 2) = brute force on [1, 99999]', 'identical True' in open(R + 'P0_records_mirror.txt').read())
e1 = open(R + 'E1_d17_mirror.txt').read()
chk('C4 decade-17 mirror: histogram identical to 386, overflow list identical',
    [l for l in e1.split('\n') if l.startswith('hist')][0] == [l for l in lines(M + 'E1_upper_d17.txt') if l.startswith('hist')][0] and
    sorted(re.findall(r'OVF (\d+)', open(R + 'E1_d17_mirror_ovf.txt').read())) == sorted(re.findall(r'OVF (\d+)', open(M + 'E1_upper_d17_ovf.txt').read())))
# independent T* / T_cell (plain fractions, long lookahead, explicit tail bound)
def word(m, n, mir):
    w = []; k = m
    for _ in range(n):
        p = k & 1; w.append(1 - p if mir else p); k = (3 * k + p) >> 1
    return w
def tstar_ind(m, mir, n=700):
    w = word(m, n, mir)
    for t in range(n - 200):
        S = sum(Fr(2, 3) ** (s - t) for s in range(t, n) if w[s])
        tail = 3 * Fr(2, 3) ** (n - t)
        if S >= Fr(3, 2): return t
        if S + tail >= Fr(3, 2): return None
    return None
def tcell_ind(m, mir, nmax=400):
    w = word(m, nmax, mir)
    for T in range(1, nmax):
        for s in range(T):
            if sum(Fr(2, 3) ** (j - s) for j in range(s, T) if w[j]) >= Fr(3, 2): return T
    return None
m17 = 79699774322057803
top = open(R + 'E1_d17_mirror_top.txt').read()
chk('C5 decade-17 mirror T* record 135 at m = 79699774322057803 (k0 = -79699774322057804), recomputed independently',
    'T* 135 m 79699774322057803 T_cell 137' in top and tstar_ind(m17, 1) == 135 and tcell_ind(m17, 1) == 137)
chk('C6 decade-17 mirror exactness: best T* 135 >= THR - 2 = 116, runner-up 131', 'exact True' in open(R + 'E1_d17_mirror_Tstar.txt').read() and 'T* 131 m 25161129681864775' in top)
# mirror identity on real negative integers
rng = random.Random(471); okm = True
for _ in range(300):
    m = rng.randrange(1, 10 ** 18); k = -1 - m; mm = m
    for t in range(60):
        if (k & 1) != 1 - (mm & 1): okm = False
        k = -((-3 * k) // 2); mm = (3 * mm + (mm & 1)) >> 1
        if k != -1 - mm: okm = False
chk('C7 mirror identity k_t(-1-m) = -1 - m_t and parity complement (300 random m, 60 steps)', okm)
# mirror shadow rule (PROVED) and lethal: the lower-tube rule transplanted to the mirror fails
sh = all(tcell_ind((2 * m - 1) // 3, 1, 200) == tcell_ind(m, 1, 200) + 1 for m in range(5, 4000) if m % 3 == 2)
wrong = sum(1 for m in range(6, 4000) if m % 3 == 0 and tcell_ind(2 * m // 3, 1, 200) != tcell_ind(m, 1, 200) + 1)
chk('C8 mirror shadow rule: m = 2 mod 3 -> T_cell(parent) = T_cell(m) + 1, every m < 4000', sh)
chk('L1 lethal: the lower-tube prune class (m = 0 mod 3) is NOT unconditionally a shadow in the mirror', wrong > 0, f'{wrong} counterexamples')
lad = open(R + 'E1_ladder.txt').read()
ex = re.findall(r'exact (True|False)', lad)
chk('C9 mirror T* ladder decades 1-16: every decade exact', len(ex) == 16 and all(x == 'True' for x in ex))
for d, (ts, m) in {16: (121, 6190973126888191), 12: (91, 460228977969)}.items():
    chk(f'C10 mirror decade {d} T* = {ts} recomputed independently', tstar_ind(m, 1) == ts)
# E2
e2 = open(R + 'E2_summary.txt').read()
mm = re.search(r'decade-18 lower bounds: T_cell >= (\d+) \(m (\d+), mir (\d)\), T\* >= (\d+) \(m (\d+), mir (\d)\)', e2)
if mm:
    tc, mc, mic, ts, mt, mit = (int(x) for x in mm.groups())
    chk('C11 decade-18 lower bounds recomputed independently, and inside [1e17, 1e18)',
        tcell_ind(mc, mic) == tc and tstar_ind(mt, mit) == ts and 10 ** 17 <= mc < 10 ** 18 and 10 ** 17 <= mt < 10 ** 18, f'T_cell {tc}, T* {ts}')
else: chk('C11 decade-18 lower bounds present', False)
nf = sum(1 for r in res if r.startswith('FAIL'))
res.append(f'TOTAL {len(res) - nf}/{len(res)} PASS')
open(R + 'verify.txt', 'w').write('\n'.join(res) + '\n'); print('\n'.join(res))
