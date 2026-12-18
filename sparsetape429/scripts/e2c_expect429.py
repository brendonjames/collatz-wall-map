"""HEURISTIC: for each pair with a rho<0.0783 divisor, expected number of words whose
periodic point has its reduced denominator inside the sparse part G (C = 0 mod D/G),
treating C_W mod D/G as uniform: E = #words * G / D.  Also the mechanism mod 8191."""
import sys, math, pickle
sys.dont_write_bytecode=True
best,sG,sp=pickle.load(open('/tmp/e1g.pkl','rb'))
def nw(Kb,U):
    t=0
    for l in range(0,U//2+1):
        s=U-2*l; h=Kb-2*s-3*l
        if s<0 or h<0: continue
        t+=math.factorial(h+s+l)//(math.factorial(h)*math.factorial(s)*math.factorial(l))*2**l
    return t
o=1
while pow(3,o,8191)!=1: o+=1
sub=[U for U in range(1,200) if pow(3,U,8191) in {pow(2,i,8191) for i in range(13)}]
print(f"mod 8191: ord(3)={o}; 3^U lands in <2> exactly for U = {sub[:4]}... ; 3^70 = 2^{[i for i in range(13) if pow(2,i,8191)==pow(3,70,8191)][0]}")
tot=0
for P in sorted(P for P in best if best[P][0]<0.0783):
    G=max(sG[P]); D=2**P[0]-3**P[1]; W=nw(*P); E=W*G/D; tot+=E
    print(f"{P} rho={best[P][0]} sparseG={G} words=2^{math.log2(W):.1f} D=2^{math.log2(D):.1f} expected landings={E:.3g}")
print(f"total expected landings over the 16 pairs: {tot:.3g}")
# all 429 sparse(<1/5) pairs
tot2=0; big=[]
for P in sp:
    G=1
    for g in sG[P]: G=math.lcm(G,g)
    D=2**P[0]-3**P[1]; E=nw(*P)*G/D; tot2+=E; big.append((E,P))
big.sort(reverse=True)
print(f"all 429 sparse pairs: total expected landings (upper, lcm of sparse G) {tot2:.3g}; top: {[(round(e,2),p) for e,p in big[:8]]}")
