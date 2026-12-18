# Build 463 E2: the parity-band rule for rationals with a fixed odd denominator B (gcd(B, 6) = 1).
# Rule at step t for x_t = (3/2)^t eta: floor even => frac < 2/3; floor odd => frac >= 1/3  (i.e. x_t mod 2 not in [2/3, 4/3)).
# Lifetime = first t that breaks the rule.
# (a) eta in (0, 1): x_t increases by 3/2 and cannot jump over [2/3, 1), so lifetime = first t with x_t >= 2/3 (PROVED; checked).
# (b) eta = N/B > 1: the lift lemma. Changing N by 2^t B changes x_t by 3^t (odd) and x_s (s < t) by 3^s 2^(t-s) (even), so the
#     parity of floor(x_t) can be flipped without touching frac(x_t) or any earlier floor. Every offset has a legal parity
#     (frac < 1/3: even is legal; frac >= 2/3: odd is legal; in between both). So for every B and every M there is N < 2^M B ... with
#     lifetime >= M: no finite ceiling for any B. We construct N for M = 64 for every B <= 999 and check the lifetime exactly.
# (c) small exact census: every N/B in lowest terms with 1 <= N/B < 64: max lifetime per B.
# usage: python3 -I -B eta463.py OUT
import sys, math
sys.dont_write_bytecode = True
from fractions import Fraction as F
OUT = sys.argv[1]; out = []
def say(s): out.append(s); print(s, flush=True)
def life(N, D, cap=400):
    """eta = N / D, exact integer arithmetic: x_t = 3^t N / (2^t D)"""
    num, den = N, D
    for t in range(cap):
        k = num // den; fr2 = 3 * (num - k * den)   # 3 * frac * den
        ok = (fr2 < 2 * den) if k % 2 == 0 else (fr2 >= den)
        if not ok: return t
        num *= 3; den *= 2
    return cap
Bs = [B for B in range(1, 1000) if B % 2 and B % 3]
# (a)
bad = 0
for B in Bs[:60]:
    for a in range(0, 6):
        for A in range(1, (1 << a) * B):
            if math.gcd(A, (1 << a) * B) != 1: continue
            eta = F(A, (1 << a) * B)
            t0 = 0; x = eta
            while x < F(2, 3): x *= F(3, 2); t0 += 1
            if life(A, (1 << a) * B) != t0: bad += 1
say(f'E2.A eta in (0, 1): lifetime = first t with (3/2)^t eta >= 2/3, on every A/(2^a B) with a <= 5, the first 60 odd B coprime to 6: {bad == 0}  [PROVED: the orbit climbs by 3/2 and cannot jump [2/3, 1)]')
# (b) construction
M = 64; fails = 0; maxN_bits = 0; worst = None
for B in Bs:
    N = B + 1 if B > 1 else 1   # start residue: any N coprime-ish; take frac(N/B) = 1/B (or 0 for B = 1)
    for t in range(M):
        # current x_t = 3^t N / (2^t B); offset fixed, parity flippable by N += 2^t B
        num = 3 ** t * N; den = (1 << t) * B
        k = num // den; fr3 = 3 * (num - k * den)
        need_odd = fr3 >= 2 * den          # frac >= 2/3 forces odd
        need_even = fr3 < den              # frac < 1/3 forces even
        if (need_odd and k % 2 == 0) or (need_even and k % 2 == 1): N += (1 << t) * B
    L = life(N, B, cap=M + 5)
    if L < M: fails += 1
    if N.bit_length() > maxN_bits: maxN_bits = N.bit_length(); worst = B
say(f'E2.B lift construction: for every one of the {len(Bs)} odd B <= 999 coprime to 6, an N/B surviving >= {M} steps: failures {fails}; largest N has {maxN_bits} bits (B = {worst}); bound N < 2^{M} B + B')
say('   => NO finite lifetime ceiling exists for any fixed odd B (PROVED by the lift lemma; the construction is the certificate)')
# (c) census
rec = {}
for B in Bs:
    best = (-1, None)
    for N in range(B, 64 * B):
        if math.gcd(N, B) != 1: continue
        L = life(N, B, cap=200)
        if L > best[0]: best = (L, N)
    rec[B] = best
mx = max(rec.values()); top = sorted(rec.items(), key=lambda t: -t[1][0])[:8]
say(f'E2.C census 1 <= N/B < 64, all odd B <= 999 coprime to 6: overall record {mx[0]} steps at {mx[1]}/{[B for B, v in rec.items() if v == mx][0]}; top: ' + ', '.join(f'{v[1]}/{B} ({v[0]})' for B, v in top))
ls = sorted(v[0] for v in rec.values())
say(f'   per-B max lifetime: min {ls[0]}, median {ls[len(ls) // 2]}, max {ls[-1]}; mean over B {sum(ls) / len(ls):.2f}; log2(63 B) at the median B = {math.log2(63 * Bs[len(Bs) // 2]):.1f}')
open(OUT, 'w').write('\n'.join(out) + '\n')
