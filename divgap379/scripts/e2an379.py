# Build 379 E2: residue multiplicity vs the independent-random baseline, plus a shuffled control drawn with the same word count
import sys, math, random, re
txt=open(sys.argv[1]).read().split('\n\n')
random.seed(379)
for blk in txt:
    m=re.search(r'\|D\|=(\d+).*mode=exhaustive',blk); h=re.search(r'multiplicity histogram[^:]*: ([\d ]+)',blk)
    if not m or not h: continue
    D=int(m.group(1)); words=int(re.search(r'words=(\d+)',blk).group(1)); hist=list(map(int,h.group(1).split()))
    lam=words/D
    exp=[D*math.exp(-lam)*lam**k/math.factorial(k) for k in range(8)]; exp.append(D-sum(exp))
    head=blk.split('\n')[0]
    print(head); print(f"  mean hits per residue {lam:.4f}")
    print("  k:        "+" ".join(f"{k:>10}" for k in ['0','1','2','3','4','5','6','7','>=8']))
    print("  observed: "+" ".join(f"{x:>10}" for x in hist))
    print("  random:   "+" ".join(f"{x:>10.0f}" for x in exp))
    if D<=6_000_000:
        c=bytearray(D)
        for _ in range(words): c[random.randrange(D)]+=1 if True else 0
        sh=[0]*9
        for v in c: sh[min(v,8)]+=1
        print("  shuffled: "+" ".join(f"{x:>10}" for x in sh)+"   (same number of uniform random residues: the harness baseline)")
    print(f"  empty residues: observed {hist[0]}, random model {exp[0]:.0f}, excess coverage {exp[0]-hist[0]:.0f}\n")
