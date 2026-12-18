"""All 229 unsolved G blocks: random-multiple witness hunt + expected thin-word count;
and which pairs touch a block with expected count >= 1 while having no exact thin row."""
import sys, pickle, random, math, collections
sys.dont_write_bytecode=True
random.seed(4291)
hard=pickle.load(open('/tmp/e1Ghard.pkl','rb'))
best,sG,sp=pickle.load(open('/tmp/e1g.pkl','rb')); spset=set(sp)
def tailp(n): return sum(math.comb(n,j) for j in range(n) if 5*j<n)/2**n
risky=set(); found=0
for n,G in sorted(hard):
    M=((1<<n)-1)//G; bw=min(bin(random.randrange(1,G)*M).count('1') for _ in range(int(sys.argv[1])))
    E=(G-1)*tailp(n)
    if 5*bw<n: found+=1
    if E>=1: risky.add(G)
    print(f"n={n} G~2^{G.bit_length()} sampled_min_rho={bw/n:.4f} expected_thin_words={E:.3g}")
pairs=collections.defaultdict(set)
for l in open(sys.argv[2]):
    if l[0]=='#': continue
    Kb,U,n,G=map(int,l.split())
    if G in risky: pairs[(Kb,U)].add(G)
print(f"blocks {len(hard)}; thin witnesses found by sampling {found}; blocks with expected>=1: {len(risky)}; pairs touching them {len(pairs)}; of those NOT already exact-thin: {sorted(p for p in pairs if p not in spset)}")
