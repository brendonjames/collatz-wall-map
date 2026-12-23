"""Build 617 analysis (stage B of p599.py, re-pointed): the K = 25 half-tube resumed on 616's 1,578-root run list.
Reads raw/E2_K25_617.txt; writes raw/B.txt, raw/B.json, raw/K25_roots_done617.jsonl, raw/R4_runlist_next.txt.
    PYTHONDONTWRITEBYTECODE=1 python3 -I -B halftubeK25_A_617/scripts/p617.py"""
import os, sys, re, json
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw'); ROOT = os.path.join(HERE, '..', '..')
out = []
def say(s): out.append(s); print(s)
def tasks(path):
    d = {}
    for l in open(path):
        if l.startswith('TASK'):
            a, b = l[5:].split('|'); x = b.split(); d[a.strip()] = (list(map(int, x[:4])), list(map(int, x[4:])))
    return d
def tagged(path, tag): return [l[len(tag):].strip() for l in open(path) if l.startswith(tag)]
S = os.path.join(RAW, 'E2_K25_617.txt'); T = tasks(S); sk = tagged(S, 'SKIPPED'); runl = tagged(os.path.join(RAW, 'R3_runlist_next.txt'), 'SKIPPED')
hdr = re.search(r'^K 25 split 8 tasks (\d+) completed (\d+) listed (\d+) listed_completed (\d+) deadline (\d+) wall ([\d.]+)', open(S).read(), re.M)
okB = set(T) | set(sk) == set(runl) and not (set(T) & set(sk)) and len(T) + len(sk) == len(runl) == 1578
s25 = sum(v[0][1] for v in T.values()); h25 = max((v[0][3] for v in T.values()), default=0)
prev = 343422843793; TOT = 557408600212
cov = Fr(prev + s25, TOT)
with open(os.path.join(RAW, 'K25_roots_done617.jsonl'), 'w') as f:
    for k in runl:
        if k in T: f.write(json.dumps(dict(root=k, ints24=T[k][0][0], ints25=T[k][0][1], nodes=T[k][0][2], H=T[k][0][3], champ=T[k][1])) + '\n')
open(os.path.join(RAW, 'R4_runlist_next.txt'), 'w').write(''.join('SKIPPED ' + k + '\n' for k in sk))
say('B. THE K = 25 HALF-TUBE (587\'s engine, unchanged; run list = 616\'s 1,578 roots left)')
say(f'B1 bookkeeping: {len(T)} roots finished + {len(sk)} listed but not reached = {len(T) + len(sk)} = the run list: {okB}; wall {float(hdr.group(6)):.0f} s (deadline {hdr.group(5)} s)')
say(f'B2 weight-25 integers walked here: {s25:,}; best H here {h25} (incumbent 279 stands: {h25 < 279})')
say(f'B3 coverage: 616 had {prev:,}; now {prev + s25:,} of {TOT:,} = {float(cov) * 100:.4f}% (was 61.6106%)')
say(f'B4 checkpoint: raw/K25_roots_done617.jsonl ({len(T)} finished roots, one line each); raw/R4_runlist_next.txt ({len(sk)} roots still to dig)')
open(os.path.join(RAW, 'B.txt'), 'w').write('\n'.join(out) + '\n')
json.dump(dict(okB=okB, done=len(T), left=len(sk), s25=s25, h25=h25, covered=prev + s25, total=TOT, cov=str(cov)), open(os.path.join(RAW, 'B.json'), 'w'), indent=1)
