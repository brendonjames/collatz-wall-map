# Build 544: independent completeness check of the packed join. A plain sorted-list meet-in-the-middle in Python big integers
# lists EVERY corner r < 2^Bexp of F_K = {(r0 + sum eps_t D_t) mod 2^n}, and the set is compared with the engine's hit set.
# usage: python3 -I -B complete544.py ENGINE K Bexp
import sys, subprocess, bisect
e3, e7 = 5, 9
eng, K, Bexp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); NL = 4 if '544' in eng else 3
n = 3*K - 1; M = 1 << n; r0 = (-e3) % M
D = [(-(e7 - e3) * 8**t * pow(9, -(t + 1), M)) % M for t in range(K - 1)]
H = min(30, (K - 1)//2); L = K - 1 - H
def subset_sums(gens):
    s = [0]
    for d in gens: s = s + [(x + d) % M for x in s]
    return s          # index = mask
low = subset_sums(D[:L]); high = subset_sums(D[L:])
hs = sorted((v, i) for i, v in enumerate(high)); hv = [v for v, _ in hs]
W = 1 << Bexp; ref = set()
for lm, a in enumerate(low):
    a = (a + r0) % M; t = (-a) % M           # need b in [t, t + W) mod M
    for lo_, hi_ in ((t, min(t + W, M)), (0, max(0, t + W - M))):
        i = bisect.bisect_left(hv, lo_)
        while i < len(hv) and hv[i] < hi_:
            ref.add(((a + hv[i]) % M, lm | (hs[i][1] << L))); i += 1
def limbs(x): return ' '.join(format((x >> (64*i)) & (2**64 - 1), 'x') for i in range(NL))
BB = min(28, H - 2)
inp = f'{K} {H} {Bexp}\n{limbs(r0)}\n' + '\n'.join(limbs(d) for d in D) + '\n'
res = subprocess.run([eng, '58', str(BB)], input=inp, capture_output=True, text=True, check=True)
got = []
for ln in res.stdout.split('\n'):
    if ln.startswith('H '):
        _, rh, lm, hm = ln.split(); got.append((int(rh, 16), int(lm, 16) | (int(hm, 16) << L)))
gs = set(got)
print(f'COMPLETE {eng.split("/")[-1]} K {K} Bexp {Bexp} L {L}: reference corners {len(ref)}, engine hits {len(got)} (distinct {len(gs)}), missing {len(ref - gs)}, extra {len(gs - ref)}, duplicated {len(got) - len(gs)}, min-corner agrees {min(ref)[0] == min(gs)[0] if gs else False}')
