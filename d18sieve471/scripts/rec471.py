# Build 471 P0c: record-legal mirror sieve (MODE 2) vs brute force on m in [1, N]: global record lists must be identical.
# usage: rec471.py ENGINE_CAND_FILE N OUT    (engine run: bs471 1 N 1 2 0 1 1, every surviving cell printed as CAND)
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, sys.argv[0].rsplit('/', 1)[0])
from tstar471 import tcell
F, N, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]
c = sorted((int(w[1]), int(w[2])) for w in (l.split() for l in open(F)) if w and w[0] == 'CAND')
def recs(pairs):
    best = -1; r = []
    for m, t in pairs:
        if t > best: best = t; r.append((m, t))
    return r
eng = recs(c)
brute = recs((m, tcell(m, 1)) for m in range(1, N + 1))
s = f'mirror records on [1, {N}]: engine(MODE 2) {eng}\n brute {brute}\n identical {eng == brute}; engine CAND count {len(c)} of {N}\n'
print(s); open(OUT, 'w').write(s)
