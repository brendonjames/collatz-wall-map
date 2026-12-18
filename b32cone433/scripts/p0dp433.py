"""P0: B_{3,2} pure-cone survival DP to T = 600 returns.  Letters (returns) with their input-bit weights 2^-Kb:
H 1/2 (Kb 1, U 0), S 1/4 (Kb 2, U 1), L and l 1/8 each (Kb 3, U 2).  Cone: alive while 3^U >= 2^Kb, i.e. Kb <= FL[U],
FL[U] = bitlength(3^U) - 1 exact.  P_T = total weight of words alive after T returns (= probability a random seed's first T
returns stay in the cone).  Also the unweighted word count N_T (exact big integers to T = 200).
Reports ratios P_{T+1}/P_T against rho = min_theta E[2^(theta*step)] = 0.5106658211 (381), and the constant C = P_T / rho^T."""
import sys, numpy as np, math
sys.dont_write_bytecode=True
TM=600; UMAX=2*TM+3; KMAX=3*TM+4
FL=np.array([(3**u).bit_length()-1 for u in range(UMAX)],dtype=np.int64)
P=np.zeros((UMAX,KMAX)); P[0,0]=1.0
Kidx=np.arange(KMAX)[None,:]; alive=(Kidx<=FL[:,None])
rows=[]
for t in range(1,TM+1):
    Q=np.zeros_like(P)
    Q[:,1:]+=0.5*P[:,:-1]; Q[1:,2:]+=0.25*P[:-1,:-2]; Q[2:,3:]+=0.25*P[:-2,:-3]
    Q*=alive; s=Q.sum(); rows.append(s); P=Q/ s   # renormalise; keep the log-mass
lm=np.cumsum(np.log(rows))
rho=0.5106658211
# exact unweighted counts N_T for small T (integers): letters H,S,L,l (4 letters)
from collections import defaultdict
D={(0,0):1}; NT=[]
FLi=[(3**u).bit_length()-1 for u in range(410)]
for t in range(1,201):
    E=defaultdict(int)
    for (u,k),c in D.items():
        for du,dk,m in ((0,1,1),(1,2,1),(2,3,2)):
            u2,k2=u+du,k+dk
            if k2<=FLi[u2]: E[(u2,k2)]+=c*m
    D=E; NT.append(sum(D.values()))
print("T | P_T | P_T/P_(T-1) | P_T / rho^T")
for t in (1,2,3,5,10,20,50,100,200,300,400,500,600):
    PT=math.exp(lm[t-1]); r=rows[t-1]
    print(f"{t} | {PT:.6e} | {r:.9f} | {math.exp(lm[t-1]-t*math.log(rho)):.6f}")
print(f"geometric-mean ratio over T = 300..600: {math.exp((lm[599]-lm[299])/300):.10f}   (rho = {rho})")
print(f"unweighted word counts N_T (exact): N_1..N_10 = {NT[:10]}; N_200 has {len(str(NT[199]))} digits; N_200/N_199 = {NT[199]/NT[198]:.6f}")
# prefactor: P_T ~ C T^(-alpha) rho^T  (fit over T = 100..600, oscillation-averaged by least squares)
ts=np.arange(100,601); y=np.array([lm[t-1]-t*math.log(rho) for t in ts])
A=np.vstack([np.ones_like(ts,dtype=float),-np.log(ts)]).T; c,*_=np.linalg.lstsq(A,y,rcond=None)
print(f"fit P_T = C T^(-alpha) rho^T over T=100..600: alpha = {c[1]:.4f} (barrier survival of a driftless walk: 3/2), C = {math.exp(c[0]):.4f}")
ts2=np.arange(300,601); y2=np.array([lm[t-1]-t*math.log(rho) for t in ts2]); A2=np.vstack([np.ones_like(ts2,dtype=float),-np.log(ts2)]).T
c2,*_=np.linalg.lstsq(A2,y2,rcond=None); print(f"   same fit over T=300..600: alpha = {c2[1]:.4f}")
# free-rate fit: log P_T = a + T log r - 1.5 log T
y3=np.array([lm[t-1]+1.5*math.log(t) for t in ts]); A3=np.vstack([np.ones_like(ts,dtype=float),ts]).T; c3,*_=np.linalg.lstsq(A3,y3,rcond=None)
print(f"   free-rate fit with T^(-3/2) prefactor over T=100..600: rate = {math.exp(c3[1]):.8f} (rho = {rho})")
