import sys, math
sys.path.insert(0,'/mnt/project-files/pastfuture385/scripts')
from pastfuture385 import past
bad=0; worst=(0,0)
for x in range(1,10**6+1):
    p=len(past(x)[0])
    # exact: (3/2)^(p-1) <= x  <=>  3^(p-1) <= x 2^(p-1)
    if p>=1 and 3**(p-1) > x*2**(p-1): bad+=1
    r=p-math.log(x,1.5)
    if r>worst[0]: worst=(r,x)
print("P(x0) <= log_{3/2}(x0)+1 violations:",bad,"; max P - log_{3/2} x:",worst)
