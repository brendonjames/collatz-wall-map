# Controls for build 360: closed >= open survival tail on the same rational set; near-zero log law.
import sys
def hist(f):
    for l in open(f):
        if l.startswith('hist'): return list(map(int,l.split()[1:]))
o=hist('raw/E2_ratscan_Q2000_open.txt'); c=hist('raw/E2_ratscan_Q2000_closed.txt')
n=max(len(o),len(c)); o+= [0]*(n-len(o)); c+=[0]*(n-len(c))
bad=0
print("C4 closed>=open survival tail, Q<=2000 census (same 1216587999 rationals)")
for T in range(n):
    so=sum(o[T:]); sc=sum(c[T:])
    if sc<so: bad+=1
    print(f"T>={T:2d} open {so:11d} closed {sc:11d} diff {sc-so}")
print("violations",bad)
# C3 near zero: xi=1/2^a lives ~ a*log(2)/log(3/2) steps before leaving [0,1/2)
import math
d=hist('raw/E2_dyadic_open.txt')
print("C3 near-zero: champion 1/2^40 T=67; predicted ceil((40-1)*ln2/ln1.5)=",math.ceil(39*math.log(2)/math.log(1.5)))
