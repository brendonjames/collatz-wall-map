"""Build 343 controls (exact)."""
import collections, subprocess
from fractions import Fraction as Fr
out = open('/mnt/project-files/coinmix343/raw/CTRL.txt', 'w')
def say(s=''): print(s, flush=True); out.write(s + '\n')
def law(mach, m, rho):
    p = collections.defaultdict(Fr)
    for line in open(f'/mnt/project-files/coinmix343/raw/H_{mach}.txt'):
        q = line.split()
        if q[0] == 'C' and int(q[1]) == m: p[int(q[3])] += int(q[4]) * rho**int(q[2])
    Z = sum(p.values()); return {c: v / Z for c, v in p.items()}, Z
S2 = lambda c: bin(c).count('1')
say('B5 (b = 2, coin in {0,1}): ratio = (1+rho)(p0 + rho p1) < 1  <=>  p0 < (1/(1+rho) - rho)/(1 - rho)  (= 1/3 at rho = 1/2)')
for m in (12, 20, 28):
    p, Z = law('B5', m, Fr(1, 2)); Z1 = law('B5', m + 1, Fr(1, 2))[1] if m < 28 else None
    r = Fr(3, 2) * sum(v * Fr(1, 2)**S2(c) for c, v in p.items())
    say(f'  m={m}: p0={float(p.get(0,0)):.4f} (threshold 1/3) ratio={float(r):.4f} (9/8 = 1.125){"" if Z1 is None else "  exact vs Z ratio: " + str(Z1 / Z == r)}  -> supercritical, the threshold correctly FAILS')
say('B53 (b = 4, coin in 0..7, children c, c+8): ratio = (1+rho) E[rho^S2(c)], uniform-coin value 81/128 at rho = 1/2')
for m in (12, 16, 20):
    p, Z = law('B53', m, Fr(1, 2)); Z1 = law('B53', m + 1, Fr(1, 2))[1] if m < 20 else None
    r = Fr(3, 2) * sum(v * Fr(1, 2)**S2(c) for c, v in p.items())
    say(f'  m={m}: coin law=({", ".join(f"{float(p.get(c,0)):.3f}" for c in range(8))}) ratio={float(r):.4f} (81/128 = {81/128:.4f}){"" if Z1 is None else "  exact: " + str(Z1 / Z == r)}')
say('Negative ghosts: the IMAGE -5 (resp. -9) has coin (3 - z) mod 4 = 0, but the NODE 8^m - 5 (resp. 8^m - 9) has image 9^m - 5 (9^m - 9) = 0 mod 4, coin 3')
def R(y):  # B32 relay step (exact integer)
    return (9 * y + 5) // 8 if y % 8 == 3 else (9 * y + 9) // 8
bad = 0
for g in (5, 9):
    for m in range(1, 33):
        y = 8**m - g
        for _ in range(m):
            assert y % 4 == 3; y = R(y)
        if y != 9**m - g or (3 - y) % 4 != 3: bad += 1
say(f'  m = 1..32, both ghosts: image = 9^m - g and coin = 3: {64 - bad} of 64;  coin of the numbers -5, -9 themselves: {(3 - (-5)) % 4}, {(3 - (-9)) % 4}')
say('  so the ghost word is the free coin 0 at the 2-adic limit, but every finite node on it pays the expensive coin 3 (t = 7, cost 3)')
say('Free relays of length k: residues z mod 2^(3k+2) that relay k more steps with t = 0')
for k in (1, 2, 3, 4):
    Mo = 2**(3 * k + 2); cnt = 0
    for z in range(Mo):
        y = z; okk = True
        for _ in range(k):
            if y % 4 != 3: okk = False; break
            y = R(y)
        cnt += okk
    say(f'  k={k}: {cnt} of {Mo} residues = {Fr(cnt, Mo)} (4^-k = {Fr(1, 4**k)})')
say('Halving wire: no odd letter, no admissible digit: the tree is empty past the root, Z_m = 0, the identity reads 0 = (1+rho) 0, X undefined (silent)')
say('Positive ghost B32P: summary lines are in E1 (Cesaro of 2p0 - p3 -> 2/3 from above, proved lower bound holds; z = 7 mod 256 carries 26-28% at rho = 1/2)')
r = subprocess.run(['python3', '-I', '/mnt/project-files/harness294/blindspot_harness.py', '--selftest'], capture_output=True, text=True)
say('harness: ' + r.stdout.strip().splitlines()[-1])
