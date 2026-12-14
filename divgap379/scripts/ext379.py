# Build 379 E1.5: summary of the extension lengths (same scanner, one length per file), witnesses re-derived exactly
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
from check379 import parse, word, NU
from fractions import Fraction as F
print("| ring | L | side | necklaces | integer | min D_red > 1 (count) | witness x₀ | max gcd | closest |x_k| to a nonzero integer |")
print("|---|---|---|---|---|---|---|---|---|")
for fn in sys.argv[1:]:
    m=int(os.path.basename(fn)[3])
    st,ints=parse(fn); nz=parse.nz
    assert not ints, ints
    for (L,side),f in sorted(st.items()):
        b=int(f[4]); w=word(b,L); N,U=NU(w,m); x=F(N,2**L-m**U); assert x.denominator==int(f[2])
        z=nz[(L,side)]
        print(f"| {m}x+1 | {L} | {side} | {int(f[0]):,} | {f[1]} | {f[2]} ({f[3]}) | {x} | {int(f[6]):,} | {z[0]}/{int(z[1]):,} |")
