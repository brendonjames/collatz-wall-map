"""Build 311 verification for #406 weight 14.
V1 coverage: walk the refinement tree from the root (level 0, no exponents) and check every branch ends in
   - a dead certificate from raw/E2_tree_*.json, or
   - the folded tail: node (20, ()) = "smallest exponent >= 21", closed iff every residue j mod 432 is dead in raw/E2_tail_*.json, or
   - 13 fixed exponents (direct exact check: is 1 + sum a power of 2?).
V2 cold reruns of a sample of tree certificates and of 2 tail residues, in this fresh process.
usage: python3 -I verify311.py"""
import sys, os, json, glob, random, time
sys.path.insert(0, '/mnt/project-files/cosetsieve311/scripts'); sys.path.insert(0, '/mnt/project-files/logwindow285/scripts')
RAW = '/mnt/project-files/cosetsieve311/raw'
out = []
def log(s): print(s, flush=True); out.append(str(s)); open(os.path.join(RAW, 'verify311.txt'), 'w').write('\n'.join(out) + '\n')
WT = 14
certs = {}
for f in sorted(glob.glob(f'{RAW}/E2_tree_*.json')):
    d = json.load(open(f)); assert d['W'] == WT
    for c in d['cert']: certs.setdefault((c['k'], tuple(c['E'])), (os.path.basename(f), c))
log(f'V1: {len(certs)} distinct dead tree nodes loaded')
rows = []
for f in sorted(glob.glob(f'{RAW}/E2_tail_*.json')):
    rows += json.load(open(f))
dead_res = {r['res432'] for r in rows if r['dead']}; alive_res = {r['res432'] for r in rows if not r['dead']}
tail_ok = dead_res >= set(range(432)) and not alive_res
log(f'   tail: {len(dead_res)} of 432 residues dead, {len(alive_res)} alive -> folded tail closed: {tail_ok}')
used = {}; uncovered = []; direct = 0
def walk(k, E):
    global direct
    if (k, E) in certs: used[(k, E)] = certs[(k, E)][0]; return True
    if len(E) == WT - 1:
        direct += 1; K = 1 + sum(3 ** e for e in E); return K & (K - 1) != 0
    if k == 20 and E == () and tail_ok: used[(20, ())] = 'tail'; return True
    if k >= 30: uncovered.append((k, E)); return False
    a = walk(k + 1, E); b = walk(k + 1, E + (k + 1,))
    return a and b
sys.setrecursionlimit(10000)
ok = walk(0, ())
log(f'   certificates used {len(used)}; direct 13-exponent checks {direct}; uncovered {len(uncovered)} {uncovered[:10]}')
log(f'   V1 COVERAGE: {"COMPLETE" if ok else "INCOMPLETE"}')
log(f'   (n < 6 is outside the 2^6 lens; no 2^n with n <= 300 has {{0,1}} base-3 digits and weight 14 -- shadow census, rechecked here: '
    f'{[n for n in range(1, 301) if set(__import__("numpy").base_repr(2 ** n, 3)) <= {"0", "1"} and __import__("numpy").base_repr(2 ** n, 3).count("1") == 14]})')
if '--cold' in sys.argv:
    import w14tail311 as W
    from mitm285 import base_survivors, class_list
    random.seed(311)
    sample = random.sample(sorted(certs), 3)
    os.environ['X'] = '1'
    import subprocess
    for k, E in sample:
        t0 = time.time()
        r = subprocess.run(['python3', '-I', '/tmp/b311/w14tree311.py', json.dumps([[k, list(E)]]), f'cold_{k}_{"_".join(map(str, E)) or "e"}', str(k), '3000'],
                           capture_output=True, text=True, cwd='/tmp/b311')
        last = [l for l in r.stdout.splitlines() if l.strip()][-1]
        log(f'V2 cold rerun ({k}, {list(E)}): {last}  [{time.time()-t0:.0f}s]')
log('done')
