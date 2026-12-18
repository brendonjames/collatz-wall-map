"""Build 464 verifier -> halfk23full_464/raw/verify.txt only. Run: python3 -I -B verify464.py"""
import sys, re, random
sys.dont_write_bytecode = True
from fractions import Fraction as Fr
D = '/mnt/project-files/halfk23full_464'
out = []; nok = nall = 0
def chk(name, ok, info=''):
    global nok, nall; nall += 1; nok += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name} {info}')
def table(txt):
    return {int(w): (int(i), int(n), int(h), b.strip()) for w, i, n, h, b in re.findall(r'^w (\d+) ints (\d+) nodes (\d+) Hcell (\d+) champ_bits([\d ]*)', txt, re.M)}
ref = table(open('/mnt/project-files/sparsehalf387/raw/E1_halfopen_K22.txt').read())
k20 = table(open(D + '/raw/E1_regress_K20.txt').read())
chk('E1 regression: the new engine at K = 20 equals 387 (ints, nodes, H, least champion) for every w <= 20', all(k20[w] == ref[w] for w in range(1, 21)))
full = open(D + '/raw/E2_K23_full.txt').read(); k23 = table(full)
chk('E2: K = 23 run completed every one of the 4255 weight-8 tasks, none skipped', 'tasks 4255 completed 4255' in full and 'SKIPPED' not in full)
chk('E2: K = 23 run equals 387 for every w <= 22 (ints, nodes, H, champion)', all(k23[w] == ref[w] for w in range(1, 23)))
chk('E2: weight-23 integers = 387\'s nodes(22) = 61,934,488,325', k23[23][0] == ref[22][1] == 61934488325)
champ = list(map(int, k23[23][3].split()))
chk('E2: H(23) = 258, champion = 438\'s witness (22-champion + bit 252)', k23[23][2] == 258 and champ == list(map(int, ref[22][3].split())) + [252])
hist = list(map(int, re.search(r'^hist w 23:(.*)$', full, re.M).group(1).split()))
chk('E2: the weight-23 depth histogram ends at 258 with exactly one integer there, and sums to 61,934,488,325', len(hist) - 1 == 258 and hist[258] == 1 and sum(hist) == 61934488325, f'top counts {hist[-4:]}')
# independent exact cell walk (Python big integers), 387's rules, half-open
def T_of(k0):
    k, B, t = k0, 1, 0
    while True:
        Dd = 1 << (t + 1); e = k & 1
        if e and 3 * B <= Dd: return t + 1
        B = min(3 * B - (Dd if e else 0), Dd); k = (3 * k + e) >> 1; t += 1
c = sum(1 << b for b in champ)
chk('E2: independent Python walk of the champion gives T = 258; dropping bit 252 gives 253', T_of(c) == 258 and T_of(c - (1 << 252)) == 253)
# independent enumeration for K <= 9 (Python) vs the engine's table
def enum(K):
    ints = {w: 0 for w in range(1, K + 1)}; nodes = dict(ints); H = dict(ints)
    def dfs(r, w, tb):
        T = T_of(r); ints[w] += 1; nodes[w] += max(0, T - 1 - tb); H[w] = max(H[w], T)
        if w < K:
            for a in range(tb + 1, T): dfs(r + (1 << a), w + 1, a)
    dfs(1, 1, 0); return ints, nodes, H
ints, nodes, H = enum(9)
chk('E1: brute-force Python enumeration (K <= 9) equals the engine table', all((ints[w], nodes[w], H[w]) == k23[w][:3] for w in range(1, 10)))
# lethal control: a wrong letter-0 rule (no cap at D) must change the counts
def T_bad(k0):
    k, B, t = k0, 1, 0
    while t < 400:
        Dd = 1 << (t + 1); e = k & 1
        if e and 3 * B <= Dd: return t + 1
        B = 3 * B - (Dd if e else 0); k = (3 * k + e) >> 1; t += 1
    return t
chk('CONTROL (lethal): dropping the cap B <= D changes T on the champion or on small integers', any(T_bad(x) != T_of(x) for x in [c] + list(range(1, 400, 2))))
# P0
P0 = open(D + '/raw/P0_chain.txt').read()
g463 = re.search(r'g prefix: (\d+)', open('/mnt/project-files/detour17_463/raw/E1_scan_2e5.txt').read()).group(1)
dig = re.search(r'digits a_j: (\d+)', P0).group(1)
chk('P0 weld: the chain digits from 1/2 are exactly the greedy word g of 430/463', dig == g463[:len(dig)], dig[:30])
cval = float(re.search(r'C\(1/2\) = 3/M = ([\d.]+)', P0).group(1))
cstr = re.search(r'C\(1/2\) = 3/M = ([\d.]+)', P0).group(1)
from decimal import Decimal, getcontext; getcontext().prec = 60
COPEN = Decimal('1.5510451884476980917398850568327420638330696181178858210882586373804522')
chk('P0: C(1/2) = 3/M equals the long-standing c_open to 1e-25 (438 depth-50 truncation was 8e-9 high)', abs(Decimal(cstr) - COPEN) < Decimal('1e-25'), cstr)
chk('P0: renewal recursion = direct word counts (n <= 60); every birth to weight 19 is on the chain', 'n <= 60: True' in P0 and P0.count('off-chain births 0') == 3)
R = open(D + '/raw/P0_rooms.txt').read()
chk('P0: the birth census reproduces 387\'s node counts (w <= 18) and 438\'s 34 rooms at weight 14', 'for every w <= 18: True' in R and 'births of weight 14: 2361434 births, 34 distinct rooms' in R)
open(D + '/raw/verify.txt', 'w').write('\n'.join(out) + f'\n{nok}/{nall} PASS\n'); print('\n'.join(out)); print(f'{nok}/{nall} PASS')
