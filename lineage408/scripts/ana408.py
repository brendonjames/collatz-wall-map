"""E1 analysis (Build 408): per run, L(K) records, least-squares slope of L on K over a K range, final steps / returns; and the
record envelope over all runs.  usage: ana408.py OUT KLO KHI counter file1 file2 ..."""
import sys, re
OUT = sys.argv[1]; KLO = int(sys.argv[2]); KHI = int(sys.argv[3]); CNT = sys.argv[4]; files = sys.argv[5:]
out = []; env = {}
def say(s): print(s); out.append(s)
runs = {}
for f in files:
    L = {}; steps = {}
    for line in open(f):
        if not line.startswith('K ') or 'lookahead' in line: continue
        p = line.split(); k = int(p[1]); L[k] = int(p[3])
        m = re.search(CNT + r' (\d+)', line)
        if m: steps[k] = int(m.group(1))
    runs[f] = (L, steps)
    for k, v in L.items():
        if v > env.get(k, (-1, ''))[0]: env[k] = (v, f.split('/')[-1])
def slope(L, a, b):
    ks = [k for k in range(a, b + 1) if k in L]; n = len(ks)
    if n < 2: return float('nan')
    mk = sum(ks) / n; ml = sum(L[k] for k in ks) / n
    return sum((k - mk) * (L[k] - ml) for k in ks) / sum((k - mk) ** 2 for k in ks)
say(f'run | L(KHI={KHI}) | slope over K={KLO}..{KHI} | {CNT} at KHI | levels K where this run strictly beats every other run')
for f, (L, st) in runs.items():
    nm = f.split('/')[-1]; nwin = sum(1 for k in L if all(L[k] > r[0].get(k, -1) for g, r in runs.items() if g != f))
    say(f'{nm} | {L.get(KHI)} | {slope(L, KLO, KHI):.3f} | {st.get(KHI, "-")} | {nwin}')
open(OUT, 'w').write('\n'.join(out) + '\n')
