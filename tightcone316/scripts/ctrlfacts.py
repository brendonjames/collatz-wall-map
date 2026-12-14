import mpmath as mp
from fractions import Fraction as F
mp.mp.dps=30
# rebuild the B_{5,2} cycle through 5 under Build 303's letters
def B52(y):
    if y%2==0: return y//2,'H'
    if y%4==1: return (5*y+3)//4,'S'
    if y%8==3: return (25*y+5)//8,'L'
    return (25*y+1)//8,'l'
y=5; cyc=[]; word=''
while True:
    cyc.append(y); y,c=B52(y); word+=c
    if y==5: break
U=word.count('S')+2*(word.count('L')+word.count('l')); K=word.count('H')+2*word.count('S')+3*(word.count('L')+word.count('l'))
print('B52 cycle through 5: length',len(cyc),'max',max(cyc),'U',U,'K',K)
print('  pure lap sum log2(5^U/2^K) =',mp.nstr(U*mp.log(5,2)-K,12))
for ly in (6,32):
    Y=mp.mpf(2)**ly; r={'H':mp.mpf(1)/2,'S':(5*Y+3)/(4*Y),'L':(25*Y+5)/(8*Y),'l':(25*Y+1)/(8*Y)}
    s=sum(mp.log(r[c],2) for c in word)
    print(f'  perturbed lap sum at Y0=2^{ly}: {mp.nstr(s,12)}  (true lap sum = 0 exactly; all cycle values < 2^21 < 2^32)')
for g in (-5,-9):
    print(f'ghost {g}: weight of {g} mod 2^64 =',bin(g % 2**64).count('1'),'-> infinite 2-adic weight, never in a weight-capped tree')
for n,d in ((76,5),(251,13)):
    # 2-adic expansion of -n/d style rational ghosts: weight of first 64 bits
    v=(-n*pow(d,-1,2**64))%2**64 if False else (F(n,d))
    x=(n*pow(d,-1,2**64))%2**64
    print(f'rational {n}/{d}: 2-adic image mod 2^64 has weight',bin(x).count('1'),'(periodic expansion, infinite weight unless it is a nonneg integer)')
