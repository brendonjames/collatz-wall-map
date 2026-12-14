"""Build 371 E2 spot checks of the cold co-weight sweep, in Python big integers (independent of cold371.c).
(a) every cell the cold engine printed with co-weight bound <= 36 (and every printed weight cell): recompute the bound over all 144 D-residues;
(b) 40,000 random (class, sub-class) cells: recompute the min co-weight bound; it must be >= 34 except on the 2^8 shadow (c = 8, t = 0)."""
import random, sys, re
from multiprocessing import Pool
def S3(x):
    s = 0
    while x: x, d = divmod(x, 3); s += d
    return s
L = 72; M = 3**L - 1; o = 70607251260; g = 2 * 3**12; P13 = 3**13
Q = [(P13 * ((3**e - 1) // 2)) % M for e in range(144)]
cls = []; x = 1
for c in range(g):
    y = x; ok = True
    for _ in range(13):
        y, r = divmod(y, 3)
        if r == 2: ok = False; break
    if ok: cls.append((c, x))
    x = 2 * x % P13
def cell(c, t):
    K = pow(2, c, P13); wk = S3(K); n = c + o + g * t; A = (pow(2, n, M) - K) % M
    bz = min((0 if (q - A) % M == 0 else S3((q - A) % M)) for q in Q)
    bw = wk + (2 * L if A == 0 else S3(A))
    return 13 - wk + bz, bw
def chk(args):
    return [(c, t, cell(c, t)) for c, t in args]
if __name__ == '__main__':
    printed = []
    for line in open('/mnt/project-files/carryjump371/raw/' + sys.argv[1]):
        m = re.match(r'cell c (\d+) t (\d+) Bw (\d+) Bz (\d+)', line)
        if m: printed.append(tuple(map(int, m.groups())))
    rnd = random.Random(371); samp = [(rnd.choice(cls)[0], rnd.randrange(66430)) for _ in range(40000)]
    jobs = [(c, t) for c, t, _, _ in printed] + samp
    with Pool(4) as p: res = [r for part in p.map(chk, [jobs[i::64] for i in range(64)]) for r in part]
    R = {(c, t): v for c, t, v in res}
    mism = [(c, t, bw, bz, R[(c, t)]) for c, t, bw, bz in printed if R[(c, t)] != (bz, bw)]
    low = sorted((R[(c, t)][0], c, t) for c, t in samp)
    out = [f'(a) printed cold cells re-computed: {len(printed)}; mismatches (Bz, Bw): {len(mism)} {mism[:5]}',
           f'(b) random cells: {len(samp)}; min co-weight bound {low[0]}; any below 34 off the shadow: {[x for x in low if x[0] < 34 and not (x[1] == 8 and x[2] == 0)]}']
    open('/mnt/project-files/carryjump371/raw/E2_cospot.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
