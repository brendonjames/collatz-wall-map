import sys, subprocess, re, os, json
sys.dont_write_bytecode = True
PF = '/mnt/project-files'; R = f'{PF}/coweight12_422/raw'; env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res = []
def ck(ok, m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
M_RAY = 163966154111079463951335996286866622653415831762847135191645545483286770432000
ck(str(M_RAY) in open(f'{PF}/shadowray399/raw/P0.txt').read(), 'M_ray equals the 78-digit modulus stored by Build 399')
# padded 2^8 identities: 256 + sum of the nine low zeros = (3^13 - 1)/2 ; exact a = 0 solutions of the pinned equation
ck(256 + sum(3 ** z for z in (3, 4, 6, 7, 8, 9, 10, 11, 12)) == (3 ** 13 - 1) // 2, '256 + sum_{z in {3,4,6..12}} 3^z = (3^13 - 1)/2')
ck(all(3 ** k - 1 - 2 * sum(3 ** i for i in range(k)) == 0 for k in (2, 3, 4)) and 3 ** 2 - 1 - 8 == 0,
   'the padded shadow tuples (u = 0..k-1, E = k) and (0,0,0,0; E = 2) are exact integer solutions with a = 0')
ck(all((2 ** (a + 9) - 512) % 1024 == 512 for a in range(1, 40)), 'left side 2^9(2^a - 1) is 512 mod 1024 for every a >= 1')
out = subprocess.run(['python3', f'{PF}/coweight12_422/scripts/raysieve422.py', '3144960'], capture_output=True, text=True, env=env).stdout
rows = re.findall(r'\|Z\| = (\d+), upper residues .*?: (\d+) lifted tuples, (\d+) survive', out)
ck(len(rows) == 6 and all(a == '0' for _, _, a in rows), f'fresh ray sieve: all 6 token families, {sum(int(t) for _, t, _ in rows)} lifted tuples, 0 survivors')
c = open(f'{R}/E1_ctrl.txt').read()
ck(c.count('True') == 4 and 'min pairwise gcd of the shadow moduli: 6' in c, 'control: exact a = 0 tuples survive every odd lens (4/4 families that have one); window gcd 6')
t = open(f'{R}/E2_tail12_sample.txt').read() + open(f'{R}/E2_tail12_sample_step36.txt').read()
d = re.findall(r'j = (\d+) mod 432: (\w+)', t)
ck(len(d) == 24 and all(x == 'dead' for _, x in d) and len({int(j) % 36 for j, _ in d}) >= 12, 'co-weight 12 tail sample: 24/24 residues dead, 12 distinct classes mod 36')
h = subprocess.run(['python3', '-I', f'{PF}/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True, env=env).stdout
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n = subprocess.run(['python3', '-I', f'{PF}/reposync411/scripts/namescan411.py', f'{PF}/coweight12_422/build422.md'], capture_output=True, text=True, env=env).stdout
ck('NAME SCAN CLEAN' in n, 'namescan411 on build422.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
