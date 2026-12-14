"""Build 405 E2.2 / E2.3: the all-k contiguous-padding exclusion, and the zero-carry / one-carry CRT audit on the joint 2^8 shadow ray
(L in {48, 54, 60, 72, 78}).  Exact integer arithmetic throughout."""
import json, math
from math import lcm, gcd
from itertools import combinations
R = '/mnt/project-files/raykiller405/raw/'
out = open(R + 'E2_padding.txt', 'w')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s, flush=True); out.write(s + '\n')
def v(x, p):
    k = 0
    while x % p == 0: x //= p; k += 1
    return k
f = json.load(open(R + 'P0_fact.json')); LS = [48, 54, 60, 72, 78]
o = {L: int(f[str(L)]['order']) for L in LS}
Rray = 1
for L in LS: Rray = lcm(Rray, o[L])
say(f'joint shadow ray: n = 8 mod R, R = lcm(o_48, o_54, o_60, o_72, o_78) = {Rray} ({len(str(Rray))} digits); v2(R) = {v(Rray, 2)}, v3(R) = {v(Rray, 3)}')
say(f'  premise check: 257 | 3^16 - 1? {(3**16 - 1) % 257 == 0}  (3^16 - 1 = 2^6*5*17*41*193). ord_257(3) = 256, so 257 | 3^L - 1 only when 256 | L: never for L <= 255.')
say(f'  what IS true: v2(o_48) = {v(o[48], 2)} >= 4, so 16 | n - 8 on the joint ray (via 2^n mod 17*97*193*..., not via 257).  2^16 - 1 = 3*5*17*257, so 257 | 2^(n-8) - 1.')
# lemma
say('LEMMA (all-k padding exclusion, PROVED). If 16 | n - 8 (n > 8) then for no k >= 0, D > 13 + k:  2^9 (2^(n-8) - 1) = 3^(13+k) (3^(D-13-k) - 1).')
say('  Proof: m = D-13-k >= 1. v2(LHS) = 9 (2^(n-8)-1 is odd). v2(3^m - 1) = 1 for m odd, 2 + v2(m) for m even, so v2(m) = 7.')
say('  257 | 2^16 - 1 | 2^(n-8) - 1 | RHS/3^(13+k), so 257 | 3^m - 1, so ord_257(3) = 256 | m, so v2(m) >= 8. Contradiction. QED')
bad = sum(1 for m in range(1, 20001) if v(3**m - 1, 2) != (1 if m % 2 else 2 + v(m, 2)))
say(f'  check v2(3^m - 1) = [m odd] 1 / 2 + v2(m): m = 1..20000, {bad} failures; ord_257(3) = {next(k for k in range(1, 257) if pow(3, k, 257) == 1)}; ord_257(2) = {next(k for k in range(1, 257) if pow(2, k, 257) == 1)}')
# unconditional brute: 2^n - 256 = 3^(13+k) (3^m - 1)/2 for any n <= 20000 (not only on the ray)
hits = []
for n in range(9, 20001):
    N = 2**n - 256; a = v(N, 3)
    if a < 13: continue
    rest = N // 3**a * 2 + 1      # = 3^m if a solution
    if rest > 1 and 3**v(rest, 3) == rest: hits.append(n)
say(f'  brute force, every n in (8, 20000] (on the ray or not): solutions of 2^n - 256 = 3^(13+k)(3^m - 1)/2: {hits if hits else "none"}')
say(f'  the true 2^8 (n = 8): 2^(n-8) - 1 = 0, it escapes the lemma exactly as it must (and is the D = 6 number 100111_3 itself).')
# E2.3: CRT audit.  Single-e claim
LAM = 1
for L in LS: LAM = lcm(LAM, 2 * L)
say(f'E2.3 CRT audit. Lambda = lcm(2L) = {LAM}.  Carry-drop on the ray (A_L = 0): s_up = S3(Q_e_L) + 2 c_L = e_L + 2 c_L with e_L = D - 13 mod 2L (S3(Q_e) = e for e < 2L).')
for S in (10, 20, 30):
    xs = [x for x in range(LAM) if all(x % (2 * L) <= S for L in LS)]
    multi = [x for x in xs if len({x % (2 * L) for L in LS}) > 1]
    say(f'  s_up <= {S}: residues D - 13 mod {LAM} with every e_L <= {S}: {len(xs)}; with a SINGLE common e: {len(xs) - len(multi)}; mixed e_L tuples: {len(multi)}' + (f'  e.g. x = {multi[0]}: ' + str({L: multi[0] % (2 * L) for L in LS}) if multi else ''))
# c = 0: all e_L equal e = s_up, and {z mod L} = {13, ..., 12+e} as a set for every L
LCM_L = 1
for L in LS: LCM_L = lcm(LCM_L, L)
say(f'  c = 0 for every L (zero carries): e_L = s_up = e for all L, and z -> z mod L is a bijection Z_up -> {{13, ..., 12+e}} for every L.  lcm(L) = {LCM_L}.')
rows = []
for e in range(0, 31):
    W = [z for z in range(LCM_L) if all(13 <= z % L <= 12 + e for L in LS)]
    trivial = [z for z in W if 13 <= z <= 12 + e]
    rows.append((e, len(W), len(trivial)))
say('   e : |W_e| = #{z mod ' + str(LCM_L) + ' with every z mod L in [13, 12+e]} (of which the window itself)')
say('   ' + '  '.join(f'{e}:{w}({t})' for e, w, t in rows))
# whether a non-window z can occur at all for e <= 30
nonwin = [(e, w - t) for e, w, t in rows if w > t]
say(f'  first e with a CRT-admissible z outside the window [13, 12+e] mod {LCM_L}: {nonwin[0] if nonwin else "none for e <= 30"}')
say('  => for c = 0 and e <= 6 every upper zero is z = 13 + i (mod ' + str(LCM_L) + '), one per i < e. From e = 7 on, extra CRT-admissible residues appear (|W_e| > e), so the zero-carry class is a finite list of residue patterns, not a single one.')
# count zero-carry patterns: e-subsets of W_e that biject onto the window mod every L (exact, e <= 12)
for e in range(1, 13):
    W = [z for z in range(LCM_L) if all(13 <= z % L <= 12 + e for L in LS)]
    target = set(range(13, 13 + e)); cnt = 0
    for S in combinations(W, e):
        if all({z % L for z in S} == target for L in LS): cnt += 1
    say(f'   e = {e:2d}: zero-carry residue patterns Z_up mod {LCM_L} (bijective onto the window mod every L): {cnt}')
# v3 link: v3(2^n - 256) = 13 + run, run = length of the initial run of Z_up at 13; v3(2^(n-8) - 1) = 1 + v3(n-8) = 13 + v3((n-8)/R)
say(f'  v3 link: on the ray v3(2^(n-8) - 1) = 1 + v3(n - 8) = {1 + v(Rray, 3)} + v3((n-8)/R); and v3(2^n - 256) = 13 + (length of the run 13, 14, ... inside Z_up).')
say(f'  so Z_up contains exactly the run {{13, ..., 12 + v3((n-8)/R)}} and misses 13 + v3((n-8)/R): one forced run, no kill.')
# c = 1 (one carry at a single L): s_up = e + 2 at that L and e_L' = s_up at the others? no: e_L' + 2 c_L' = s_up for every L.
say('  c = 1 somewhere: s_up = e_L + 2 c_L for every L. Possible patterns for s_up <= 30: each L has c_L in {0, 1, ...} with e_L = s_up - 2 c_L >= 0, and the e_L must be CRT-compatible mod 2L.')
for S in (12, 20, 30):
    pats = {}
    for x in range(LAM):
        es = tuple(x % (2 * L) for L in LS)
        if all(t <= S and (S - t) % 2 == 0 for t in es):
            cs = tuple((S - t) // 2 for t in es)
            if max(cs) <= 1: pats[cs] = pats.get(cs, 0) + 1
    say(f'   s_up = {S}: carry patterns (c_48, c_54, c_60, c_72, c_78) with all c_L <= 1 and CRT-compatible D: {dict(sorted(pats.items()))}')
say('  The minimum n on the joint ray is 8 + R = ' + str(8 + Rray) + f' (D = {math.ceil((8 + Rray) * math.log(2) / math.log(3))} trits): no residue map can see the difference from padded 2^8 there.')
json.dump(dict(R=str(Rray), W=rows), open(R + 'E2_padding.json', 'w'), indent=1)
