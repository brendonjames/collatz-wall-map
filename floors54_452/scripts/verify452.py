"""Build 452 verifier. Writes floors54_452/raw/verify.txt only. Reads floors50_421 and raykiller405 read-only;
compiles 405's coldlift405.c into /tmp. Run: python3 -I -B verify452.py"""
import subprocess, os, re, math, sys
PF = '/mnt/project-files'; D = PF + '/floors54_452'; W = '/tmp/v452'; os.makedirs(W, exist_ok=True)
out = []; nok = 0; nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
B = W + '/coldlift405'
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-I' + PF + '/raykiller405/scripts', '-o', B, PF + '/raykiller405/scripts/coldlift405.c'], check=True)
env = dict(os.environ, OMP_NUM_THREADS='4')
def lift(L, o, M, T, fi, fo):
    r = subprocess.run([B, str(L), str(o), str(M), str(T), fi, fo], capture_output=True, text=True, env=env).stdout.strip().splitlines()
    s = r[-1].split(); return int(s[s.index(f'{T}:') + 1]), int(s[-1]), r[-2]
# P0: cell list = 421's histogram
cells = [l.split() for l in open(D + '/raw/P0_cells_Bw50.txt')]
h = {}
for c in cells: h[int(c[0])] = h.get(int(c[0]), 0) + 1
p421 = open(PF + '/floors50_421/raw/E1_pipeline_T50.txt').read()
m = dict((int(a), int(b)) for a, b in re.findall(r'(\d+):(\d+)', p421.split('\n')[1]))
chk('P0 cell list matches 421 histogram bins 38..50', all(h[k] == m[k] for k in h) and sum(h.values()) == 9323, str(sorted(h.items())))
chk('P0 2598 cells <= 48 and 6725 at 50', sum(v for k, v in h.items() if k <= 48) == 2598 and h[50] == 6725)
chk('P0 cells at bound 52 (421 sweep) = 21142', m[52] == 21142)
# moduli: NewMod = lcm chain, exact
o72, o48, o54, o78, o108 = 70607251260, 51840, 53003160, 27032094180, 30769400156463619560
M48 = math.lcm(o72, o48); M54 = math.lcm(M48, o54); M78 = math.lcm(M54, o78); M108 = math.lcm(M78, o108)
chk('lcm chain', (M48, M54, M78) == (2259432040320, 1760097559409280, 39790525525565592960), str(M108))
for L, o in ((48, o48), (54, o54), (78, o78), (108, o108)):
    chk(f'2^o_{L} = 1 mod odd part of 3^{L}-1', pow(2, o, (3**L - 1) >> ((3**L - 1) & -(3**L - 1)).bit_length() - 1) == 1)
# population counts
fi = W + '/all.txt'; open(fi, 'w').write(''.join(' '.join(c) + '\n' for c in cells))
n48, M, _ = lift(48, o48, o72, 52, fi, W + '/s48.txt'); n54, M2, _ = lift(54, o54, M, 52, W + '/s48.txt', W + '/s54.txt')
chk('population L48 survivors 100442, L54 survivors 8283571', (n48, n54) == (100442, 8283571), f'{n48} {n54}')
# re-run full chain on parents 0..3 (hardest-first order)
cells.sort(key=lambda t: (int(t[0]), int(t[2])))
exp54 = [2402, 978, 279, 2283]
for i in range(4):
    open(W + '/p.txt', 'w').write(' '.join(cells[i]) + '\n')
    a, M, _ = lift(48, o48, o72, 52, W + '/p.txt', W + '/a.txt'); b, M, _ = lift(54, o54, M, 52, W + '/a.txt', W + '/b.txt')
    c, M, hc = lift(78, o78, M, 52, W + '/b.txt', W + '/c.txt')
    if i < 3: chk(f'parent {i} (bound {cells[i][0]}) cleared at L78', b == exp54[i] and c == 0, f'L54 {b}, L78 {c}')
    else:
        chk('lethal C1: parent 3 is NOT cleared by L78 alone (one bad lift per residue)', c == b == 2283, f'{c}')
        d, M, hd = lift(108, o108, M, 52, W + '/c.txt', W + '/d.txt')
        chk('parent 3 cleared at L108, min 62', d == 0 and hd.split(':', 1)[1].split()[0].startswith('62:'), hd)
        e, _, _ = lift(108, o108, M78, 64, W + '/c.txt', W + '/e.txt')
        chk('lethal C2: same L108 run at T=64 leaves survivors (engine not blanket-killing)', e > 0, str(e))
# lethal C3: raising T at L48 must not lose cells (monotone)
x, _, _ = lift(48, o48, o72, 60, fi, W + '/t60.txt'); chk('C3 monotone: T=60 keeps more than T=52 at L48', x > n48, str(x))
# log ledger
t = open(D + '/raw/E1_chain_T52.txt').read()
chk('log: 250 parents processed, 250 certified, no SURVIVORS batch', '250 of 9323 parents processed, 250 certified' in t and 'SURVIVORS' not in t)
bd = sorted(int(y) for x in re.findall(r'bounds \[([^\]]*)\]', t) for y in x.split(','))
fm = [min(int(z.split(':')[0]) for z in hh.split()) for hh in re.findall(r'L(?:78|108): surv 0 \| min-hist ([^\n]*)', t)]
chk('log: all final-stage minima >= 52; every L108 minimum >= 56', min(fm) >= 52 and min(int(z.split(':')[0]) for hh in re.findall(r'L108: surv 0 \| min-hist ([^\n]*)', t) for z in hh.split()) >= 56)
chk('certified set = all 176 cells with bound <= 44 plus 74 at 46', [int(c[0]) for c in cells[:250]].count(46) == 74 and all(int(c[0]) <= 46 for c in cells[:250]))
out.append(f'TOTAL {nok}/{nall}')
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
