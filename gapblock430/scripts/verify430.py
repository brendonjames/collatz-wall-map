import sys, subprocess, os, json
sys.dont_write_bytecode=True
PF='/mnt/project-files'; B=f'{PF}/gapblock430'; R=f'{B}/raw'; S=f'{B}/scripts'
env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res=[]
def ck(ok,m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a,capture_output=True,text=True,env=env).stdout
if not os.path.exists('/tmp/gap430'): subprocess.run(['gcc','-O2',f'{S}/gapdfs430.c','-o','/tmp/gap430'])
p0=run(['python3','-I',f'{S}/b5tank430.py'])
ck(p0.count('odd tanks')==10 and 'False' not in p0, 'P0 live: B5 law, pairing, exceptional tanks exact for B=1..10; mirror commutes')
ok=[]
for l in open(f'{PF}/discrepancy383/raw/relay5.txt'):
    p=l.split()
    if p and p[0]=='H':
        b=int(p[1]); h={int(x.split(':')[0]):int(x.split(':')[1]) for x in p[4:]}
        ok.append(sum(v for r,v in h.items() if r>=1)==2**(b-1)-1 and sum(h.values())==2**b)
ck(len(ok)==21 and all(ok), 'C2: 383 relay data B=10..30 obey 2^(B-1)-1')
c=run(['/tmp/gap430','40']); z=[int(l.split()[1]) for l in c.split('\n') if l.startswith('J ') and l.split()[2]=='0']
ck(z==[1,12,15], f'E1 live (C int128 tree, depth 40): zero-count gaps {z}')
w=run(['python3','-I',f'{S}/gapset430.py','400','0']); fw=eval(w.split('forbidden Delta <= 400 :')[1].split('\n')[0])
lw=run(['python3','-I',f'{S}/gapset2_430.py','400']); fl=eval(lw.split('forbidden:')[1].split('\n')[0])
ck(fw==fl and fw[:6]==[1,12,15,49,52,66], 'E1 live: word tree == live-window machine to 400')
t3=open(f'{R}/E1_gapset_3000.txt').read(); f3=eval(t3.split('forbidden:')[1].split('\n')[0])
dt=open(f'{R}/E1_detours.txt').read(); fd=eval(dt.split('\n')[0].split(':',1)[1])
ck(len(f3)==136 and fd==[x for x in f3 if x<1199] and 'max lifetime 17' in dt, 'E1: 136 forbidden <=3000; detour method agrees <1199; lifetime <= 17')
from fractions import Fraction as F
r=F(3,2); g=[]
for i in range(3001): e=1 if r>=1 else 0; g.append(e); r=F(3,2)*(r-e)
ck(all(g[j-1]==1 for j in f3), 'E1: every forbidden gap sits on a 1 of the greedy word')
cert=open(f'{R}/E1_tree16_certificate.txt').read().split('\n')
ck(not any(l.startswith('12 CROSS') or l.startswith('15 CROSS') for l in cert) and len([l for l in cert if l])==84, 'E1: depth-16 certificate (84 nodes) has no crossing at 12 or 15')
gl=open(f'{R}/E2_gaplaw_52.txt').read()
ck('times (4/3)^N = 1.55104518' in gl and 'n=50: E[(3/4)^Delta | T_cell=n] = 0.27123529' in gl and '~ 0.420700' in gl, 'E2: c_open 1.55104518; E[(3/4)^Delta]=0.271235; c* 0.42070')
ck(abs(0.420700/1.55104518-0.27123529)<2e-5, 'E2: c*/c_open matches E[(3/4)^Delta] to 2e-5')
h=run(['python3','-I',f'{PF}/harness294/blindspot_harness.py','--selftest']); ck('SELFTEST PASSED' in h,'harness294 selftest')
n=run(['python3','-I',f'{PF}/reposync411/scripts/namescan411.py',f'{B}/build430.md']); ck('NAME SCAN CLEAN' in n,'namescan411 on build430.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
