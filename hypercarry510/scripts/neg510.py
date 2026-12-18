# Build 510 E2: the negative side of the hull lemma. For each K, the least s > 9 such that the NEGATIVE integer -s free-runs K steps,
# found with Build 508's sorted-window join (/tmp/mitmcube508) aimed at the top window [2^n - B, 2^n) of the cube, every hit re-checked in Python.
import sys, subprocess, math
e3, e7 = 5, 9
def step(y): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, cap=10**4):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(3))
Kmin, Kmax, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
f = open(out, 'w')
for K in range(Kmin, Kmax + 1):
    n = 3*K - 1; M = 1 << n
    D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
    Hh = min(26, (K - 1) // 2); c = 3
    while True:
        Bexp = min(2*K + c, n - 1); B = 1 << Bexp
        r0 = (-e3 + B) % M
        inp = f'{K} {Hh} {Bexp}\n{limbs(r0)}\n' + '\n'.join(limbs(d) for d in D) + '\n'
        res = subprocess.run(['/tmp/mitmcube508'], input=inp, capture_output=True, text=True, check=True)
        ss = []
        for ln in res.stdout.split('\n'):
            if not ln.startswith('H '): continue
            r = (int(ln.split()[1], 16) - B) % M; s = M - r
            assert freerun(-s, K) >= K
            ss.append(s)
        ss.sort(); rest = [s for s in ss if s not in (5, 9)]
        if len(rest) >= 2 or Bexp == n - 1: break
        c += 3
    ghosts = sorted(set(ss) & {5, 9})
    line = f'K {K} ghosts {ghosts} least_s {rest[0]} log2s/K {math.log2(rest[0])/K:.4f} second {rest[1] if len(rest)>1 else -1} freerun(-s) {freerun(-rest[0])}'
    print(line, flush=True); f.write(line + '\n')
