# Build 379 E2: expected integer necklaces on the best slice of each length, out to L = 400 (exact big integers)
# per-slice expectation = (necklaces of weight U)/|2^L - m^U| ; decomposed as entropy deficit x polynomial factor x closeness
import math
from math import comb
def H(p): return -p*math.log2(p)-(1-p)*math.log2(1-p)
for m in (3,5):
    th=math.log(2)/math.log(m); dH=H(th)-1
    print(f"{m}x+1: zero-drift weight U/L = {th:.5f}, entropy deficit H-1 = {dH:.5f} bits per letter")
    rec=[]; best=None
    for L in range(2,401):
        U=round(L*th)
        cands=[u for u in (U-1,U,U+1) if 0<u<L]
        u=min(cands,key=lambda u:abs(2**L-m**u)); D=2**L-m**u
        e=comb(L,u)/L/abs(D)
        if best is None or abs(D)/2**L < best:
            best=abs(D)/2**L; rec.append((L,u,D,e))
    print("  record-close slices (|D|/2^L smaller than every shorter length):")
    for (L,u,D,e) in rec:
        delta=abs(D)/2**L
        print(f"   L={L:3d} U={u:3d} |D|/2^L={delta:.3e} sign={'+' if D>0 else '-'} expected hits per slice={e:.3e}  log2(e)={math.log2(e):8.2f}  entropy part {dH*L:8.2f}")
    # long-run slope over all L of the best slice expectation
    xs=[];ys=[]
    for L in range(40,401):
        U=round(L*th); u=min([v for v in (U-1,U,U+1) if 0<v<L],key=lambda v:abs(2**L-m**v)); D=2**L-m**u
        e=comb(L,u)/L/abs(D); xs.append(L); ys.append(math.log2(e)+1.5*math.log2(L)+math.log2(abs(D)/2**L))
    n=len(xs);mx=sum(xs)/n;my=sum(ys)/n
    b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    print(f"  slope of log2(expected) after removing L^(-3/2) and the closeness factor, L=40..400: {b:.5f} (entropy deficit {dH:.5f})\n")
