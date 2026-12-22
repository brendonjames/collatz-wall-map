# Build 544 E2 driver: feeds the B_{3,2} cube generators to the 4-limb packed join (scripts/mitm544.c -> /tmp/mitm544),
# or to Build 520's 3-limb engine (/tmp/mitm520) for regression. Every returned corner is re-checked exactly in Python big
# integers: it must be the cube corner of its switch mask AND really free-run K steps with that letter word.
#
# Read-off (the "deep window"): the free-run condition for K steps depends only on y mod 2^(3K-1), so the corners of F_K
# below 2^Bexp are EXACTLY the positive integers y < 2^Bexp that free-run >= K steps. Hence for every K' >= K:
#     m_K' = least listed corner with freerun >= K',  certified whenever that corner exists (it is < 2^Bexp by construction).
#
# usage: python3 -I -B ladder544.py ENGINE Hh Bexp out.txt K1 [K2 ...]
import sys, subprocess, time, math, json
e3, e7 = 5, 9
eng = sys.argv[1]; Hh = int(sys.argv[2]); BexpArg = int(sys.argv[3]); out = sys.argv[4]; Ks = [int(a) for a in sys.argv[5:]]
NL = 4 if '544' in eng else 3
def step(y): return (9*y + e3)//8 if y % 8 == 3 else (9*y + e7)//8
def freerun(y, cap=10**6):
    k = 0
    while k < cap and y % 4 == 3: y = step(y); k += 1
    return k
def gens(K):
    n = 3*K - 1; M = 1 << n
    D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
    return n, M, (-e3) % M, D
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(NL))
f = open(out, 'a')
for K in Ks:
    n, M, r0, D = gens(K)
    assert n <= 64*NL, f'K = {K} needs {n} bits > {64*NL}'
    H = min(Hh, (K - 1)//2); L = K - 1 - H
    BB = min(28, H - 2); args = [eng, '58', str(BB)]
    Bexp = min(BexpArg, n)
    inp = f'{K} {H} {Bexp}\n{limbs(r0)}\n' + '\n'.join(limbs(d) for d in D) + '\n'
    t = time.time(); res = subprocess.run(args, input=inp, capture_output=True, text=True, check=True); dt = time.time() - t
    if 'HIT BUFFER FULL' in res.stderr: raise SystemExit('hit buffer full: lower Bexp')
    lines = res.stdout.split('\n'); head = lines[0]; hits = []
    for ln in lines[1:]:
        if not ln.startswith('H '): continue
        _, rh, lm, hm = ln.split(); r = int(rh, 16); mask = int(lm, 16) | (int(hm, 16) << L)
        assert r < (1 << Bexp)
        assert (r0 + sum(D[t] for t in range(K - 1) if mask >> t & 1)) % M == r, 'not a cube corner of its mask'
        y = r; word = 0
        for t in range(K):
            assert y % 4 == 3, 'corner does not free-run K steps'
            if t < K - 1 and y % 8 == 7: word |= 1 << t
            y = step(y)
        assert word == mask, 'letter word != switch mask'
        hits.append((r, mask))
    hits.sort()
    assert len(set(h[0] for h in hits)) == len(hits)
    fr = [freerun(r) for r, _ in hits]
    rec = {'K': K, 'n': n, 'Bexp': Bexp, 'ncorners': len(hits), 'head': head, 'wall': round(dt, 1), 'ladder': {}}
    Kp = K
    while True:
        idx = [i for i in range(len(hits)) if fr[i] >= Kp]
        if not idx: break
        i0 = idx[0]; m, mask = hits[i0]
        word = ''.join('1' if mask >> t & 1 else '0' for t in range(K - 1))
        later = [hits[i][0] for i in idx[1:3]]
        rec['ladder'][Kp] = {'m': str(m), 'log2m': round(math.log2(m), 4), 'freerun': fr[i0], 'rank_in_F_K': i0 + 1,
                             'r2': str(later[0]) if later else None, 'nbelow_Bexp': len(idx), 'word_first_K-1': word}
        Kp += 1
    line = json.dumps(rec)
    print(line, flush=True); f.write(line + '\n'); f.flush()
