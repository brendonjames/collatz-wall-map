# Build 482 verifier -> raw/verify.txt
import sys, os, re, json, math, subprocess, glob
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'raykiller405')): ARCH = '/mnt/project-files'
TMP = '/tmp/v482'; os.makedirs(TMP, exist_ok=True)
L = []
def chk(ok, msg): L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1])
env = dict(os.environ, OMP_NUM_THREADS='4')
def sh(a): return subprocess.run(a, capture_output=True, text=True, env=env)
# builds: new engine (fast), Build 405 engine compiled from the archive, unchanged
sh(['gcc', '-O3', '-march=native', '-fopenmp', '-I' + HERE, '-o', f'{TMP}/new', os.path.join(HERE, 'fastlift482.c')])
sh(['cp', os.path.join(ARCH, 'raykiller405/scripts/cold405.h'), TMP]); sh(['cp', os.path.join(ARCH, 'raykiller405/scripts/coldlift405.c'), TMP])
sh(['gcc', '-O2', '-fopenmp', '-I' + TMP, '-o', f'{TMP}/old', f'{TMP}/coldlift405.c'])
sh(['gcc', '-O2', '-I' + HERE, '-o', f'{TMP}/s3t', os.path.join(HERE, 's3test482.c')])
r = sh([f'{TMP}/s3t']).stdout
chk('mismatches 0 of 20000000' in r, 'fast base-3 digit sum = Build 405 digit sum on 2*10^7 random 192-bit inputs')
o78 = 27032094180; o108 = 30769400156463619560; Mod54 = 1760097559409280; NM78 = 39790525525565592960
res54 = os.path.join(RAW, 'P0_batch0_L54_residues.txt'); s78 = os.path.join(RAW, 'P0_batch0_L78_survivors_fullscan.txt')
def run(b, Lv, o, Mod, T, fin, tag):
    fo = f'{TMP}/{tag}.txt'; out = sh([b, str(Lv), str(o), str(Mod), str(T), fin, fo]).stdout.strip().splitlines()
    return out[-2:], sorted(open(fo).read().split('\n'))
a = run(f'{TMP}/old', 78, o78, Mod54, 56, res54, 'o78'); b = run(f'{TMP}/new', 78, o78, Mod54, 56, res54, 'n78')
chk(a == b and len(a[1]) > 40000, f'bit-for-bit: L = 78, T = 56 on 13,323 residues: same histogram and same {len(a[1]) - 1} survivors (old engine vs new)')
open(f'{TMP}/s78h.txt', 'w').write(''.join(open(s78).readlines()[:30]))
a = run(f'{TMP}/old', 108, o108, NM78, 70, f'{TMP}/s78h.txt', 'o108'); b = run(f'{TMP}/new', 108, o108, NM78, 70, f'{TMP}/s78h.txt', 'n108')
chk(a == b and len(a[1]) > 5, f'bit-for-bit: L = 108, T = 70 on 30 residues (16.6 M lifts): same histogram and same {len(a[1]) - 1} survivors')
# dedup logic vs per-residue at T = 70 (non-empty survivors): L = 108 on those 30 residues
rows = [tuple(map(int, l.split())) for l in open(f'{TMP}/s78h.txt')]
G = math.gcd(NM78, o108); keys = sorted({(c, n % G) for j, c, n in rows})
open(f'{TMP}/k.txt', 'w').write(''.join(f'0 {c} {k}\n' for c, k in keys))
sh([f'{TMP}/new', '108', str(o108), str(G), '70', f'{TMP}/k.txt', f'{TMP}/ko.txt'])
cs = [tuple(map(int, l.split())) for l in open(f'{TMP}/ko.txt')]
def crt(n1, m1, n2, m2):
    g = math.gcd(m1, m2); m2g = m2 // g; t = ((n2 - n1) // g) * pow(m1 // g, -1, m2g) % m2g
    return (n1 + m1 * t) % (m1 // g * m2)
glued = sorted(f'{max(j0, j)} {c} {crt(n, NM78, m, o108)}' for j0, c, n in rows for j, c2, m in cs if c2 == c and (m - n) % G == 0)
per = [x for x in b[1] if x]
chk(glued == per, f'class dedup = per-residue scan at L = 108, T = 70: {len(keys)} classes reproduce all {len(per)} survivors exactly')
P = json.load(open(os.path.join(RAW, 'P0_phase.json')))
chk(P['G78_eq_parent'] and P['oneper'], 'P0: gcd(Mod54, o78) = gcd(o72, o78): every residue of a parent sees the same 22,607 classes mod o78')
chk(P['ncls'] == 1 and P['maxper'] == 1 and P['nS'] == 2283, 'P0: batch 0 L = 78 survivors are 2283 copies of ONE class (c, n mod o78), one per residue')
chk(P['pred_ok'], 'P0: parent-level scan (10 x 22,607 evaluations) + CRT gluing reproduces the full per-residue scan exactly')
# 452 regression and the E1 ledger
def parse(f):
    d = {}; cur = None
    for l in open(f):
        m = re.match(r'batch (\d+)\.\.(\d+)', l)
        if m: cur = (int(m.group(1)), int(m.group(2))); d[cur] = [l.split(':')[0].split('): ')[-1]]
        m = re.match(r'\s+L(\d+): surv (\d+) \| min-hist ([\d: ]+)', l)
        if m and cur: d[cur].append((m.group(1), m.group(2), m.group(3).strip()))
    return d
a = parse(os.path.join(ARCH, 'floors54_452/raw/E1_chain_T52.txt'))
logs = sorted(glob.glob(os.path.join(RAW, 'E1_chain482_T52_from*.txt')))
b = {}
for f in logs: b.update(parse(f))
same = sum(1 for k in a if k in b and [x for x in a[k][1:]] == [x for x in b[k][1:]])
chk(same == 25, f'all 25 batches of Build 452 reproduced exactly by the new chain (stage survivor counts and every histogram): {same}/25')
covered = set(); cleared = set(); bad = []
for (s, e), v in b.items():
    for i in range(s, e + 1): covered.add(i)
for f in logs:
    for l in open(f):
        m = re.match(r'batch (\d+)\.\.(\d+) .*: (CLEARED|SURVIVORS)', l)
        if m:
            rng = range(int(m.group(1)), int(m.group(2)) + 1)
            if m.group(3) == 'CLEARED': cleared.update(rng)
            else: bad.append(m.group(1))
NC = sum(1 for _ in open(os.path.join(ARCH, 'floors54_452/raw/P0_cells_Bw50.txt')))
chk(len(cleared) == len(covered) and not bad, f'E1: every processed parent batch CLEARED: {len(cleared)} of {NC} parent cells certified >= 52')
json.dump(dict(certified=len(cleared), total=NC, all=len(cleared) == NC), open(os.path.join(RAW, 'E1_summary.json'), 'w'))
mins108 = []
for f in logs:
    for l in open(f):
        m = re.match(r'\s+L108: surv \d+ \| min-hist (\d+):', l)
        if m: mins108.append(int(m.group(1)))
chk(mins108 and min(mins108) >= 54, f'every residue reaching L = 108 lands at >= {min(mins108) if mins108 else "?"} ({len(mins108)} batches reached L = 108)')
# lethal: raising T makes survivors appear (the engine does not kill everything)
a = run(f'{TMP}/new', 108, o108, NM78, 68, f'{TMP}/s78h.txt', 'l68')
chk(len([x for x in a[1] if x]) > 0, f'lethal: at T = 68 the same 30 residues leave {len([x for x in a[1] if x])} survivors at L = 108')
np_ = sum(l.startswith('[PASS]') for l in L); L.append(f'\nverify482: {np_} PASS, {len(L) - np_} FAIL'); print(L[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
