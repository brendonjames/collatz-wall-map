# Build 379: E1 summary numbers (expected vs found integer necklaces, near-miss structure)
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
from check379 import parse, word, NU
from e1an379_lib import P
m=int(sys.argv[1]); files=sys.argv[2:]
st={}; ints=[]; NZ={}
for fn in files:
    a,b=parse(fn); st.update(a); ints+=b; NZ.update(parse.nz)
Ls=sorted({k[0] for k in st})
for side in 'PN':
    E=0; found=0; Eb={}
    for L in Ls:
        if L<3: continue
        e=sum(P(L,U)/abs(2**L-m**U) for U in range(1,L+1) if (2**L>m**U)==(side=='P'))
        E+=e
    found=sum(1 for (L,s,b,U,N,D) in ints if s==side and L>=3)
    print(f"{m}x+1 side {side}: L=3..{Ls[-1]}: expected integer necklaces (coin-flip model) {E:.3f}, found {found}, chance of <= found if independent: "
          f"{sum(math.exp(-E)*E**k/math.factorial(k) for k in range(found+1)):.3f}")
    ones=0; tot=0; near1=0
    for L in Ls:
        z=NZ.get((L,side))
        if not z or z[0]=='-': continue
        tot+=1; ones+= (z[0]=='1')
        near1 += (int(z[2])==0 or (int(z[2])==1 and int(z[0])*2<int(z[1])))
    mins=[int(st[(L,side)][2]) for L in Ls if st[(L,side)][2]!='-']
    print(f"   nonzero-integer closest approach: numerator exactly 1 (the floor 1/|D|) at {ones} of {tot} lengths; "
          f"approach is to the integer 1 (|x| just below/above 1) at {near1} of {tot}")
    print(f"   min D_red>1 per L, L>=20: {[int(st[(L,side)][2]) for L in Ls if L>=20 and st[(L,side)][2]!='-']}")
