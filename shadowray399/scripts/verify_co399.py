"""Build 399: coverage walk for co-weight s (SCO, default 11).  From the root (0, ()) refine (k, E) -> (k+1, E), (k+1, E + [k+1]);
a branch ends at a tree certificate, at the folded tail (k = EFOLD, E = ()) (needs all 432 tail residues dead), or is impossible (|E| > s).
Trit 0 is never a zero (2^n = 1 mod 3 for n even, and 2^n in C3 forces n even).  usage: verify_co399.py tree.json tail.json out.txt"""
import sys, json, os
sys.dont_write_bytecode = True
S = int(os.environ.get('SCO', 11)); EFOLD = int(os.environ.get('EFOLD', S + 10))
tree = json.load(open(sys.argv[1])); tail = json.load(open(sys.argv[2]))
cert = set((c[0], tuple(c[1])) for c in tree["cert"])   # entries are [k, E] or [k, E, reason]
tail_ok = all(not s['alive'] for s in tail) and sorted(s['j'] - 432 for s in tail) == list(range(432))
used = set(); unc = []; stack = [(0, ())]; nodes = 0
while stack:
    k, E = stack.pop(); nodes += 1
    if (k, E) in cert: used.add((k, E)); continue
    if k == EFOLD and E == ():
        if not tail_ok: unc.append((k, E))
        continue
    if len(E) > S: continue
    if k >= 40: unc.append((k, E)); continue
    stack += [(k + 1, E), (k + 1, E + (k + 1,))]
s = (f'co-weight s = {S}, EFOLD = {EFOLD}: coverage walk {nodes} nodes; certificates used {len(used)} of {len(cert)}; '
     f'folded tail 432/432 dead: {tail_ok}; uncovered branches {len(unc)} {unc[:5]}\n' + ('COMPLETE' if not unc else 'INCOMPLETE'))
print(s); open(sys.argv[3], 'w').write(s + '\n')
