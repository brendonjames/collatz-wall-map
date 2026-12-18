# Build 527 verifier -> raw/verify.txt (and raw/harness.txt, raw/namescan.txt)
import sys, os, re, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1]); npass += bool(ok); nfail += (not ok)
J = '/mnt/project-files/nafpoly487/raw/E2_J3_residues.txt'
subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/sj527', os.path.join(HERE, 'streamjoin527.c')], check=True)
env = dict(os.environ, OMP_NUM_THREADS='2')
o = subprocess.run(['/tmp/sj527', '12', J, '4', '0', '4', '/dev/null'], capture_output=True, text=True, env=env).stdout
chk('after 65537: 230815080; after 65537*641: 3362414; after 65537*641*6700417: 0;' in o, 'fresh K = 12 run reproduces 487 exactly: 230,815,080 -> 3,362,414 -> 0')
k14 = open(os.path.join(RAW, 'E1_K14_regress.txt')).read()
m = re.search(r'after 65537: (\d+); after 65537\*641: (\d+); after 65537\*641\*6700417: (\d+); peak pair memory ([\d.]+) GB', k14)
chk(m and m.group(1) == '14771998052' and m.group(2) == '214426198' and m.group(3) == '48' and float(m.group(4)) < 1.5,
    f'K = 14 reproduces 487 exactly (14,771,998,052 -> 214,426,198 -> 48) at peak pair memory {m.group(4) if m else "?"} GB < 1.5 GB')
s14 = [l for l in open(os.path.join(RAW, 'E1_K14_surv.txt')) if l.startswith('SURV')]
N3 = 65537 * 641 * 6700417
okx = all(int(l.split()[6]) == (pow(3, int(l.split()[1]), N3) + pow(3, int(l.split()[2]), N3) + pow(3, int(l.split()[3]), N3) + pow(3, int(l.split()[4]), N3)) % N3 for l in s14)
chk(len(s14) == 48 and okx and all(int(l.split()[1]) % 2 == 1 and int(l.split()[3]) % 2 == 1 and int(l.split()[2]) % 2 == 0 and int(l.split()[4]) % 2 == 0 for l in s14),
    'the 48 K = 14 survivors are printed as (a, c, b, d) with a, b odd, c, d even, and their x = P + Q mod N3 recomputes exactly')
for fn, want in (('CTRL_plant1_K10.txt', 'after 65537: 3603783; after 65537*641: 52068; after 65537*641*6700417: 4;'), ('CTRL_plant2_K12.txt', 'after 65537: 230823032; after 65537*641: 3355468; after 65537*641*6700417: 4;')):
    t = open(os.path.join(RAW, fn)).read()
    chk(want in t and 'planted pair passes all three lenses: yes' in t, f'{fn}: planted quadruple passes all three lenses and the counts equal 487\'s plant runs')
r = open(os.path.join(RAW, 'E2_refine_K14.txt')).read()
chk('join survivors 48 (48 distinct (a, c, b, d)); alive after the 480-wheel lenses: 0' in r, 'E2: all 48 K = 14 survivors die to the 480-wheel lenses 97 * 414721 * 23041')
m = re.search(r'genuine small identities \(exponents < 30\) found by brute force: (\d+); passing the 480-wheel test: (\d+)', r)
chk(m and m.group(1) == m.group(2) and int(m.group(1)) >= 20, f'E2 lethal: {m.group(2) if m else "?"}/{m.group(1) if m else "?"} genuine small identities pass the 480-wheel test (it cannot kill a real solution)')
c16 = open(os.path.join(RAW, 'E1_K16_chunks.txt')).read()
ch = re.findall(r'CHUNK (\d+)/64 buckets (\d+)\.\.(\d+) right (\d+) left (\d+) probes (\d+) after65537 (\d+) after641 (\d+) after6700417 (\d+)', c16)
s16 = [l for l in open(os.path.join(RAW, 'E1_K16_surv.txt')) if l.startswith('SURV')]
nsum = sum(int(x[8]) for x in ch)
chk(len(ch) >= 1 and [int(x[0]) for x in ch] == list(range(len(ch))) and nsum == len(s16),
    f'K = 16: {len(ch)} of 64 chunks finished in order (buckets 0..{ch[-1][2] if ch else "?"}), {nsum} three-lens survivors, all printed')
r16 = open(os.path.join(RAW, 'E2_refine_K16.txt')).read()
m = re.search(r'join survivors (\d+) \((\d+) distinct \(a, c, b, d\)\); alive after the 480-wheel lenses: (\d+)', r16)
chk(m and int(m.group(1)) == len(s16) and m.group(3) == '0', f'E2: all {m.group(1) if m else "?"} K = 16 survivors from the finished chunks die to 97 * 414721 * 23041')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build527.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build527.md: 0 hits')
pyc = [os.path.join(dp, f) for b in ('threebitw4_k16_527', 'nafpoly487', 'reach65537_456') for dp, _, fs in os.walk(os.path.join(ROOT, b)) for f in fs if f.endswith('.pyc')]
chk(not pyc, 'no .pyc in threebitw4_k16_527 / nafpoly487 / reach65537_456')
L.append(f'\nverify527: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
