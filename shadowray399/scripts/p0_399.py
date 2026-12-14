"""Build 399 P0: premise checks for the 2^8 shadow ray, all exact.
P0.1 sign: for 2^n in C3 with D trits, 3^D - 2^(n+1) - 1 = 2 * sum_{z in Z} 3^z >= 0, > 0 iff |Z| >= 1 (identity + brute n <= 3000).
P0.2 clocks: for each L, v2(3^L - 1), o_L = order of 2 mod the odd part, and whether the ray n = 8 mod R can shadow 256 mod 3^L - 1.
     2-adic camouflage: 2^n = 256 mod 2^v needs v <= 8 (n > 8 makes 2^n = 0 mod 2^9); v2(3^L - 1) = v2(L) + 2 for even L.
P0.3 residue 216 vs 0: on the exact ray (2^n = 256 mod 3^L - 1) the plain mirror residue of Sigma = sum 3^z is
     (3^D - 1)/2 - 256 mod 3^L - 1, a function of e = D mod 2L; list it, check it is never 0, find 108 (2 Sigma = 216) at e = 6.
P0.4 positive-multiple lemma (carry-drop to [1, M]): a positive multiple of 3^L - 1 needs >= 2L powers of 3 (exponents mod L);
     exhaustive minimum-token search for L = 1..6 plus S3(k M) >= 2L for k <= 20000 at L = 72.
P0.5 M_ray(L) = lcm(R, o_L) for every shadow-capable L and the joint lcm."""
import sys, json, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/mnt/project-files/carryjump371/scripts')
from lib341 import factor_3L, ord2, lcm, S3
from math import gcd
RAW = '/mnt/project-files/shadowray399/raw'
out = []; say = lambda s: (out.append(s), print(s, flush=True))
def isC3(x):
    while x:
        x, d = divmod(x, 3)
        if d == 2: return False
    return True
def ntrits(x):
    D = 0
    while 3 ** D <= x: D += 1
    return D
# P0.1
ok = 0; c3 = []
for n in range(0, 3001):
    x = 2 ** n; D = ntrits(x)
    if not isC3(x): continue
    c3.append(n); Z = [z for z in range(D) if (x // 3 ** z) % 3 == 0]
    lhs = 3 ** D - 2 ** (n + 1) - 1; rhs = 2 * sum(3 ** z for z in Z)
    assert lhs == rhs and (lhs > 0) == (len(Z) >= 1); ok += 1
say(f'P0.1 PROVED identity (x in C3, D trits => (3^D-1)/2 = x + sum_{{z in Z}} 3^z, so 3^D - 2x - 1 = 2 sum 3^z >= 0); '
    f'brute n <= 3000: 2^n in C3 only for n = {c3}; identity holds on all {ok}; 2^8: D = 6, Z = {{3,4}}, 3^6 - 513 = {3**6 - 513} = 2*108')
x = 256; D15 = 15; Z15 = (3, 4, 6, 7, 8, 9, 10, 11, 12, 13, 14)
say(f'     padded spine D = 15: 3^15 - 513 - 2*sum_A11 3^z = {3**15 - 513 - 2 * sum(3**z for z in Z15)} (exact solution with |Z| = 11, n = 8)')
# P0.2
R = 1596218129234820
assert R == lcm(70607251260, 27032094180)
Ls = [72, 78, 84, 90, 96, 108, 120, 144, 128]
orders = {}
for L in Ls:
    t = time.time(); F = factor_3L(L); v2 = F.get(2, 0); oL, _ = ord2(F); M = 3 ** L - 1
    shadow = v2 <= 8
    # exact check on the ray: 2^n = 256 mod M for n = 8 + lcm(R, oL) (smallest n > 8 on the sub-ray)
    nn = 8 + lcm(R, oL); z = (pow(2, nn, M) - 256) % M
    orders[L] = dict(v2=v2, oL=oL, lifts=lcm(R, oL) // R, MrayL=lcm(R, oL), shadow=shadow, check_zero=(z == 0))
    say(f'P0.2 L = {L}: v2(3^L-1) = {v2} (v2(L)+2 = {(L & -L).bit_length() + 1}), o_L = {oL}, lifts over R-ray = {lcm(R, oL)//R}, '
        f'shadow-capable {shadow}; 2^n - 256 = 0 mod 3^L-1 at n = 8 + lcm(R, o_L): {z == 0}  [{time.time()-t:.1f}s]')
    assert (z == 0) == shadow
json.dump({str(k): v for k, v in orders.items()}, open(f'{RAW}/orders399.json', 'w'))
# P0.3
for L in [72, 78, 84, 90, 96, 108, 120, 144]:
    M = 3 ** L - 1; res = [((3 ** e - 1) // 2 - 256) % M for e in range(2 * L)]
    # period check: (3^(e+2L) - 1)/2 = (3^e - 1)/2 mod M
    assert all(((3 ** (e + 2 * L) - 1) // 2 - (3 ** e - 1) // 2) % M == 0 for e in range(0, 2 * L, 7))
    assert ((3 ** (6 + L) - 1) // 2 - (3 ** 6 - 1) // 2 - (M // 2)) % M == 0
    s3 = [S3(r) for r in res]; zero = [e for e in range(2 * L) if res[e] == 0]
    say(f'P0.3 L = {L}: plain ray residue Sigma mod 3^L-1 over e = D mod 2L: zeros {zero}; at e = 6: Sigma = {res[6]}, 2 Sigma = {2*res[6]}, S3 = {s3[6]}; '
        f'at e = 6 + L: S3 = {s3[6+L]} (= 108 + (3^L-1)/2); min S3 over e = {min(s3)} at e = {[e for e in range(2*L) if s3[e] == min(s3)][:6]}')
# P0.4
for L in range(1, 7):
    M = 3 ** L - 1; best = None
    # minimum number of tokens 3^x (x mod L) summing to a positive multiple of M: BFS over residues with token count
    from collections import deque
    dist = {0: 0}; dq = deque([0]); found = None
    INF = 10 ** 9; dpos = {}
    # state = residue mod M, tracking 'positive' by requiring >= 1 token: run BFS from each single token
    seen = {}
    dq = deque()
    for x in range(L): r = pow(3, x, M) % M; seen[r] = min(seen.get(r, INF), 1); dq.append(r)
    while dq:
        r = dq.popleft()
        if r == 0: continue
        for x in range(L):
            s = (r + pow(3, x, M)) % M
            if s not in seen: seen[s] = seen[r] + 1; dq.append(s)
    say(f'P0.4 L = {L}: min tokens for a positive multiple of 3^L-1 = {seen.get(0)} (2L = {2*L})')
    assert seen.get(0) == 2 * L
L = 72; M = 3 ** L - 1
mn = min(S3(k * M) for k in range(1, 20001))
say(f'P0.4 L = 72: min_k<=20000 S3(k (3^72-1)) = {mn} (2L = 144)'); assert mn == 144
# P0.5
sh = [L for L in orders if orders[L]['shadow']]
J = R
for L in sh: J = lcm(J, orders[L]['oL'])
say(f'P0.5 M_ray(joint over shadow-capable {sh}) = {J} ({len(str(J))} digits), = R * {J // R}')
open(f'{RAW}/P0.txt', 'w').write('\n'.join(out) + '\n')
