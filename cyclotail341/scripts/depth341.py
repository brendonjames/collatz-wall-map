"""Build 341 E1/E2: W(L, k) for every 3-adic depth k, and the joint 54 + 72 table.
W(L, k) = min S3(2^n mod (3^L - 1)) over n = 0 mod 2*3^k (n >= v2(3^L - 1)).  Counts grow like 3^(v3(ord) - k)."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(__file__)); from lib341 import *
R = '/mnt/project-files/cyclotail341/raw/'
T9 = [S3(r) for r in range(3**9)]
def s3(x):
    s = 0
    while x: x, r = divmod(x, 19683); s += T9[r]
    return s
out = open(R + 'E1_depth.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
def table(L, k, cap=60_000_000):
    F = factor_3L(L); o, _ = ord2(F); M = 3**L - 1; g = gcd(o, 2 * 3**k); C = o // g
    if C > cap: return None
    X = pow(2, o, M); st = pow(2, g, M); mn = 10**9; arg = None; low = 0
    for t in range(C):
        s = s3(X)
        if s < mn: mn, arg = s, o + g * t
        X = X * st % M
    return C, mn, arg % o
say('W(L, k): least ternary digit sum of 2^n mod (3^L - 1) over n = 0 mod 2*3^k   [count of n-classes]')
for L, ks in ((18, range(0, 4)), (36, range(0, 7)), (54, range(0, 6)), (72, range(6, 13))):
    row = []
    for k in ks:
        r = table(L, k)
        if r: row.append(f'k={k}: W={r[1]} [{r[0]}] (n = {r[2]} mod ord)')
        else: row.append(f'k={k}: (too many classes)')
    say(f'  L = {L}: ' + ';  '.join(row))
# joint 54 + 72 at k = 12
say('\nJoint table: n = 0 mod 2*3^12, both S3(2^n mod 3^54 - 1) and S3(2^n mod 3^72 - 1) must be <= w (and 3^36 - 1 is implied by 72).')
F54 = factor_3L(54); o54, _ = ord2(F54); F72 = factor_3L(72); o72, _ = ord2(F72)
M54, M72 = 3**54 - 1, 3**72 - 1; g = 2 * 3**12
lc = lcm(o54, o72); lifts = lc // o72
say(f'  ord54 = {o54}, ord72 = {o72}, lcm = {lc}; each 72-class lifts to {lifts} classes mod lcm')
# collect 72 classes sorted by S3
X = pow(2, o72, M72); st = pow(2, g, M72); cls = []
for t in range(o72 // g):
    cls.append((s3(X), o72 + g * t)); X = X * st % M72
cls.sort(); best = 10**9; bestn = None; checked = 0
for s72, n0 in cls:
    if s72 >= best: break
    for u in range(lifts):
        n = n0 + o72 * u; s54 = s3(pow(2, n, M54)); checked += 1
        m = max(s54, s72)
        if m < best: best, bestn = m, (n % lc, s54, s72)
say(f'  joint floor W(54 & 72, k = 12) = {best}  at n = {bestn[0]} mod lcm (S3_54 = {bestn[1]}, S3_72 = {bestn[2]});  {checked} lifted classes examined')
json.dump(dict(joint=best, n=str(bestn[0]), s54=bestn[1], s72=bestn[2]), open(R + 'E1_joint_54_72.json', 'w'))
