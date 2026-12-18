"""Exact achievable-gap set to depth JMAX with big integers (same tree as gapdfs430.c).
Prints, for each j, the words e (length j) whose first window crossing is at j while
tau_0 can still exceed 3/2; and the alive frontier size per depth."""
import sys
sys.dont_write_bytecode=True
JMAX=int(sys.argv[1]); SHOW=int(sys.argv[2]) if len(sys.argv)>2 else 30
hits={}; front=[((),0)]; alive=[]
for i in range(JMAX):
    nf=[]
    for w,A in front:
        for b in (0,1):
            A2=3*A+(b<<i); j=i+1; w2=w+(b,)
            if not (2*A2+(1<<(j+1))>3**j): continue
            cross=False
            if b:
                I=0
                for u in range(i,-1,-1):
                    I=(3**(i-u) if w2[u] else 0)+2*I
                    if 2*I>=3**(i-u+1): cross=True;break
            if cross: hits.setdefault(j,[]).append(''.join(map(str,w2)))
            else: nf.append((w2,A2))
    front=nf; alive.append(len(front))
forb=[j for j in range(1,JMAX+1) if j not in hits]
print("forbidden Delta <=",JMAX,":",forb)
print("alive frontier sizes:",alive[:60],"... max",max(alive))
for j in sorted(hits):
    if j<=SHOW: print(j,len(hits[j]),hits[j])
print("counts:",[(j,len(hits.get(j,[]))) for j in range(1,JMAX+1)])
