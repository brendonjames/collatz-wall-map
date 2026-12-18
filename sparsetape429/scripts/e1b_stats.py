import sys, math, collections
sys.dont_write_bytecode=True
H=collections.defaultdict(dict)
for l in open(sys.argv[1]):
    if l[0]=='#': continue
    Kb,U,n,G=map(int,l.split()); H[(Kb,U)][n]=G
new=[]
for P,d in H.items():
    for n,G in d.items():
        L=1
        for e in d:
            if e<n and n%e==0: L=L*d[e]//math.gcd(L,d[e])
        if G!=L: new.append((P[0],P[1],n,G,L))
print(len(H),"pairs with any hit;",len(new),"primitive (n,G) rows")
c=collections.Counter()
for r in new:
    n,G=r[2],r[3]; M=((1<<n)-1)//G
    c[(min(G, n*M)>10**7, n<=64)]+=1
print(c)
import pickle; pickle.dump(new,open('/tmp/e1new.pkl','wb'))
big=[r for r in new if min(r[3], r[2]*(((1<<r[2])-1)//r[3]))>10**7]
print(sorted(big,key=lambda r:r[2])[:10])
