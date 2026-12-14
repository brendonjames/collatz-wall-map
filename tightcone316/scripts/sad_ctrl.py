import mpmath as mp
mp.mp.dps=30
M={'B32':(3,[(1,0),(2,1),(3,2),(3,2)]),'B52':(5,[(1,0),(2,1),(3,2),(3,2)]),'B53':(5,[(1,0),(2,1),(3,2),(4,3),(4,3)])}
for n,(p,L) in M.items():
    Ps=lambda x,t: sum(((1+x)/2)**k*(mp.mpf(p)**u/2**k)**t for k,u in L)
    def G(x):
        f=lambda t: Ps(x,t)
        d0=mp.diff(f,0)
        if d0>=0: return f(0),mp.mpf(0)
        t=mp.findroot(lambda t: mp.diff(f,t),0.5 if p==5 else 3); return f(t),t
    g0,t0=G(mp.mpf(0))
    print(n,'min_theta Psi(0,theta) =',mp.nstr(g0,12),'theta',mp.nstr(t0,8))
    if g0<1:
        xs=mp.findroot(lambda x: G(x)[0]-1,0.01 if p==5 else 0.28)
        print('   x* =',mp.nstr(xs,12),' growth 1/x* =',mp.nstr(1/xs,12),' theta* =',mp.nstr(G(xs)[1],10))
    else:
        print('   x* = 0: no exponential weight price; weight-capped tree is heuristically infinite')
