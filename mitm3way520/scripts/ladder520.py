# Build 520 E1 driver: feeds the cube generators to the packed join (scripts/mitm520.c compiled to /tmp/mitm520) or, for the
# regression, to Build 508's unchanged engine; re-checks every returned corner exactly in Python big integers (it is the cube
# corner of its switch mask AND the integer really free-runs K steps with that letter word); writes one line per K in 508's format.
# usage: python3 -I -B ladder520.py ENGINE Hh Bslack out.txt K1 K2 ...      ENGINE = /tmp/mitm520 or /tmp/mitmcube508
import sys, subprocess, time, math
e3, e7 = 5, 9
eng = sys.argv[1]; Hh = int(sys.argv[2]); slack = int(sys.argv[3]); out = sys.argv[4]; Ks = [int(a) for a in sys.argv[5:]]
def step(y): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
def gens(K):
    n = 3*K - 1; M = 1 << n
    D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
    return n, M, (-e3) % M, D
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(3))
f = open(out, 'a')
for K in Ks:
    n, M, r0, D = gens(K)
    H = min(Hh, (K - 1)//2); L = K - 1 - H; c = slack
    args = [eng]
    if 'mitm520' in eng: BB = min(28, H - 2); args += ['58', str(BB)]
    while True:
        Bexp = min(2*K + c, n)
        inp = f'{K} {H} {Bexp}\n{limbs(r0)}\n' + '\n'.join(limbs(d) for d in D) + '\n'
        t = time.time(); res = subprocess.run(args, input=inp, capture_output=True, text=True, check=True); dt = time.time() - t
        lines = res.stdout.split('\n'); head = lines[0]; hits = []
        for ln in lines[1:]:
            if not ln.startswith('H '): continue
            _, rh, lm, hm = ln.split(); r = int(rh, 16); mask = int(lm, 16) | (int(hm, 16) << L)
            assert (r0 + sum(D[t] for t in range(K - 1) if mask >> t & 1)) % M == r
            y = r; word = 0
            for t in range(K):
                assert y % 4 == 3
                if t < K - 1 and y % 8 == 7: word |= 1 << t
                y = step(y)
            assert word == mask
            hits.append((r, mask))
        hits.sort()
        if len(hits) >= 3 or Bexp == n: break
        c += 3
    m, mask = hits[0]
    rec = ''.join('1' if mask >> t & 1 else '0' for t in range(K - 1))
    line = (f'K {K} m_K {m} log2m/K {math.log2(m)/K:.4f} log2m {math.log2(m):.4f} r2 {hits[1][0] if len(hits)>1 else -1} r3 {hits[2][0] if len(hits)>2 else -1} '
            f'nbelow {len(hits)} Bexp {Bexp} freerun {freerun(m)} word {rec} | {head} | wall {dt:.1f}')
    print(line, flush=True); f.write(line + '\n'); f.flush()
