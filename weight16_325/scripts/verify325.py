"""Build 325 verify: coverage walk for weight 16.  Root (0, ()); node (k, E) is covered if it is a certificate, or if it is
(20, ()) (the folded tail: needs all 72 residues mod 72 dead), or if both children (k+1, E), (k+1, E + (k+1,)) are covered."""
import json, sys, glob
RAW = '/mnt/project-files/weight16_325/raw'
pref = sys.argv[1] if len(sys.argv) > 1 else 'E1_'
certs = set()
for f in glob.glob(f'{RAW}/{pref}tree_*.json'):
    for c in json.load(open(f))['cert']: certs.add((c['k'], tuple(c['E'])))
tail = {}
for f in glob.glob(f'{RAW}/{pref}tail_*.json'):
    for r in json.load(open(f)): tail[r['rho']] = r['alive']
tail_ok = len(tail) == 72 and not any(tail.values())
used = set(); unc = []
def cov(k, E):
    if (k, E) in certs: used.add((k, E)); return True
    if k == 20 and E == (): used.add('tail'); return tail_ok
    if k >= 40 or len(E) > 15: unc.append((k, E)); return False
    a = cov(k + 1, E); b = cov(k + 1, E + (k + 1,))
    return a and b
ok = cov(0, ())
out = [f'certificates loaded: {len(certs)}; tail residues: {len(tail)} (all dead: {tail_ok})',
       f'coverage walk from the root: {"COMPLETE" if ok else "INCOMPLETE"}; certificates used {len(used)}; uncovered branches {len(unc)} {unc[:10]}']
print('\n'.join(out)); open(f'{RAW}/verify325{"_" + pref.strip("_") if pref != "E1_" else ""}.txt', 'w').write('\n'.join(out) + '\n')
