"""E1/E2 analysis: L(150), least-squares slope of L on K over K=50..150 (408's convention), slopes over
sub-ranges (50..100, 100..150) to see bending, and new floors vs 408's certified BEST_floors408."""
import sys, numpy as np, ast, glob, os
sys.dont_write_bytecode=True
R='/mnt/project-files/cbeam431/raw'
def load(f): return {int(l.split()[1]):(int(l.split()[3]),l) for l in open(f) if l.startswith('K ')}
def slope(L,a,b):
    ks=[k for k in range(a,b+1) if k in L]; return np.polyfit(ks,[L[k][0] for k in ks],1)[0] if len(ks)>5 else float('nan')
best408={}
for l in open('/mnt/project-files/lineage408/raw/BEST_floors408.txt'):
    if l.startswith('K '): best408[int(l.split()[1])]=int(l.split()[3])
runs=[('rep256 (408 replica)','rep256.txt'),('rep1024 (408 replica)','rep1024.txt'),('W64 h','E1_W64_h.txt'),('W1024 Hmean','E1_W1024_m.txt'),('W1024 Hmean+A10','E1_W1024_ma.txt'),('W1024 Hpeak+Hmean','E1_W1024_pm.txt'),('W4096 h','E1_W4096_h.txt'),('W16384 plain','E1_W16384_plain.txt'),('W16384 Hmean','E1_W16384_m.txt'),('W16384 h','E1_W16384_h.txt'),('W32768 h','E1_W32768_h.txt')]
env={}
print("run | L(150) | slope 50..150 | slope 50..100 | slope 100..150 | steps")
for nm,f in runs:
    if not os.path.exists(f'{R}/{f}'): continue
    L=load(f'{R}/{f}')
    for k,(v,l) in L.items():
        if k not in env or v>env[k][0]: env[k]=(v,l,nm)
    st=L[max(L)][1].split('steps')[1].split()[0] if L else '-'
    print(f"{nm} | {L.get(150,(None,))[0]} | {slope(L,50,150):.3f} | {slope(L,50,100):.3f} | {slope(L,100,150):.3f} | {st}")
new=[(k,env[k][0],best408.get(k)) for k in sorted(env) if best408.get(k) is not None and env[k][0]>best408[k]]
print(f"levels where the envelope beats 408's certified best: {len(new)} (K {new[0][0]}..{new[-1][0]})" if new else "none")
for k in (18,21,50,100,120,150):
    if k in env: print(f"  K={k}: {env[k][0]} (408 best {best408.get(k)}) from {env[k][2]}")
with open(f'{R}/BEST_floors431.txt','w') as fo:
    for k in sorted(env):
        if best408.get(k) is None or env[k][0]>best408[k]: fo.write(env[k][1])
print("wrote BEST_floors431.txt with", sum(1 for k in env if best408.get(k) is None or env[k][0]>best408[k]), "levels")
