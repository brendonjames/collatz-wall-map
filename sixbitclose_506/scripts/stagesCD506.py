"""Build 506 E1/E2: a >= 1 sieve stages through 486's sieve486.c (compiled unchanged), in batch mode.
  stage C: fixed (g, h), 1 <= g < h <= 17, three free bits i < j < k all >= 18   (136 slices, NF = 3)
  stage D: fixed (g, h, i), i <= 17, two free bits j < k both >= 18                (680 slices, NF = 2)
E = 1 + sum 2^fixed.  Cell parity from the mod 8 pin on (g, h) (pins506.cp_of), free odd-count mask from the mod 3 pin.
Any STATE that survives 23041 goes to 486's refine486.py (run unchanged as a script).
usage: python3 -I -B stagesCD506.py SIEVE_BIN C|D OUTPREFIX"""
import sys, os, subprocess, itertools, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pins506 import o3_of, cp_of, mask_of, line
BIN, ST, PRE = sys.argv[1], sys.argv[2], sys.argv[3]
REFINE = '/mnt/project-files/sixbit480_486/scripts/refine486.py'
NFIX = {'C': 2, 'D': 3}[ST]; NF = 5 - NFIX
log = open(PRE + '.txt', 'w')
def w(x=''): log.write(x + '\n'); log.flush(); print(x, flush=True)
groups = {0: [], 1: []}; meta = {}
for fixed in itertools.combinations(range(1, 18), NFIX):
    L8, o = o3_of(fixed[:2]); cp = cp_of(o); m = mask_of(fixed, NF); E = 1 + sum(1 << x for x in fixed)
    tag = 'F' + '_'.join(map(str, fixed)); meta[tag] = (fixed, L8, o, cp, m, E)
    if m == 0: w(f'{tag}: mask empty (mod 3 pin alone kills the slice)'); continue
    groups[cp].append((tag, E, m))
w(f'stage {ST}: {len(meta)} slices, NF = {NF}; odd-pair cells {len(groups[1])} slices, even-pair cells {len(groups[0])} slices')
T0 = time.time(); tot = {}; states = []; jobs_seen = 0
for cp in (1, 0):
    if not groups[cp]: continue
    t0 = time.time()
    P = subprocess.Popen([BIN, '3', str(NF), '18', '0', str(cp), 'batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    P.stdin.write(''.join(line(t, E, m) for t, E, m in groups[cp])); P.stdin.close()
    for l in P.stdout:
        l = l.rstrip('\n')
        if l.startswith('JOB'):
            jobs_seen += 1; f = l.split(':', 1)[1].split()
            for k, v in zip(f[0::2], f[1::2]): tot[k] = tot.get(k, 0) + int(v)
            w(f'{l}  [cells {"odd" if cp else "even"}; {time.time() - T0:.0f} s]')
        elif 'STATE' in l: w('  ' + l); states.append(l)
    assert P.wait() == 0
    w(f'cell parity {cp}: {len(groups[cp])} slices done in {time.time() - t0:.0f} s')
w(f'stage {ST} sieve: {jobs_seen} jobs, {time.time() - T0:.0f} s; totals ' + ' '.join(f'{k} {v}' for k, v in tot.items()))
w(f'states after 23041: {len(states)} in slices {sorted(set(s.split()[0] for s in states))}')
alive = []
for tag in sorted(set(s.split()[0] for s in states)):
    fixed, L8, o, cp, m, E = meta[tag]
    sf = f'{PRE}_{tag}_states.txt'; open(sf, 'w').write(''.join(s.split(' ', 1)[1] + '\n' for s in states if s.split()[0] == tag))
    rf = f'{PRE}_{tag}_refine.txt'
    subprocess.run([sys.executable, '-I', '-B', REFINE, str(E), sf, rf], check=True, capture_output=True)
    R = open(rf).read(); ok = 'ALL DEAD: True' in R
    w(f'refine {tag} (E = {E}): ' + ('ALL DEAD' if ok else 'SOMETHING ALIVE') + f'  -> {os.path.basename(rf)}')
    for l in R.splitlines():
        if 'DEAD after' in l or 'ALIVE' in l: w('    ' + l.strip())
    if not ok: alive.append(tag)
w(f'STAGE {ST} VERDICT: slices {len(meta)}, open after refinement {len(alive)} {alive}')
w(f'wall {time.time() - T0:.0f} s')
