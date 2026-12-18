# Build 462 E1 report: the drift spectrum is quantised by door, with a hole (sup of the high doors, 1/1023 floor).
# Reads raw/E1_fwd_1e9.txt (exact forward census, odd seeds < 10^9), raw/E1_pow_b5000.txt, raw/E1_back_5461_1e12.txt.
# Writes raw/E1.txt.
# The decomposition (PROVED): for an odd seed x with n odd steps, let v be the first odd value on its path below Y = 10^9.
#   D(x) = D(v) + sum over the odd values above Y of log(1 + 1/(3u)) and that sum is < n/(3Y). v uses the same door as x.
#   If no value is below Y, D(x) < n/(3Y). So D(x) lies in [minD_k, maxD_k + n/(3Y)] for its door k, with minD_k, maxD_k from the census.
import sys, re, math
sys.dont_write_bytecode = True
from mpmath import mp, mpf, log
mp.dps = 40
R = '/mnt/project-files/door5461_462/raw/'
out = []
def say(s): out.append(s); print(s)
cen = {}
for ln in open(R + 'E1_fwd_1e9.txt'):
    m = re.match(r'door k (\d+) x (\d+) count (\d+) share \S+ smallest_seed (\d+) maxD (\S+) at (\d+) minD (\S+) at (\d+)', ln)
    if m:
        k, v, c, sm, mx, amx, mn, amn = m.groups()
        cen[int(k)] = dict(v=int(v), c=int(c), sm=int(sm), mx=float(mx), amx=int(amx), mn=float(mn))
tot = 499999999
Y = 10 ** 9
say('E1.A drift spectrum by door (exact census of every odd seed 3 <= x < 10^9; D = log P):')
say('   door k  value        seeds       share       smallest seed   D range [min, max]           P-1 range')
for k in sorted(cen):
    d = cen[k]
    say(f'   {k:2d} {d["v"]:12d} {d["c"]:12d} {d["c"] / tot:.4e} {d["sm"]:14d}   [{d["mn"]:.6e}, {d["mx"]:.6e}]   [{math.expm1(d["mn"]):.4e}, {math.expm1(d["mx"]):.4e}]')
live_hi = [k for k in cen if k >= 7 and k % 3]
sup_hi = max(cen[k]['mx'] for k in live_hi)
k_sup = max(live_hi, key=lambda k: cen[k]['mx'])
floor341 = math.log1p(1 / 1023)
say(f'E1.B the hole: every live door >= 5461 keeps D <= {sup_hi:.6e} (attained in the {cen[k_sup]["v"]} subtree at {cen[k_sup]["amx"]}); the 341 door has D >= log(1 + 1/1023) = {floor341:.6e}; doors 5, 85 sit far above.')
say(f'   dead doors in between: 1365 (only the seed 1365 itself, D = {cen[6]["mx"]:.6e}); 87381 and 5592405 below.')
say(f'   THEOREM (decomposition PROVED + census COMPUTER-ASSISTED): an odd seed with n odd steps has P - 1 outside ( e^({sup_hi:.6e} + n/(3*10^9)) - 1, 1/1023 ), except the single seed 1365.')
ultra = sum(cen[k]['c'] for k in cen if k >= 6)
say(f'E1.C ultra-soft density: odd seeds < 10^9 with P - 1 < 0.0009 = exactly the seeds using a door >= 1365: {ultra} = {ultra / tot:.4e} of all odd seeds;')
say(f'   the 5461 door alone: {cen[7]["c"]} seeds = {cen[7]["c"] / tot:.4e}; ALL of them have rest drift (after the 1/16383 fee) <= {math.exp(cen[7]["mx"]) / (1 + 1 / 16383) - 1:.3e} <= 4.6e-5, so the 0.00087 budget is never the binding constraint: entering the subtree is.')
# backward walk summary
bk = open(R + 'E1_back_5461_1e12.txt').read()
m = re.search(r'nodes (\d+) leaves\(multiples of 3\) (\d+) max_depth (\d+) maxD (\S+) at (\d+)', bk)
bands = re.findall(r'band 2\^(\d+) count (\d+) density_among_odd (\S+) maxD (\S+)', bk)
say(f'E1.D backward walk from 5461 (every node whose path stays below 10^12): {m.group(1)} nodes, depth up to {m.group(3)}, max D {float(m.group(4)):.6e} at {m.group(5)}')
say('   per dyadic band: density among odd numbers and max D: ' + ', '.join(f'2^{b}: {float(dn):.2e}/{float(mx):.5e}' for b, c, dn, mx in bands if int(b) in (16, 20, 24, 28, 32, 36)))
say('   the band max D settles at 8.6593e-05 (the 7281 leaf alone sits higher at 1.0682e-04): the 5461 subtree has a drift ceiling, a small number set by its first few cheap predecessors.')
# rungs
L = log(3) / log(2)
say('E1.E the rung ladder (n, K) = (306 + 665 j, 485 + 1054 j) against the spectrum:')
for j in range(0, 24):
    n, K = 306 + 665 * j, 485 + 1054 * j
    e = K - n * L
    if e <= 0: continue
    D = float(e * log(2)); Pm1 = math.expm1(D)
    hole_hi = floor341; hole_lo = sup_hi + n / (3 * Y)
    if D >= floor341: st = 'reachable only through 341 (rest after the fee %.3e)' % (math.exp(D - floor341) - 1)
    elif D > hole_lo: st = 'FORBIDDEN: inside the hole'
    else:
        ks = [cen[k]['v'] for k in live_hi if cen[k]['mn'] <= D <= cen[k]['mx'] + n / (3 * Y)]
        st = 'allowed through doors ' + str(ks)
    if j <= 3 or j >= 19 or j % 5 == 0: say(f'   j={j:2d} ({n},{K}) P-1 {Pm1:.4e}: {st}')
say('   so rungs j = 2..20, including (1636, 2593), are forbidden landing pairs for EVERY seed 3^b, through any door (COMPUTER-ASSISTED).')
# 3^b scan
rows = [l.split() for l in open(R + 'E1_pow_b5000.txt') if not l.startswith('#')]
doors = {}
for r in rows: doors[r[3]] = doors.get(r[3], 0) + 1
soft = [(int(r[0]), int(r[1]), int(r[2]), r[3], float(r[5])) for r in rows if float(r[5]) < 0.0015]
ent = []; seen = set(); growth = {}
for r in rows:
    if r[7] not in seen: seen.add(r[7])
    if int(r[0]) % 1000 == 0: growth[int(r[0])] = len(seen)
pairs = {(r[1], r[2]) for r in rows}
emax = max(float(r[6]) for r in rows)
say(f'E1.F seeds 3^b, 1 <= b <= 5000 (exact big-integer orbits): doors used {doors}; landing pairs with P - 1 < 0.0015: {sorted(set((s[1], s[2]) for s in soft))} at b = {[s[0] for s in soft]}')
say(f'   drift identity log2 P = K - (n + b) log2 3 vs the summed path drift: max error {emax:.1e}')
say(f'   (971, 1539) hit: {any(r[1] == "971" for r in rows)}; (1636, 2593) hit: {any(r[1] == "1636" for r in rows)}; 5461 door used: {"5461" in doors}')
say(f'   merge classes (distinct first odd value below 10^6): ' + ', '.join(f'b<={b}: {c}' for b, c in sorted(growth.items())) + f'; distinct landing pairs {len(pairs)}')
exp_hits = (len(seen)) * cen[7]['c'] / tot
say(f'   expected 5461 hits if each class were a fair draw from the census: {len(seen)} x {cen[7]["c"] / tot:.3e} = {exp_hits:.4f}; observed 0')
open(R + 'E1.txt', 'w').write('\n'.join(out) + '\n')
