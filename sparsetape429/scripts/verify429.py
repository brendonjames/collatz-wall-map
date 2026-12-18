import sys, subprocess, os, re
sys.dont_write_bytecode = True
PF='/mnt/project-files'; B=f'{PF}/sparsetape429'; R=f'{B}/raw'; S=f'{B}/scripts'
env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res=[]
def ck(ok,m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a,capture_output=True,text=True,env=env).stdout
for src,exe in (('cosetmin429.c','/tmp/cm429'),('e2dfs429.c','/tmp/e2dfs'),('solve429.c','/tmp/solve429')):
    if not os.path.exists(exe): subprocess.run(['gcc','-O2',f'{S}/{src}','-o',exe])
P0=open(f'{R}/P0.txt').read()
ck('mismatches 0' in P0 and 'bound violations 0' in P0, 'P0: walk = 2-adic tape (97,092 pairs); floor holds for all odd D <= 131073')
ck('(131071, 17, 1, 1)]' in P0 and 'all of the form 2^k-1, coset of 1: True' in P0, 'P0: equality exactly at 2^k-1, k=2..17')
live=[tuple(map(int,l.split())) for l in run(['/tmp/cm429','9001']).split('\n') if l]
first=next(r for r in live if r[2]/r[1]<0.0783); below=min(r[2]/r[1] for r in live if r[0]<8191)
ck(first[0]==8191 and abs(below-1/12)<1e-12, f'P0 live: first D with rho<0.0783 is {first[0]}; thinnest below 8191 = {below:.5f}')
E1=open(f'{R}/E1g_pairs.txt').read()
ck('rho<1/5): 429; with rho<0.0783: 16' in E1, 'E1: 429 thin pairs, 16 under 0.0783')
o=1
while pow(3,o,8191)!=1: o+=1
ck((2**114-3**70)%8191==0 and o==910 and pow(3,70,8191)==pow(2,10,8191), 'E1 live: 8191 | 2^114-3^70; period of 3 mod 8191 = 910; 3^70 = 2^10')
fam=open(f'{R}/E1f_family.txt').read()
ck('NOT already found by the period<=1000 sieve: []' in fam, 'E1: family/prime sweep finds 0 extra thin pairs')
ck('blocks with expected>=1: 4' in open(f'{R}/E1h_hard229.txt').read() and "NOT already exact-thin: []" in open(f'{R}/E1h_hard229.txt').read(), 'E1: hard blocks touch no non-thin pair with expected >= 1')
sv=open(f'{R}/E2d_survivors.txt').read()
ck(sv.count('DEAD (PROVED)')==13 and 'Kb<=250 (HEURISTIC): 1.42e-11' in sv, 'E1/E2: 13 rail pairs killed by ceiling; expected saddle-beaters 1.42e-11')
f3618=open(f'{R}/E2_F_36_18.txt').read()
ck('sparse=3 ' in f3618 and f3618.count('Dp=63973 ones=7 period=36')==3, 'E2: (36,18) exactly 3 words on a 7/36 tape')
w=run(['python3','-I',f'{S}/c2_429.py','HSHHLHLLHSLHlllHSS'])
ck('reduced denom 63973 tape ones/period 7/36' in w, 'E2 live: yield-1 word -> 118450/63973, 7/36')
l2712=run(['/tmp/e2dfs','F','27','12','261617']).strip().split('\n')[-1]
ck(l2712 in open(f'{R}/E2_F_27_12.txt').read() and 'min_rho_candidates=0.222222' in l2712, 'E2 live: (27,12) filter rerun identical (2/9)')
t85=run(['/tmp/e2dfs','T','8','5']); t2717=run(['/tmp/e2dfs','T','27','17'])
ck('words=12 ' in t85 and 'min_rho=0.500000' in t85 and 'words=38400 ' in t2717 and 'min_rho=0.493497' in t2717, 'C1 live: 390 censuses (8,5) and (27,17) reproduced')
ck('INTEGER SSSSSSSSSSSS C=0' in open(f'{R}/E2_T_24_12.txt').read() and open(f'{R}/E2_T_30_18.txt').read().count('INTEGER')==2, 'C3: integer-point loops flagged')
bp=open(f'{R}/E2_B5_parking.txt').read()
ck('K= 7 depth=128 long= 99 37-laps= 15 share37=0.469' in bp and 'K=12 depth=278 long=211 37-laps=  0' in bp and 'K=13 depth=302 long=229 37-laps=  0' in bp, 'E2: B5 parking share 0.469 at K=7, 0 at K=12,13')
h=run(['python3','-I',f'{PF}/harness294/blindspot_harness.py','--selftest'])
ck('SELFTEST PASSED' in h, 'harness294 selftest')
n=run(['python3','-I',f'{PF}/reposync411/scripts/namescan411.py',f'{B}/build429.md'])
ck('NAME SCAN CLEAN' in n, 'namescan411 on build429.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
