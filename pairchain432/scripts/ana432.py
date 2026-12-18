import sys, json, numpy as np
sys.dont_write_bytecode=True
R='/mnt/project-files/pairchain432/raw'
for nm,ref in (('E_B32_454000',0.903),('E_B5_108252',0.945)):
    J=json.load(open(f'{R}/{nm}.json')); a=J['acc']; S=np.load(f'{R}/{nm}_snaps.npy')
    print(f"== {nm}: snapshots {int(a['snaps'])}, mean pieces {a['pieces']/a['snaps']:.0f}")
    print(f"  discrete (shared shift j/q, exact as 409): 1 + neighbour = {1+a['nb']/a['V']:.4f}   (409 model {ref}); far pairs pooled {a['far']/a['V']:+.4f}; all pairs 1+tot = {a['tot']/a['V']:.4f}")
    print(f"  kernel (continuous phase, closed form):    1 + neighbour = {1+a['KC']/a['KV']:.4f}")
    print(f"  kernel neighbour covariance by band (share of kernel variance): bite {a['KC_bite']/a['KV']:+.4f} ({int(a['n_bite'])} pairs)  seesaw {a['KC_see']/a['KV']:+.4f} ({int(a['n_see'])})  resonance {a['KC_reso']/a['KV']:+.4f} ({int(a['n_reso'])})")
    # far-pair noise vs number of snapshots
    far=S[:,4]/S[:,2]; n0=len(far)
    print(f"  far-pair share per snapshot: mean {far.mean():+.4f}, sd {far.std():.4f}")
    rows=[]
    for n in (1,2,4,8,16,32,64,128):
        m=n0//n
        if m<4: break
        bm=far[:m*n].reshape(m,n).mean(1); rows.append((n,bm.std(ddof=1),m))
    sl=np.polyfit(np.log([r[0] for r in rows]),np.log([r[1] for r in rows]),1)[0]
    print("  block-mean sd vs block size n: "+', '.join(f'n={n}: {s:.4f} ({m} blocks)' for n,s,m in rows))
    print(f"  log-log slope {sl:+.3f}  (pure 1/sqrt(N_snap) = -0.5; lag-1 autocorrelation of far share {np.corrcoef(far[1:],far[:-1])[0,1]:+.3f})")
    ft=J['fresh_top'][:12]; fn=J['fresh_n']
    print(f"  fresh-daughter lengths (pieces with an age-1 edge, stretched): {fn} records; top: "+', '.join(f'{l:.6f}:{c/fn:.3f}' for l,c in ft))
