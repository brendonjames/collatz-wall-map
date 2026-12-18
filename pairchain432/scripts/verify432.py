import sys, subprocess, os, json
sys.dont_write_bytecode=True
PF='/mnt/project-files'; B=f'{PF}/pairchain432'; R=f'{B}/raw'; S=f'{B}/scripts'
env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'); res=[]
def ck(ok,m): res.append(bool(ok)); print(f'[{"PASS" if ok else "FAIL"}] {m}')
def run(a): return subprocess.run(a,capture_output=True,text=True,env=env).stdout
p0=run(['python3','-I',f'{S}/p0_432.py'])
ck('s_flip = (1-b)/lambda = 584/729' in p0 and 's_flip = (1-b)/lambda = 84/125' in p0, 'P0 live: s_flip 584/729 (B32), 84/125 (B5)')
ck('sisters  7/36, 7/36: signs by age 1..15: -------++++----   first positive age = 8' in p0 and 'sisters   2/5,  2/5: signs by age 1..4: 0++-' in p0, 'P0 live: flip ages 8 (B32 7/36 pair) and 2 (B5 2/5 pair, 0++- as 409)')
an=run(['python3','-I',f'{S}/ana432.py'])
ck('1 + neighbour = 0.9071' in an and '1 + neighbour = 0.9448' in an, 'E1: kernel factor 0.9071 / 0.9448')
ck('1 + neighbour = 0.9044' in an and '1 + neighbour = 0.9417' in an, 'C3: discrete neighbour estimator 0.9044 / 0.9417 (409: 0.905 / 0.941)')
ck('log-log slope -0.503' in an and 'log-log slope -0.570' in an, 'E2: far-pair block sd slopes -0.503 / -0.570')
J=json.load(open(f'{R}/E_B32_454000.json')); K=json.load(open(f'{R}/E_B5_108252.json'))
ck(J['acc']['snaps']>=1000 and K['acc']['snaps']>=1000, f"E2: {int(J['acc']['snaps'])} and {int(K['acc']['snaps'])} real snapshots")
ck(abs(J['fresh_top'][0][0]-5/64)<1e-6 and abs(K['fresh_top'][0][0]-3/16)<1e-6, 'C4: fresh-daughter law led by 5/64 (B32) and 3/16 (B5)')
h=run(['python3','-I',f'{PF}/harness294/blindspot_harness.py','--selftest']); ck('SELFTEST PASSED' in h,'harness294 selftest')
n=run(['python3','-I',f'{PF}/reposync411/scripts/namescan411.py',f'{B}/build432.md']); ck('NAME SCAN CLEAN' in n,'namescan411 on build432.md')
print(f'\n{sum(res)}/{len(res)} checks passed'); sys.exit(0 if all(res) else 1)
