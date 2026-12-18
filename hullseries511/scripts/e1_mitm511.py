# Build 511 E1 engine push: Build 508's sorted-window join (scripts/mitmcube508.c, compiled unchanged to /tmp/mitm511)
# with a rebalanced split (stored high list 2^Hh with Hh = 28 instead of 26: 4x more memory, 4x fewer streamed low sums)
# and a tight target window B = 2^(2K+1). Every returned corner is re-checked in Python big ints (cube corner of its mask,
# and the integer really free-runs K steps with that letter word).
# usage: python3 -I -B e1_mitm511.py Hh Bslack out.txt K1 K2 ...
import sys, subprocess, time, math
e3, e7 = 5, 9
Hh = int(sys.argv[1]); slack = int(sys.argv[2]); out = sys.argv[3]; Ks = [int(a) for a in sys.argv[4:]]
def step(y): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(3))
f = open(out, 'a')
for K in Ks:
    n = 3*K - 1; M = 1 << n
    D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]; r0 = (-e3) % M
    H = min(Hh, (K - 1)//2); L = K - 1 - H; Bexp = min(2*K + slack, n)
    inp = f'{K} {H} {Bexp}\n{limbs(r0)}\n' + '\n'.join(limbs(d) for d in D) + '\n'
    t = time.time(); res = subprocess.run(['/tmp/mitm511'], input=inp, capture_output=True, text=True, check=True); dt = time.time() - t
    lines = res.stdout.split('\n'); head = lines[0]; hits = []
    for ln in lines[1:]:
        if not ln.startswith('H '): continue
        _, rh, lm, hm = ln.split(); r = int(rh, 16); mask = int(lm, 16) | (int(hm, 16) << L)
        assert (r0 + sum(D[j] for j in range(K - 1) if mask >> j & 1)) % M == r
        y = r; word = 0
        for j in range(K):
            assert y % 4 == 3
            if j < K - 1 and y % 8 == 7: word |= 1 << j
            y = step(y)
        assert word == mask
        hits.append((r, mask))
    hits.sort()
    if not hits: line = f'K {K} NOHIT Bexp {Bexp} | {head} | wall {dt:.1f}'
    else:
        m, mask = hits[0]; rec = ''.join('1' if mask >> j & 1 else '0' for j in range(K - 1))
        line = (f'K {K} m_K {m} log2m/K {math.log2(m)/K:.4f} log2m {math.log2(m):.4f} r2 {hits[1][0] if len(hits) > 1 else -1} '
                f'nbelow {len(hits)} Bexp {Bexp} freerun {freerun(m)} word {rec} | {head} | wall {dt:.1f}')
    print(line, flush=True); f.write(line + '\n'); f.flush()
