# Build 519 driver (Build 508's E1 driver with the relay given as two offsets): feeds the cube generators to /tmp/mitmcube508, re-checks every returned corner exactly in Python big ints,
# and writes one line per K: m_K, r_(2), r_(3), record switch word, join stats.
# usage: python3 -I -B ladder519.py E3 E7 Kmin Kmax out.txt [cap_seconds]
import sys, subprocess, time, os
E3, E7 = int(sys.argv[1]), int(sys.argv[2])
e3, e7 = E3, E7; Kmin, Kmax = int(sys.argv[3]), int(sys.argv[4]); out = sys.argv[5]
cap = float(sys.argv[6]) if len(sys.argv) > 6 else 1e9
def step(y): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
def gens(K):
    n = 3*K - 1; M = 1 << n
    D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
    r0 = (-e3) % M
    return n, M, r0, D
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(3))
T0 = time.time(); f = open(out, 'a')
for K in range(Kmin, Kmax + 1):
    n, M, r0, D = gens(K)
    Hh = min(26, (K - 1) // 2); c = 3
    while True:
        Bexp = min(2*K + c, n)
        inp = f'{K} {Hh} {Bexp}\n{limbs(r0)}\n' + '\n'.join(limbs(d) for d in D) + '\n'
        t = time.time(); res = subprocess.run(['/tmp/mitmcube508'], input=inp, capture_output=True, text=True, check=True); dt = time.time() - t
        lines = res.stdout.split('\n'); head = lines[0]
        hits = []
        L = K - 1 - Hh
        for ln in lines[1:]:
            if not ln.startswith('H '): continue
            _, rh, lm, hm = ln.split(); r = int(rh, 16); lm = int(lm, 16); hm = int(hm, 16)
            mask = lm | (hm << L)
            # exact re-check 1: r is the cube corner of this switch mask
            assert (r0 + sum(D[t] for t in range(K - 1) if mask >> t & 1)) % M == r
            # exact re-check 2: the integer r really free-runs >= K steps, and its letter word is the mask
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
    line = (f'K {K} m_K {m} log2m/K {__import__("math").log2(m)/K:.4f} log2m {__import__("math").log2(m):.4f} r2 {hits[1][0] if len(hits)>1 else -1} r3 {hits[2][0] if len(hits)>2 else -1} '
            f'nbelow {len(hits)} Bexp {Bexp} freerun {freerun(m)} word {rec} | {head} | wall {dt:.1f}')
    print(line, flush=True); f.write(line + '\n'); f.flush()
    if time.time() - T0 > cap:
        f.write(f'CAP: stopped after K = {K} at {time.time()-T0:.0f} s (cap {cap:.0f} s)\n'); break
