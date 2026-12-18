"""Build 506 verifier.  usage: python3 -I -B scripts/verify506.py   (writes raw/verify.txt)
Recompiles 486's sieve486.c (unchanged) in a temp dir; reruns P0; rechecks the pin table by brute force over parities;
rereads stages C and D (every slice accounted for, every post-23041 state dead), reruns two sieve slices byte for byte,
reruns stage E + the box, and checks that the complete solution set in N^9 is exactly the 22 census values."""
import os, re, sys, subprocess, tempfile, itertools
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
sys.path.insert(0, HERE)
from pins506 import o3_of, cp_of, mask_of, line, census
res = []
def chk(name, ok, info=''):
    res.append((name, bool(ok), info)); print(('PASS ' if ok else 'FAIL ') + name + (' : ' + info if info else ''), flush=True)
tmp = tempfile.mkdtemp(prefix='v506_'); BIN = os.path.join(tmp, 'sieve486')
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', BIN, '/mnt/project-files/sixbit480_486/scripts/sieve486.c'], check=True, capture_output=True)
# --- P0
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'p0_506.py'), BIN, os.path.join(tmp, 'P0.txt')], check=True, capture_output=True)
P = open(os.path.join(tmp, 'P0.txt')).read()
chk('P0 rerun reproduces raw/P0.txt', P == open(os.path.join(RAW, 'P0.txt')).read())
chk('P0: pin table equals the brief; 0 census omissions', 'equals the brief (g>=3 -> 3 odd; g=1,h>=3 -> 0 odd; g=2,h>=3 -> 1 odd; (1,2) -> 2 odd): True' in P and 'census omissions: 0' in P)
chk('P0: 56/56 planted r = 3 and r = 2 solutions survive with their own state, under every (o3, mask) branch; 56/56 lethal nudges die',
    'PLANTS SURVIVING EVERY STAGE WITH THEIR OWN STATE: 56/56' in P and 'LETHAL NUDGES KILLED: 56/56' in P)
# --- independent brute force of the pins over parities (3^t mod 8 depends on t mod 2; 2^x mod 3 on x mod 2)
ok8 = True
for g, h in itertools.combinations(range(1, 18), 2):
    for pa in itertools.product((0, 1), repeat=3):
        rhs = sum(1 if p == 0 else 3 for p in pa) % 8; lhs = (1 + (1 << g) + (1 << h)) % 8
        if (rhs == lhs) != (sum(pa) == o3_of((g, h))[1]): ok8 = False
chk('brute force: for all 136 (g, h) and all 8 parity patterns of (a, b, c), LHS == RHS (mod 8) iff o3 equals the table', ok8)
ok3 = all(((1 + sum(1 if p == 0 else 2 for p in pat)) % 3 == 0) == (sum(pat) in (0, 3)) for pat in itertools.product((0, 1), repeat=5))
chk('brute force: for all 32 parity patterns of the five non-zero bits, 1 + sum 2^x == 0 (mod 3) iff the odd count is 0 or 3', ok3)
okcell = all(sum(1 for p in pa if p == cp_of(sum(pa))) >= 2 for pa in itertools.product((0, 1), repeat=3))
chk('cell completeness: every parity pattern of (a, b, c) has two exponents of the chosen cell parity', okcell)
# --- stages C and D
for st, n, nf in (('C', 136, 3), ('D', 680, 2)):
    t = open(os.path.join(RAW, f'E{1 if st == "C" else 2}_stage{st}.txt')).read()
    jobs = re.findall(r'^JOB (F[\d_]+) +mask (\d+): cells (\d+) .* states (\d+)', t, re.M)
    empty = re.findall(r'^(F[\d_]+): mask empty', t, re.M)
    tags = [j[0] for j in jobs] + empty
    want = ['F' + '_'.join(map(str, f)) for f in itertools.combinations(range(1, 18), 5 - nf)]
    masks_ok = all(int(m) == mask_of(tuple(map(int, tg[1:].split('_'))), nf) for tg, m, _, _ in jobs)
    chk(f'stage {st}: every one of the {n} slices ran exactly once (or was emptied by the mod 3 mask), each with 536,887,296 cells and the pinned mask',
        sorted(tags) == sorted(want) and len(tags) == len(set(tags)) == n and all(c == '536887296' for _, _, c, _ in jobs) and masks_ok, f'jobs {len(jobs)}, mask-empty {len(empty)}')
    stt = [tg for tg, _, _, s in jobs if s != '0']
    refs = re.findall(r'^refine (F[\d_]+) \(E = \d+\): (ALL DEAD|SOMETHING ALIVE)', t, re.M)
    chk(f'stage {st}: every slice with states after 23041 was refined, and every refined state is dead', sorted(stt) == sorted(r[0] for r in refs) and all(r[1] == 'ALL DEAD' for r in refs) and f'STAGE {st} VERDICT: slices {n}, open after refinement 0 []' in t,
        f'slices with states: {stt}')
    for tg, _, _, s in jobs:
        if s != '0':
            R = open(os.path.join(RAW, f'E{1 if st == "C" else 2}_stage{st}_{tg}_refine.txt')).read()
            chk(f'stage {st} {tg}: archived refinement says ALL DEAD', 'ALL DEAD: True' in R)
# ghost anatomy: every post-23041 state is the shadow of an exact small identity
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'ghosts506.py'), os.path.join(tmp, 'G.txt'), os.path.join(RAW, 'E1_stageC.txt'), os.path.join(RAW, 'E2_stageD.txt')], check=True, capture_output=True)
G = open(os.path.join(tmp, 'G.txt')).read()
chk('ghost anatomy rerun reproduces raw/E2_ghost_anatomy.txt; all 38 post-23041 states (9 in C, 29 in D) are shadows of exact identities with a free bit below 18',
    G == open(os.path.join(RAW, 'E2_ghost_anatomy.txt')).read() and 'states 38; explained as shadows of exact repeated-exponent identities: 38' in G)
gen = sorted(set(int(x) for x in re.findall(r'GENUINE census solution (\d+) \(in the census\)', G)))
chk('the only genuine solutions among the shadows are census values (196833 in slice (5, 6, 7), 6669 in slice (2, 3, 9))', gen == [6669, 196833] and 'NOT in the census' not in G, str(gen))
X = open(os.path.join(RAW, 'E3_allpairs_C.txt')).read()
chk('belt and braces: the 31 stage C slices with g in {1, 2} rerun on all pairs of every parity are also dead', 'ALL-PAIRS VERDICT: slices 31, open after refinement 0 []' in X and len(re.findall(r'^JOB F[12]_\d+ +mask \d+: cells 2147516416 ', X, re.M)) == 31)
# byte-for-byte rerun of one C slice and one D slice
def rerun(st, nf, fixed):
    E = 1 + sum(1 << x for x in fixed); cp = cp_of(o3_of(fixed[:2])[1]); tag = 'F' + '_'.join(map(str, fixed))
    r = subprocess.run([BIN, '3', str(nf), '18', '0', str(cp), 'batch'], input=line(tag, E, mask_of(fixed, nf)), capture_output=True, text=True, check=True).stdout
    J = [l for l in r.splitlines() if l.startswith('JOB')][0]
    t = open(os.path.join(RAW, f'E{1 if st == "C" else 2}_stage{st}.txt')).read()
    return any(l.startswith(J) for l in t.splitlines())
chk('stage C slice (1, 2) rerun gives the archived JOB line byte for byte', rerun('C', 3, (1, 2)))
chk('stage D slice (2, 7, 10) (the low part of 533,637) rerun gives the archived JOB line byte for byte', rerun('D', 2, (2, 7, 10)))
# --- stage E and the box
subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'stageE506.py'), os.path.join(tmp, 'E.txt')], check=True, capture_output=True)
E = open(os.path.join(tmp, 'E.txt')).read()
strip = lambda s: re.sub(r'[0-9.]+ s\b', 's', s)
chk('stage E + box rerun reproduces raw/E2_stageE_box.txt (timings aside)', strip(E) == strip(open(os.path.join(RAW, 'E2_stageE_box.txt')).read()))
chk('stage E: 2,380 slices, 0 open leaves', re.search(r'STAGE E: 2380 slices, certified leaves \d+, open leaves 0', E) is not None)
chk('stage E: slice (2, 7, 10, 13) holds the genuine 533,637 at k = 19 = 3^2 + 3^7 + 3^12', '(2, 7, 10, 13): certified leaves' in E and 'solutions [(19, [2, 7, 12])]' in E)
VE = [int(x) for x in re.search(r'VALUES_STAGE_E: ([\d ]*)', E)[1].split()]; VB = [int(x) for x in re.search(r'VALUES_BOX: ([\d ]*)', E)[1].split()]
C22 = census(); cv = sorted(c[0] for c in C22); a1 = sorted(c[0] for c in C22 if c[2][0] >= 1); a0 = sorted(c[0] for c in C22 if c[2][0] == 0)
a0_486 = sorted(int(x) for x in re.findall(r'^\s+(\d+) = 1 \+', open('/mnt/project-files/sixbit480_486/raw/E2_a0_branch.txt').read(), re.M))
chk('486 a = 0 branch: exactly 739, 811, 2191, 2215, 8749, 4785157', a0_486 == [739, 811, 2191, 2215, 8749, 4785157] == a0)
def tern(n):
    d = []
    while n: d.append(n % 3); n //= 3
    return d
def isw3(n): d = tern(n); return max(d) <= 1 and sum(d) == 3
a1_found = sorted(v for v in VE + VB if isw3(v) and tern(v)[0] == 0)
chk('a >= 1: stage E (k >= 18) + the box (k <= 17) give exactly the 16 census values with a >= 1', a1_found == a1 and len(a1) == 16, str(a1_found))
full = sorted(set(a1_found) | set(a0_486))
chk('complete solution set in N^9: exactly the 22 census values (16 with a >= 1, 6 with a = 0)', full == cv and len(full) == 22)
chk('every one of the 22 values re-checked in big integers: six binary ones (bit 0 set) and exactly three ternary ones', all(bin(v).count('1') == 6 and v & 1 and isw3(v) for v in full))
# --- lethal controls
sys.dont_write_bytecode = True; sys.path.insert(0, '/mnt/project-files/twobit318/scripts'); import lens318 as L
Lz = L.Lens(-(1 + 4 + 128 + 1024 + 8192) - (1 << 20), 3, 18, log=lambda s: None); r = Lz.run(2, 40, 1500)
chk('lethal: nudging slice (2, 7, 10, 13) by 2^20 removes the 533,637 solution from the lens (no solution, 0 open)', r['sols'] == [] and r['open'] == [])
Lz = L.Lens(-(1 + 4 + 128 + 1024) - (1 << 19), 3, 6, log=lambda s: None); r = Lz.run(2, 40, 1500)
chk('control: re-sliced as (2, 7, 10, 19) with the free bit allowed down to 6, the lens finds 533,637 again through k = 13', (13, [2, 7, 12]) in [(k, list(e)) for k, e in r['sols']] and r['open'] == [])
abc, xs = (4, 43, 98), (21, 30); Ep = sum(3 ** t for t in abc) - sum(2 ** x for x in xs)
from pins506 import args
o_good = subprocess.run(args(BIN, 3, 2, 2, 0, Ep) + ['plant', '4', '98'], capture_output=True, text=True, check=True).stdout
o_bad = subprocess.run(args(BIN, 3, 2, 1, 0, Ep) + ['plant', '4', '98'], capture_output=True, text=True, check=True).stdout
chk('lethal: a plant with one odd free bit survives under its own mask (2) and dies when the mask is wrong (1)', 'STATE' in o_good and 'STATE' not in o_bad)
p = sum(ok for _, ok, _ in res)
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(('PASS ' if ok else 'FAIL ') + nm + (' : ' + i if i else '') for nm, ok, i in res) + f'\nverify506: {p}/{len(res)} PASS\n')
print(f'verify506: {p}/{len(res)} PASS'); sys.exit(0 if p == len(res) else 1)
