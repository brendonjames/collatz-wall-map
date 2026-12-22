"""Build 599 analysis: reads the two stage logs and writes the summaries, the per-root checkpoint and the next run list.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B tau90halftube599/scripts/p599.py
Stage A: (m, K) = (90, 55) resumed from 591's cone checkpoint (raw/cones/cones_m90_K55.txt, appended in place).
Stage B: the K = 25 half-tube resumed on 587's 2,645-root run list (raw/R1_runlist_next.txt).
Writes raw/AB.txt, raw/AB.json, raw/K25_roots_done.jsonl, raw/R2_runlist_next.txt."""
import os, sys, re, json
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
out = []
def say(s): out.append(s); print(s)
# ---- Stage A
old = open(os.path.join(ROOT, 'tau95final591', 'raw', 'cones', 'cones_m90_K55.txt')).read().splitlines()
new = open(os.path.join(RAW, 'cones', 'cones_m90_K55.txt')).read().splitlines()
ids = [int(re.match(r'cone 90 55 (\d+)/262137 nodes \d+$', l).group(1)) for l in new]
log = open(os.path.join(RAW, 'tau_push599.txt')).read()
m = re.search(r'^m 90 K 55 want SAT found (\w+) cones (\d+)/262137 \(resumed (\d+)\) nodes (\d+) \(\+(\d+) before resume\) ([\d.]+)s', log, re.M)
okA = new[:len(old)] == old and len(set(ids)) == len(ids) == int(m.group(2)) and int(m.group(3)) == len(old)
nodesA = sum(int(l.split()[-1]) for l in new)
say('A. THE tau RUNG AT m = 90, K = 55 (591\'s certifier, unchanged; resumed from its cone checkpoint)')
say(f'A1 checkpoint: 591 finished {len(old):,} of 262,137 depth-18 cones; this build appended {len(new) - len(old):,} more -> {len(new):,} ({100 * len(new) / 262137:.2f}%)')
say(f'   the old lines are kept byte for byte at the head of the file: {new[:len(old)] == old}; cone ids distinct: {len(set(ids)) == len(ids)}')
say(f'A2 verdict of this run: found {m.group(1)} (no weight-55 survivor of length 90 in any finished cone); wall {float(m.group(6)):.0f} s on 2 threads')
say(f'   nodes in finished cones (sum over the checkpoint lines): {nodesA:,}')
say(f'A3 so tau_90 >= 55 still, and whether it equals 55 is OPEN. {262137 - len(new):,} cones remain; a resume with the same checkpoint skips every finished cone.')
# ---- Stage B
def tasks(path):
    d = {}
    for l in open(path):
        if l.startswith('TASK'):
            a, b = l[5:].split('|'); x = b.split(); d[a.strip()] = (list(map(int, x[:4])), list(map(int, x[4:])))
    return d
def tagged(path, tag): return [l[len(tag):].strip() for l in open(path) if l.startswith(tag)]
S = os.path.join(RAW, 'E2_K25_resume.txt'); T = tasks(S); sk = tagged(S, 'SKIPPED'); runl = tagged(os.path.join(RAW, 'R1_runlist_next.txt'), 'SKIPPED')
hdr = re.search(r'^K 25 split 8 tasks (\d+) completed (\d+) listed (\d+) listed_completed (\d+) deadline (\d+) wall ([\d.]+)', open(S).read(), re.M)
okB = set(T) | set(sk) == set(runl) and not (set(T) & set(sk)) and len(T) + len(sk) == len(runl) == 2645
s25 = sum(v[0][1] for v in T.values()); h25 = max((v[0][3] for v in T.values()), default=0)
prev = 201590522396; TOT = 557408600212
cov = Fr(prev + s25, TOT)
with open(os.path.join(RAW, 'K25_roots_done.jsonl'), 'w') as f:
    for k in runl:
        if k in T: f.write(json.dumps(dict(root=k, ints24=T[k][0][0], ints25=T[k][0][1], nodes=T[k][0][2], H=T[k][0][3], champ=T[k][1])) + '\n')
open(os.path.join(RAW, 'R2_runlist_next.txt'), 'w').write(''.join('SKIPPED ' + k + '\n' for k in sk))
say('B. THE K = 25 HALF-TUBE (587\'s engine, unchanged; run list = 587\'s 2,645 roots left)')
say(f'B1 bookkeeping: {len(T)} roots finished + {len(sk)} listed but not reached = {len(T) + len(sk)} = the run list: {okB}; wall {float(hdr.group(6)):.0f} s (deadline {hdr.group(5)} s)')
say(f'B2 weight-25 integers walked here: {s25:,}; best H here {h25} (incumbent 279 stands: {h25 < 279})')
say(f'B3 coverage: 587 had {prev:,}; now {prev + s25:,} of {TOT:,} = {float(cov) * 100:.4f}% (was 36.1657%)')
say(f'B4 checkpoint: raw/K25_roots_done.jsonl ({len(T)} finished roots, one line each); raw/R2_runlist_next.txt ({len(sk)} roots still to dig)')
open(os.path.join(RAW, 'AB.txt'), 'w').write('\n'.join(out) + '\n')
json.dump(dict(okA=okA, found=m.group(1), cones=len(new), cones591=len(old), nodesA=nodesA, okB=okB, done=len(T), left=len(sk), s25=s25, h25=h25,
               covered=prev + s25, total=TOT, cov=str(cov)), open(os.path.join(RAW, 'AB.json'), 'w'), indent=1)
