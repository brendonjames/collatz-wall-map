"""p0_346.py: P0 checks for Build 346.
P0.1 (a) the t = 2,364,280 last survivor's xi against the frozen-hull digits; (b) the exact orbit of the truncated xi***:
     x_t = xi (9/8)^t / 8 must avoid the gap ninth (4/9, 5/9) for every t the digits can certify, and the eight allowed ninths
     should each hold about 1/8 of the steps.
P0.2 the piece-length renewal operator in exact rationals: for random rational L and gap width g, integrate over the phase u
     exactly (the daughter lengths are piecewise linear in u) and check E[total width] = L(1-g) and E[count] = 1 + L - g."""
import sys, random, math
from fractions import Fraction as Fr
sys.set_int_max_str_digits(0)
R = '/mnt/project-files/windowtube330/raw/'
out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.append(s)
L3 = open(R + 'E1_lastsurvivor_xi.txt').read().split('\n'); last = L3[2].strip()
h3 = open(R + 'E1_xi3_digits.txt').read().split('\n'); hull = [l for l in h3 if l and l[0].isdigit()][0].strip()
m = 0
while m < min(len(last), len(hull)) and last[m] == hull[m]: m += 1
P('P0.1a last-survivor xi (%d chars) vs frozen-hull xi*** (%d chars): agree on %d chars' % (len(last), len(hull), m))
ip, fp = last.split('.'); D = len(fp); X = int(ip + fp)          # xi = X / 10^D (truncated)
# fixed point: Y_t = floor(x_t 2^F) with F = 3.32 D bits; Y_(t+1) = floor(9 Y_t / 8). Each step truncates < 1 unit and the error is
# amplified by 9/8 per step, so |x_t 2^F - Y_t| < 8 (9/8)^t + (xi truncation 10^-D 2^F (9/8)^t / 8). Certify while that is < 2^(F-64).
F = int(D * math.log2(10)) - 8
Y = (X << F) // (8 * 10 ** D); MASK = (1 << F) - 1
Tcert = int((F - 64 - 4) / math.log2(9 / 8)); bins = [0] * 9; seg = []; segb = [0] * 9; bad = None; mindist = 1.0
t = 0; SEG = 20000
while t <= Tcert:
    fr = Y & MASK; b = (9 * fr) >> F; bins[b] += 1; segb[b] += 1
    if b == 4 and bad is None: bad = t
    d = min(abs(9 * fr - 4 * (1 << F)), abs(9 * fr - 5 * (1 << F))) >> (F - 40)
    if d / 2 ** 40 / 9 < mindist: mindist = d / 2 ** 40 / 9
    t += 1
    if t % SEG == 0: seg.append(segb); segb = [0] * 9
    Y = (9 * Y) >> 3
    if t % 50000 == 0: print('  ... t =', t, flush=True)
P('P0.1b orbit of xi*** (%d digits, fixed point with %d fraction bits, error < 2^-64 throughout) for t = 0..%d: first visit to the gap ninth: %s; closest approach to a gap edge %.3e' % (D, F, Tcert, bad, mindist))
tot = sum(bins); P('      ninth occupancy over all %d steps:' % tot, ' '.join('%d:%.4f' % (k, bins[k] / tot) for k in range(9)))
dev = max(abs(seg[i][k] / SEG - 1 / 8) for i in range(len(seg)) for k in range(9) if k != 4)
P('      %d segments of %d steps: every allowed ninth within %.4f of 1/8 (max deviation over all segments)' % (len(seg), SEG, dev))
# P0.2 exact phase integrals
def daughters(L, g, u):
    a1 = max(Fr(0), min(u + L, Fr(1)) - max(u, g)); a2 = max(Fr(0), u + L - max(u, 1 + g)); return [x for x in (a1, a2) if x > 0]
def exact_moments(L, g):
    bps = sorted(set([Fr(0), Fr(1)] + [x for x in (g, g - L, 1 - L, 1 + g - L) if 0 < x < 1]))
    W = C = Fr(0)
    for u0, u1 in zip(bps, bps[1:]):
        # daughters are linear on (u0, u1): integrate by the midpoint rule (exact for linear) and count by the midpoint (constant count)
        mid = (u0 + u1) / 2; ds = daughters(L, g, mid); C += len(ds) * (u1 - u0); W += sum(ds) * (u1 - u0)
    return W, C
rng = random.Random(346); badW = badC = 0; n = 0
for (p, q) in ((9, 8), (5, 4), (3, 2)):
    g = Fr(1, p); lam = Fr(p, q)
    for _ in range(2000):
        l = Fr(rng.randrange(1, 10 ** 6), 10 ** 6) * (1 - g); L = lam * l; W, C = exact_moments(L, g); n += 1
        badW += W != L * (1 - g); badC += C != 1 + L - g
P('P0.2 exact phase integrals, %d random rational lengths on (9,8), (5,4), (3,2): E[width] = L(1-g) failures %d, E[count] = 1 + L - g failures %d' % (n, badW, badC))
for (p, q) in ((9, 8), (5, 4), (3, 2)):
    g = Fr(1, p); lam = Fr(p, q); P('     (%d,%d): lam(1-g) = %s (critical), split threshold g/lam = q/p^2 = %s = %.6f, stationary mean mu* = g/lam = %s' % (p, q, lam * (1 - g), g / lam, float(g / lam), g / lam))
open('/mnt/project-files/tuberenewal346/raw/P0.txt', 'w').write('\n'.join(out) + '\n')
