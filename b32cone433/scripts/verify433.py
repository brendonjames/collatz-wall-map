import sys, subprocess, os, json
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; B = f'{PF}/b32cone433'; R = f'{B}/raw'; S = f'{B}/scripts'
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a, capture_output=True, text=True, env=env).stdout
p0 = open(f'{R}/P0_coneDP.txt').read()
ck('N_1..N_10 = [2, 4, 8, 24, 64, 160, 544, 1600, 4352, 11264]' in p0 and 'rate = 0.5106' in p0, 'P0: word counts and free-rate fit 0.5106.. vs rho')
cen = open(f'{R}/E1_census_B32.txt').read()
ck('B 32 Tmax 26 champ 2211733015 meanT 0.340877' in cen, 'E1: B=32 record 26 at 2,211,733,015, meanT 0.340877')
os.makedirs('/tmp/v433', exist_ok=True)
subprocess.run(['gcc', '-O2', '-o', '/tmp/v433/b', f'{S}/b32cone433.c'], check=True)
live = run(['/tmp/v433/b', '24'])
ck(all(l in cen for l in live.split('\n') if l.startswith('B ')), 'E1 live: census rerun B<=24 identical to stored rows')
an = run(['python3', '-I', f'{S}/ana433.py', f'{R}/E1_census_B32.txt'])
ck('B<=32: tape/bit 0.358  ring/bit 0.338' in an, 'E1.2: pooled tape 0.358 / ring 0.338 per bit at B<=32')
ck('mean gap B=16..32: -0.37' in an, 'E1.1: record curve gap -0.37 vs independent-seed expectation')
ck('ring/B -> 0.662338' in an and '   32     26.03' in an, 'E1.2: record equation T*(32)=26.03, ring limit 0.662338')
ck(' B<=32  35  35  35  35  35     4        0.70' in an, 'E1.4: cut-orbit families 35/50 at B<=32')
ld = run(['python3', '-I', f'{S}/ladder433.py'])
ck('decade 17 complete and exact: True' in ld and 'decade 17 T* record: 131 at 56950096741513141' in ld, 'E2.1: decade-17 T* record 131 (complete, exact)')
ck('slope d=6..17: T* 7.976/decade' in ld, 'E2.1: T* ladder slope 7.976 per decade')
ck('mean |l-u|/2 = 2.115 +- 0.491' in ld and 'correlation d=5..17: +0.010' in ld, 'E2.2: best-of-two 2.115 +- 0.491 vs 2.409; tubes uncorrelated')
ct = run(['python3', '-I', f'{S}/ctrl433.py']); ck('CONTROLS ALL PASS' in ct, 'lethal controls C1-C4')
h = run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest']); ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{B}/build433.md']); ck('NAME SCAN CLEAN' in n, 'namescan411 on build433.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
