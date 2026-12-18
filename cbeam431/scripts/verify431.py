import sys, subprocess, os
sys.dont_write_bytecode=True
PF='/mnt/project-files'; B=f'{PF}/cbeam431'; R=f'{B}/raw'; S=f'{B}/scripts'
env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='4'); res=[]
def ck(ok,m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a,capture_output=True,text=True,env=env).stdout
if not os.path.exists('/tmp/cb431'): subprocess.run(['gcc','-O3','-march=native','-fopenmp',f'{S}/cbeam431.c','-o','/tmp/cb431','-lm'])
def lev(f): return {l.split()[1]:(l.split()[3],l[l.index('bits'):].strip()) for l in open(f) if l.startswith('K ')}
for W,ref in ((256,'lin_one256h.txt'),(1024,'lin_one1024h.txt')):
    a=lev(f'{R}/rep{W}.txt'); b=lev(f'{PF}/lineage408/raw/{ref}')
    ck(len(a)==146 and all(a[k]==b.get(k) for k in a), f'C1: replica W={W}: {sum(1 for k in a if a[k]==b.get(k))}/146 levels identical to 408')
run(['/tmp/cb431','beam','256','60','250','5.3','0','0','0','/tmp/live431.txt','27','71'])
a=lev('/tmp/live431.txt'); b=lev(f'{R}/rep256.txt')
ck(all(a[k]==b[k] for k in a) and len(a)==56, 'C1 live: W=256 rerun to K=60 identical')
fit=open(f'{R}/P0_fit.txt').read()
ck('children 12045' in fit and 'Hpeak:5.322' in fit and 'L1+Hmean                     within-stem R2 = 0.8172' in fit, 'P0: 12,045 children; 5.322 reproduced; Hmean R2 0.8172')
t=open(f'{R}/E1_table.txt').read()
ck('W32768 h | 23203 | 161.031' in t and 'W16384 h | 23051' in t and 'W1024 Hmean | 21891' in t, 'E1: L(150) 23,203 @W32768 (slope 161.0); Hmean steers worse at W1024')
v=open(f'{R}/VERIFY_BEST_floors431.txt').read()
ck(v.strip().endswith('ALL OK') and v.count('\nK ')+v.startswith('K ')==127, 'E2: verify345 ALL OK on 127 new floors')
h=run(['python3','-I',f'{PF}/harness294/blindspot_harness.py','--selftest']); ck('SELFTEST PASSED' in h,'harness294 selftest')
n=run(['python3','-I',f'{PF}/reposync411/scripts/namescan411.py',f'{B}/build431.md']); ck('NAME SCAN CLEAN' in n,'namescan411 on build431.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
