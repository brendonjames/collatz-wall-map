# Build 414: brute-force check of lca414.c. Enumerates every leaf pair to depth M <= 10, finds the last common ancestor explicitly,
# and compares exact pair mass / colliding mass per split age with the engine output.
import sys,subprocess
def step(Mc,y):
    if Mc=='B32': return (9*y+5)//8 if y%8==3 else (9*y+9)//8
    if Mc=='B32P': return (9*y+5)//8 if y%8==3 else (9*y-7)//8
    return (25*y+5)//8 if y%8==3 else (25*y+1)//8
P={'B32':9,'B32P':9,'B52':25}
def leaves(Mc,M):
    out=[]
    def rec(d,S,z,path):
        if d==M: out.append((path,S,z)); return
        c=(3-z)%4
        for q in (0,1):
            t=c+4*q; rec(d+1,S+bin(t).count('1'),step(Mc,z+t*P[Mc]**d),path+(q,))
    rec(0,0,0,()); return out
import sys
BIN = sys.argv[1] if len(sys.argv) > 1 else "/tmp/k414/lca414"
for Mc in P:
  for M in range(1,11):
    L=leaves(Mc,M); tot=[0]*(M+1); col=[0]*(M+1)
    for a in range(len(L)):
        for b in range(a+1,len(L)):
            pa,Sa,za=L[a]; pb,Sb,zb=L[b]
            l=next(i for i in range(M) if pa[i]!=pb[i]); j=M-l
            w=2**(3*M-Sa)*2**(3*M-Sb); tot[j]+=w; col[j]+=w*((za-zb)%32==0)
    subprocess.run([BIN,Mc,str(M),'/tmp/k414/t.txt'])
    g={}
    for line in open('/tmp/k414/t.txt'):
        p=line.split()
        if p[0]=='J': g[int(p[1])]=(int(p[2],16),int(p[3],16))
    assert all(g[j]==(tot[j],col[j]) for j in range(1,M+1)),(Mc,M)
  print(Mc,'brute ok M<=10')
