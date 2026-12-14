import sys, importlib.util
spec2 = importlib.util.spec_from_file_location("gh", "/mnt/project-files/skewghosts349/scripts/skewghosts349.py")
gh = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(gh)
# enumerate half-tube prefixes with tape integer
states=[(0,0,[])]; P=1
for B in range(1,27):
    n=B-1; new=[]
    for C,x,A in states:
        for d in (0,1):
            b=(d-C)%2; v=C+P*b
            A2=[3*a+d*(1<<(n-t)) for t,a in enumerate(A)]+[d]
            if all(2*a<3**(n+1-t) for t,a in enumerate(A2)):
                new.append(((3*v+d)//2, x+(b<<n), A2))
    states=new; P*=3
    if B in (20,23,24,26):
        best=[]
        for C,x,A in states:
            if x>>(B-1)!=1: continue
            best.append((gh.cell_depth(x,200)[0],x))
        best.sort(reverse=True); print(B,best[:4]); sys.stdout.flush()
