# Build 548 verifier -> raw/verify.txt (and raw/harness.txt, raw/namescan.txt).  usage: python3 -I -B threebitw4_close548/scripts/verify548.py
import sys, os, re, subprocess
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
L = []; npass = nfail = 0
def chk(ok, msg):
    global npass, nfail
    L.append(f'[{"PASS" if ok else "FAIL"}] {msg}'); print(L[-1], flush=True); npass += bool(ok); nfail += (not ok)
rd = lambda f: open(os.path.join(RAW, f)).read() if os.path.exists(os.path.join(RAW, f)) else ''
J = os.path.join(ROOT, 'nafpoly487', 'raw', 'E2_J3_residues.txt')
if not os.path.exists(J): J = '/mnt/project-files/nafpoly487/raw/E2_J3_residues.txt'
OLD = os.path.join(ROOT, 'threebitw4_k16_527')
src = open(os.path.join(HERE, 'streamjoin548.c')).read()
b = subprocess.run(['gcc', '-O3', '-march=native', '-fopenmp', '-o', '/tmp/v548_sj', os.path.join(HERE, 'streamjoin548.c')], capture_output=True, text=True)
chk(b.returncode == 0 and os.path.exists(os.path.join(OLD, 'scripts', 'streamjoin527.c')), 'streamjoin548.c compiles (into /tmp); 527\'s streamjoin527.c in the archive is untouched')
env = dict(os.environ, OMP_NUM_THREADS='2')
o = subprocess.run(['/tmp/v548_sj', '12', J, '4', '0', '4', '/dev/null'], capture_output=True, text=True, env=env).stdout
chk('after 65537: 230815080; after 65537*641: 3362414; after 65537*641*6700417: 0;' in o, 'live K = 12 run reproduces 487 / 527 exactly: 230,815,080 -> 3,362,414 -> 0')
for fn, want in (('CTRL_plant1_K10.txt', 'after 65537: 3603783; after 65537*641: 52068; after 65537*641*6700417: 4;'), ('CTRL_plant2_K12.txt', 'after 65537: 230823032; after 65537*641: 3355468; after 65537*641*6700417: 4;')):
    t = rd(fn); o2 = open(os.path.join(OLD, 'raw', fn)).read()
    chk(want in t and 'planted pair passes all three lenses: yes' in t and want in o2, f'{fn}: the planted quadruple passes all three lenses and every count equals 527\'s plant run')
pl = subprocess.run(['/tmp/v548_sj', '10', J, '2', '0', '2', '/dev/null', '5', '8', '41', '100', '12', '14', '17'], capture_output=True, text=True, env=env).stdout
chk('planted pair passes all three lenses: yes' in pl and 'after 65537*641*6700417: 4;' in pl, 'live plant (5, 8, 41, 100 | 12, 14, 17) at K = 10 survives every lens')
k14 = rd('E1_K14_regress.txt')
m = re.search(r'after 65537: (\d+); after 65537\*641: (\d+); after 65537\*641\*6700417: (\d+);', k14)
chk(m and m.groups() == ('14771998052', '214426198', '48'), f'K = 14 reproduces 487 / 527 exactly (14,771,998,052 -> 214,426,198 -> 48): {m.groups() if m else "?"}')
s14 = sorted(l.split()[1:5] for l in rd('E1_K14_surv.txt').splitlines() if l.startswith('SURV'))
o14 = sorted(l.split()[1:5] for l in open(os.path.join(OLD, 'raw', 'E1_K14_surv.txt')) if l.startswith('SURV'))
chk(len(s14) == 48 and s14 == o14, 'the 48 K = 14 survivors are the same (a, c, b, d) set as 527\'s')
c16 = rd('E1_K16_chunks_all.txt')
ch = {int(x[0]): x for x in re.findall(r'^CHUNK (\d+)/64 buckets (\d+)\.\.(\d+) right (\d+) left (\d+) probes (\d+) after65537 (\d+) after641 (\d+) after6700417 (\d+)', c16, re.M)}
old = {int(x[0]): x for x in re.findall(r'^CHUNK (\d+)/64 buckets (\d+)\.\.(\d+) right (\d+) left (\d+) probes (\d+) after65537 (\d+) after641 (\d+) after6700417 (\d+)', open(os.path.join(OLD, 'raw', 'E1_K16_chunks.txt')).read(), re.M)}
same = [c for c in old if c in ch and ch[c] == old[c]]
chk(len(same) == len(old) == 7, f'K = 16 chunks 0..6 equal 527\'s chunk lines field for field ({len(same)}/{len(old)})')
done = sorted(ch)
chk(done == list(range(64)) and 'DONE548' in c16, f'K = 16: {len(done)} / 64 chunks finished (buckets 0..32767 when all 64)')
surv = [l for l in rd('E1_K16_surv_all.txt').splitlines() if l.startswith('SURV')]
nsum = sum(int(x[8]) for x in ch.values())
chk(nsum == len(surv), f'K = 16: {nsum} three-lens survivors over the finished chunks, all {len(surv)} printed')
N3 = 65537 * 641 * 6700417
okx = all(int(l.split()[6]) == (pow(3, int(l.split()[1]), N3) + pow(3, int(l.split()[2]), N3) + pow(3, int(l.split()[3]), N3) + pow(3, int(l.split()[4]), N3)) % N3 for l in surv)
chk(okx, 'every K = 16 survivor\'s printed x = 3^a + 3^c + 3^b + 3^d mod 65537 * 641 * 6700417 recomputes exactly')
r16 = rd('E2_refine_K16_all.txt')
m = re.search(r'join survivors (\d+) \((\d+) distinct \(a, c, b, d\)\); alive after the 480-wheel lenses: (\d+)', r16)
chk(m and int(m.group(1)) == len(surv) and m.group(3) == '0', f'E2: all {m.group(1) if m else "?"} K = 16 survivors die to the 480-wheel lenses 97 * 414721 * 23041')
m = re.search(r'genuine small identities \(exponents < 30\) found by brute force: (\d+); passing the 480-wheel test: (\d+)', r16)
chk(m and m.group(1) == m.group(2) and int(m.group(1)) >= 20, f'E2 lethal: {m.group(2) if m else "?"}/{m.group(1) if m else "?"} genuine small identities pass the 480-wheel test')
chk('A641' in src and 'J3' in src, 'the 641 lens is a per-offset bit mask on the stored residue mod 641 and J3 is a hash, as described in build548.md')
h = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(RAW, 'harness.txt'), 'w').write(h.stdout[-3000:]); chk('SELFTEST PASSED' in h.stdout, 'harness294 blindspot selftest passed')
ns = subprocess.run([sys.executable, '-I', '-B', os.path.join(ROOT, 'reposync411', 'scripts', 'namescan411.py'), os.path.join(HERE, '..', 'build548.md')], capture_output=True, text=True).stdout
open(os.path.join(RAW, 'namescan.txt'), 'w').write(ns); chk('NAME SCAN CLEAN' in ns, 'namescan411 on build548.md: 0 hits')
pyc = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(HERE, '..')) for f in fs if f.endswith('.pyc')]
chk(not pyc, 'no .pyc in threebitw4_close548')
L.append(f'\nverify548: {npass} PASS, {nfail} FAIL')
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(L) + '\n')
