"""Build 421 P0: exact orders o_L of 2 modulo the odd part of 3^L - 1 for L in {60, 78, 90, 96, 108, 120}
(2^o = 1 and 2^(o/p) != 1 for every prime p | o, plain pow), lift factors, and a planted-number control of the
carry-drop weight bound at L = 108."""
import sys, json, random
sys.dont_write_bytecode = True
from math import lcm
from sympy import factorint
PF = '/mnt/project-files'
ch = {r[0]: r[1] for r in json.load(open(f'{PF}/raykiller405/raw/P0_cheapL.json'))}
ch[78] = 27032094180
out = []
def say(s): print(s); out.append(s)
for L in (60, 78, 90, 96, 108, 120):
    M = 3 ** L - 1; Mo = M
    while Mo % 2 == 0: Mo //= 2
    o = ch[L]; fo = factorint(o)
    ok = pow(2, o, Mo) == 1 and all(pow(2, o // p, Mo) != 1 for p in fo)
    say(f'L = {L:3d}: o_L = {o} = {dict(fo)}  exact order: {ok}  v2(3^L - 1) = {(M & -M).bit_length() - 1}')
o = {72: 70607251260, 48: 51840, 54: 53003160, 78: 27032094180}
M2 = lcm(*o.values()); say(f'371 modulus lcm(o72, o48, o54, o78) = {M2}')
for L in (60, 90, 108):
    say(f'  lift factor of L = {L} over it: {lcm(M2, ch[L]) // M2}')
# planted control: N = K + 3^13 Y with all trits of N in {0,1}; bound wt(K) + S3(rep_108(N - K)) must not exceed S3(N)
def s3(x):
    s = 0
    while x: x, r = divmod(x, 3); s += r
    return s
rng = random.Random(421); viol = eq = 0; M = 3 ** 108 - 1
for _ in range(3000):
    D = rng.randrange(120, 400); N = sum(3 ** i for i in range(D) if rng.random() < 0.35) + 3 ** D
    K = N % 3 ** 13; r = (N - K) % M or M
    b = s3(K) + s3(r); viol += b > s3(N); eq += b == s3(N)
say(f'planted {{0,1}} control at L = 108: 3000 numbers, bound > true weight: {viol}, equalities: {eq}')
open(f'{PF}/floors50_421/raw/P0.txt', 'w').write('\n'.join(out) + '\n')
