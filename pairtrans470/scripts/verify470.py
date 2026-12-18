# Build 470 verifier. Writes ONLY pairtrans470/raw/verify.txt. Run from /mnt/project-files with python3 -I -B.
import sys, re, random
from fractions import Fraction as Fr
sys.dont_write_bytecode = True
R = 'pairtrans470/raw/'
res = []
def chk(name, ok, info=''): res.append(f'{"PASS" if ok else "FAIL"}  {name}  {info}')
def rd(f): return open(R + f).read()
def fac(f): return float(re.search(r'FAMILY FACTOR \(kernel, model geometry\) = ([\-\d.]+)', rd(f)).group(1))
def bands(f):
    m = re.search(r'bite ([+\-][\d.]+) .*seesaw ([+\-][\d.]+) .*resonance ([+\-][\d.]+)', rd(f)); return [float(x) for x in m.groups()]
real = open('pairchain432/raw/E_analysis.txt').read()
rB32 = float(re.search(r'E_B32_454000.*?kernel \(continuous phase, closed form\):\s+1 \+ neighbour = ([\d.]+)', real, re.S).group(1))
rB5 = float(re.search(r'E_B5_108252.*?kernel \(continuous phase, closed form\):\s+1 \+ neighbour = ([\d.]+)', real, re.S).group(1))
fB32 = [fac(f'E1_B32_final_s{s}.txt') for s in (1, 2, 3, 4)]; fB5 = [fac(f'E1_B5_final_s{s}.txt') for s in (1, 2, 3, 4)]
mB32 = sum(fB32) / 4; mB5 = sum(fB5) / 4
chk('C1 snapshot-free chain (carry mode) hits 432\'s real-geometry kernel factor within 0.001 (B32)', abs(mB32 - rB32) < 0.001, f'{mB32:.4f} vs {rB32}')
chk('C2 same for B5', abs(mB5 - rB5) < 0.001, f'{mB5:.4f} vs {rB5}')
chk('C3 seed spread below 0.0005 (4 seeds each)', max(fB32) - min(fB32) < 5e-4 and max(fB5) - min(fB5) < 5e-4, f'{fB32} {fB5}')
rb = {}
for name in ('B32_454000', 'B5_108252'):
    m = re.search(rf'E_{name}.*?bite ([+\-][\d.]+) .*?seesaw ([+\-][\d.]+) .*?resonance ([+\-][\d.]+)', real, re.S); rb[name] = [float(x) for x in m.groups()]
b32 = bands('E1_B32_final_s1.txt'); b5 = bands('E1_B5_final_s1.txt')
chk('C4 band shares match 432 within 0.002', all(abs(x - y) < 0.002 for x, y in zip(b32, rb['B32_454000'])) and all(abs(x - y) < 0.002 for x, y in zip(b5, rb['B5_108252'])), f'{b32} vs {rb["B32_454000"]}; {b5} vs {rb["B5_108252"]}')
cB32 = [fac(f'E1_B32_s{s}.txt') for s in (1, 2, 3, 4)]; cB5 = [fac(f'E1_B5_s{s}.txt') for s in (1, 2, 3, 4)]
chk('L1 lethal: the pure fresh-digit (coin) chain misses by > 0.002 on both tubes (the test can fail)', abs(sum(cB32) / 4 - rB32) > 0.005 and abs(sum(cB5) / 4 - rB5) > 0.002, f'{sum(cB32) / 4:.4f}, {sum(cB5) / 4:.4f}')
caps = {c: (fac(f'E1_B32_carry_cap{c}.txt'), fac(f'E1_B5_carry_cap{c}.txt')) for c in (8, 16, 24, 32)}
chk('C5 carry cap 2^8..2^32 all within 0.0007 of the real factors', all(abs(a - rB32) < 7e-4 and abs(b - rB5) < 7e-4 for a, b in caps.values()), str(caps))
# bite-born: PROVED inequality birth space lam/p in bite band iff lam < 1 - 1/p
ok = True
for (p, q, expect) in ((9, 8, False), (5, 4, False), (5, 8, True), (3, 8, True)):
    lam = Fr(p, q); birth = lam / p; b = Fr(1, p) - Fr(1, p * p)
    ok &= ((birth < b) == expect) and ((birth < b) == (lam < 1 - Fr(1, p)))
chk('C6 bite-born iff lam < 1 - 1/p (exact): (9,8), (5,4) no; (5,8), (3,8) yes', ok)
for nm, first in (('BITE58', 4), ('BITE38', 2)):
    a = rd(f'E1_transient_{nm}.txt'); per = [(int(t), float(v)) for t, v in re.findall(r'(\d+):([\-\d.]+)\(n=', a)]
    chk(f'C7 {nm}: per-step factor > 1 from step {first} on (first 12 steps)', all(v > 1 for t, v in per if t >= first) and per[0][1] < 1, str(per[:6]))
# spines
a = rd('E2_spines.txt')
hits = dict(re.findall(r'k0 = (\d+): .*?power-of-2 hits \(t, exponent\): (\[.*?\])', a))
chk('C8 power-of-2 hits: 3 -> 8 (t=2), 5 -> 8 (t=1), 9 -> 32 (t=3), none for 7, 11', hits == {'3': '[(2, 3)]', '5': '[(1, 3)]', '7': '[]', '9': '[(3, 5)]', '11': '[]'}, str(hits))
ok = True
for k0 in (3, 5, 7, 9, 11):
    k = k0
    for t in range(1, 3001):
        k = (3 * k + 1) >> 1 if k & 1 else (3 * k) >> 1
        if k & (k - 1) == 0 and not ((k0, t) in ((3, 2), (5, 1), (9, 3))): ok = False
chk('C9 independent rerun to t = 3000: no other hits', ok)
cert = [int(x) for x in re.findall(r'certified to (\d+) decimals', a)]
chk('C10 K(3), K(5), K(7) certified to >= 15,000 decimals', len(cert) == 5 and min(cert[:3]) >= 15000, str(cert))
# rebuild 400 digits of K(7) independently from T = 3000 and compare
k = 7; T = 3000
for t in range(T): k = (3 * k + 1) >> 1 if k & 1 else (3 * k) >> 1
lo = str(k * 2 ** T * 10 ** 450 // 3 ** T)
K7 = open(R + 'E2_spines_K7.txt').read().strip().replace('.', '')
chk('C11 K(7) prefix rebuilt from an independent T = 3000 bracket (400 digits)', K7[:400] == lo[:400])
cc = re.findall(r'(\d+) bits; .*?\n.*?\n.*?\n.*?chi\^2 vs coin-sum law ([\d.]+), vs uniform ([\d.]+)', a)
chis = [(float(x), float(y)) for _, x, y in cc]
chk('C12 tent law on every spine: chi^2 vs coin-sum < 30, vs uniform > 10,000', len(chis) == 5 and all(x < 30 and y > 1e4 for x, y in chis), str(chis))
xm = re.search(r'cross-check: K\(3\).*?agrees to (\d+)', a); x5 = re.search(r'cross-check: K\(5\).*?agrees to (\d+)', a)
chk('C13 K(3) = (9/4) K(1), K(5) = (27/8) K(1) agree with 436 to > 16,900 digits', int(xm.group(1)) > 16900 and int(x5.group(1)) > 16900)
# lethal: a uniform sequence must be rejected by the coin-sum law test
coin = [float(x) for x in re.search(r'coin-sum law, tenths of \[0, 1\): (.*)', a).group(1).split()]
rng = random.Random(470); n = 99800; h = [0] * 10
for _ in range(n): h[int(rng.random() * 10)] += 1
chi = sum((h[b] - n * coin[b]) ** 2 / (n * coin[b]) for b in range(10))
chk('L2 lethal: a uniform sequence fails the coin-sum test', chi > 1e4, f'chi^2 {chi:.0f}')
nf = sum(1 for r in res if r.startswith('FAIL'))
res.append(f'TOTAL {len(res) - nf}/{len(res)} PASS')
open(R + 'verify.txt', 'w').write('\n'.join(res) + '\n'); print('\n'.join(res))
