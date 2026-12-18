"""B5 crossover: how much of each weight's long-step record word (358's LW witnesses,
pure cone) is spent parked on a positive cycle (37: lLLH, 31: LLlH, 61: lllH, any
rotation).  A 'park' = maximal run of >= 2 consecutive identical 4-letter laps."""
import sys, re
sys.dont_write_bytecode=True
cyc={}
for name,w in (('37','lLLH'),('31','LLlH'),('61','lllH')):
    for i in range(4): cyc[w[i:]+w[:i]]=name
def parks(word):
    out=[]; i=0; n=len(word)
    while i+8<=n:
        b=word[i:i+4]
        if b in cyc and word[i+4:i+8]==b:
            j=i+4
            while word[j:j+4]==b: j+=4
            out.append((cyc[b],i,(j-i)//4)); i=j
        else: i+=1
    return out
rows={}
for fn in sys.argv[1:]:
    for l in open(fn):
        p=l.split()
        if p and p[0] in ('LW','BWW') and len(p)>=5:
            rows[(p[0],int(p[1]))]=(int(p[3]),p[4])
for kind in ('LW','BWW'):
    print(f"== {kind} (record word per weight K)")
    for K in sorted(k for t,k in rows if t==kind):
        m,w=rows[(kind,K)]
        pk=parks(w); laps37=sum(x[2] for x in pk if x[0]=='37'); oth=sum(x[2] for x in pk if x[0]!='37')
        longsteps=sum(1 for ch in w if ch in 'Ll')
        lead=pk[0] if pk and pk[0][1]<=8 else None
        print(f"K={K:2d} depth={m:3d} long={longsteps:3d} 37-laps={laps37:3d} share37={4*laps37/max(1,len(w)):.3f} other-cycle-laps={oth} leading-park={lead} prefix={w[:12]}")
