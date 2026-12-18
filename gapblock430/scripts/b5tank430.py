"""P0: B5 tank parity.  Map on odd z: z = 4a+r (r in {1,3}) -> 5a + r + 1.
Claims: (i) phi(z) = -4 - z commutes with the map and preserves 'odd';
(ii) for m in [1,4^B) legal B steps, m' = 4^B - 4 - m pairs tanks of opposite parity,
     T^B(m') = 5^B - 4 - T^B(m);
(iii) the exceptional pair {4^B-3, 4^B-1} (constant tapes 1..1 and 3..3, shadows of the
     fixed points -3 and -1) has tanks 5^B-3 and 5^B-1, both even;
=> N_{B+1}(4^B) = (2^B - 2)/2 = 2^(B-1) - 1.  Brute force B <= 10, transducer-free."""
import sys
sys.dont_write_bytecode=True
def T(z): a,r=divmod(z,4); return 5*a+r+1 if r in (1,3) else None
ok=True
for z in range(-4001,4001,2):           # (i) commutation on odd integers
    if T(-4-z)!=-4-T(z): ok=False
print("(i) T(-4-z) = -4-T(z) for all odd |z|<=4001:",ok)
print("    fixed points: T(-1) =",T(-1)," T(-3) =",T(-3))
for B in range(1,11):
    leg={}
    for m in range(1,4**B+1):
        z=m; tape=[]
        for _ in range(B):
            if z%4 not in (1,3): z=None;break
            tape.append(z%4); z=T(z)
        if z is not None: leg[m]=(z,''.join(map(str,tape)))
    odd=sum(1 for z,_ in leg.values() if z%2)
    pair_ok=all(leg.get(4**B-4-m) and leg[4**B-4-m][0]==5**B-4-leg[m][0] for m in leg if m<=4**B-5)
    ex=(leg[4**B-3],leg[4**B-1])
    print(f"B={B}: legal {len(leg)} = 2^B {len(leg)==2**B}; odd tanks {odd} = 2^(B-1)-1 {odd==2**(B-1)-1}; pairing exact {pair_ok}; exceptional: m=4^B-3 tape {ex[0][1][:12]} tank {ex[0][0]} (=5^B-3 {ex[0][0]==5**B-3}), m=4^B-1 tape {ex[1][1][:12]} tank {ex[1][0]} (=5^B-1 {ex[1][0]==5**B-1})")
