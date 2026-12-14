import mpmath as mp
mp.mp.dps=40
L3=mp.log(3,2); d=mp.log(mp.mpf(2**32+1)/2**32,2)  # L' excess, the max
# one-sided best approximations: walk K, but jump using float for speed
L=float(L3); best=1.0; ff=None
for K in range(1,3000001):
    U=int(K/L)
    g=K-U*L
    if g<best*1.0000001 or g<=K*3.36e-10*1.01:
        gx=K-U*L3
        if gx<=0: U-=1; gx=K-U*L3
        if gx<best: best=gx; print('record',K,U,mp.nstr(gx,8),'K*delta',mp.nstr(K*d,6),'margin',mp.nstr(gx/(K*d),5))
        if gx<=K*d and ff is None: ff=K; print('FIRST FAIL',K,U); break
