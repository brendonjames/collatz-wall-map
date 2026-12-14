"""Build 368: coverage walk for weight 20 (NF = 19 free-term cap).  From the root (0, ()), refine (k,E) -> (k+1,E), (k+1,E+[k+1]); a branch ends at a tree
certificate, at the folded tail (k = 20, E = ()) (all 144 residues dead), or is impossible (|E| > 17).  Reports uncovered branches.
usage: verify338.py tree.json tail.json out.txt"""
import sys, json, os
NF = int(os.environ.get("NFREE", 19))
tree = json.load(open(sys.argv[1])); tail = json.load(open(sys.argv[2]))
cert = set((k, tuple(E)) for k, E in tree['cert'])
tail_ok = all(not s['alive'] for s in tail) and len(tail) == 144
used = set(); unc = []; stack = [(0, ())]; nodes = 0
while stack:
    k, E = stack.pop(); nodes += 1
    if (k, E) in cert: used.add((k, E)); continue
    if k == 20 and E == (): 
        if not tail_ok: unc.append((k, E))
        continue
    if len(E) > NF: continue
    if k >= 40: unc.append((k, E)); continue
    stack += [(k + 1, E), (k + 1, E + (k + 1,))]
s = f'coverage walk: {nodes} nodes visited; certificates used {len(used)} of {len(cert)}; folded tail all dead: {tail_ok}; uncovered branches {len(unc)} {unc[:5]}\n' + ('COMPLETE' if not unc else 'INCOMPLETE')
print(s); open(sys.argv[3], 'w').write(s + '\n')
