"""merge345.py: merge sharded collatzjump345 outputs (W/M/deepest lines) into one census in the same format.
usage: python3 -I merge345.py KMAX out.txt chunk files..."""
import sys
K = int(sys.argv[1]); out = sys.argv[2]; files = sys.argv[3:]
cw = [0] * (K + 1); mdw = [-1] * (K + 1); cm = {}; em = {}; deep = (0, 99, ''); hdr = []
jumps = singles = 0; wall = 0.0
for f in files:
    for line in open(f):
        p = line.split()
        if not p: continue
        if p[0] == 'W': w = int(p[1]); cw[w] += int(p[2])
        elif p[0] == 'M':
            t = int(p[1]); cm[t] = cm.get(t, 0) + int(p[2]); e = int(p[3])
            if e < (1 << 30): em[t] = min(em.get(t, 1 << 30), e)
        elif p[0] == 'deepest':
            m = int(p[3]); w = int(p[5]); word = p[7] if len(p) > 7 else ''
            if m > deep[0] or (m == deep[0] and w < deep[1]): deep = (m, w, word)
        elif p[0] == 'collatzjump345': jumps += int(p[2]); singles += int(p[6])
        elif p[0] == 'collatz329': wall += float(p[p.index('wall') + 1]); hdr.append(line.strip())
# per-weight max depth: recover from M lines is impossible per weight, so take it from W lines' running max column per file
emxw = [-1] * (K + 1)
for f in files:
    for line in open(f):
        p = line.split()
        if p and p[0] == 'W':
            w = int(p[1])
for f in files:  # maxd_w per weight is not printed directly; the W line prints the running max over w' <= w
    run = []
    for line in open(f):
        p = line.split()
        if p and p[0] == 'W': run.append(int(p[4]))
    for w in range(K + 1): emxw[w] = max(emxw[w], run[w])
with open(out, 'w') as o:
    o.write('merged %d chunks  jumps %d singles %d  summed wall %.1f s\n' % (len(files), jumps, singles, wall))
    cum = 0
    for w in range(K + 1): cum += cw[w]; o.write('W %d %d %d %d\n' % (w, cw[w], cum, emxw[w]))
    for t in range(deep[0] + 1): o.write('M %d %d %d\n' % (t, cm.get(t, 0), em.get(t, 1 << 30)))
    o.write('deepest m = %d weight %d word %s\n' % deep)
