"""Build 506 belt-and-braces check: rerun the 31 stage C slices with g in {1, 2} on ALL pairs (cell parity -1, about
2.15 billion cells each), so that every placement of the odd and even trit exponents in the cell is tried, not only the
one placement the symmetry argument needs (an even pair for o3 = 0 or 1, an odd pair for o3 = 2).
Any post-23041 state goes to 486's refine486.py.
usage: python3 -I -B crosspairs506.py SIEVE_BIN OUTPREFIX"""
import sys, os, subprocess, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pins506 import mask_of, line
BIN, PRE = sys.argv[1], sys.argv[2]
REFINE = '/mnt/project-files/sixbit480_486/scripts/refine486.py'
log = open(PRE + '.txt', 'w')
def w(x=''): log.write(x + '\n'); log.flush(); print(x, flush=True)
jobs = []; meta = {}
for g, h in itertools.combinations(range(1, 18), 2):
    if g > 2: continue
    E = 1 + (1 << g) + (1 << h); tag = f'F{g}_{h}'; meta[tag] = E; jobs.append((tag, E, mask_of((g, h), 3)))
w(f'all-pairs rerun of {len(jobs)} stage C slices (g in {{1, 2}}), three free bits >= 18, cell parity -1')
T0 = time.time(); states = []; tot = {}
P = subprocess.Popen([BIN, '3', '3', '18', '0', '-1', 'batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
P.stdin.write(''.join(line(t, E, m) for t, E, m in jobs)); P.stdin.close()
for l in P.stdout:
    l = l.rstrip('\n')
    if l.startswith('JOB'):
        f = l.split(':', 1)[1].split()
        for k, v in zip(f[0::2], f[1::2]): tot[k] = tot.get(k, 0) + int(v)
        w(f'{l}  [{time.time() - T0:.0f} s]')
    elif 'STATE' in l: w('  ' + l); states.append(l)
assert P.wait() == 0
w('totals ' + ' '.join(f'{k} {v}' for k, v in tot.items()))
alive = []
for tag in sorted(set(s.split()[0] for s in states)):
    sf = f'{PRE}_{tag}_states.txt'; open(sf, 'w').write(''.join(s.split(' ', 1)[1] + '\n' for s in states if s.split()[0] == tag))
    rf = f'{PRE}_{tag}_refine.txt'
    subprocess.run([sys.executable, '-I', '-B', REFINE, str(meta[tag]), sf, rf], check=True, capture_output=True)
    ok = 'ALL DEAD: True' in open(rf).read(); w(f'refine {tag}: ' + ('ALL DEAD' if ok else 'SOMETHING ALIVE'))
    if not ok: alive.append(tag)
w(f'ALL-PAIRS VERDICT: slices {len(jobs)}, open after refinement {len(alive)} {alive}')
w(f'wall {time.time() - T0:.0f} s')
