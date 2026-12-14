import sympy, math, time
from sympy import factorint, divisors
M=7776
t=time.time()
# every prime with ord_p(2) | M divides 2^M - 1: factor 2^d-1 over d | M via cyclotomic pieces is heavy; instead search p up to 1e8 sieve-free test
# primes p with 2^M = 1 mod p and 3^M = 1 mod p, p < LIM
import numpy as np
LIM=10**8
sieve=np.ones(LIM//2,dtype=bool); sieve[0]=False
for k in range(3,int(LIM**0.5)+1,2):
    if sieve[k//2]: sieve[k*k//2::k]=False
ps=2*np.nonzero(sieve)[0]+1
print(len(ps),'odd primes <',LIM, round(time.time()-t,1),'s')
both=[];only2=[];only3=[]
for p in ps.tolist():
    if p in (3,): continue
    a=pow(2,M,p)==1; b=pow(3,M,p)==1
    if a and b: both.append(p)
    elif a: only2.append(p)
    elif b: only3.append(p)
from sympy.ntheory import n_order
print('both clocks | 7776:', [(p,n_order(2,p),n_order(3,p)) for p in both])
print('2-clock | 7776 only:', [(p,n_order(2,p),n_order(3,p)) for p in only2][:60], len(only2))
print('3-clock | 7776 only:', len(only3), [(p,n_order(2,p),n_order(3,p)) for p in only3][:40])
lp=sum(math.log10(p) for p in both); print('log10 prod(both) = %.2f ; log10 7776^6 = %.2f'%(lp, 6*math.log10(7776)))
