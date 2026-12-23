# Build 631 Stage B1: explicit switch words INSIDE stratum s0 = 1 (e_1 = 1) and INSIDE stratum s0 = 2 (e_1 = 0, e_2 = 1) that reach a
# one-digit window state (all 2^k leaves of the next k steps land on one top digit, E_k = 7).  Exact big-int carry recursion (B32):
#   Q_s = (-B_s - e_s) mod 8, B_(s+1) = (9 B_s + e_s + 9^s Q_s)/8, B_1 = 0; window state at step s = (B_s mod 8^(k+1), 9^s mod 8^(k+1)).
# Seeded random words; the window is then re-walked leaf by leaf with exact integers (all 2^k continuations) to confirm.
# usage: witness631.py ONEDIGIT_JSON_DIR K STRATUM SEED OUTJSON
import sys, json, random
K = int(sys.argv[2]); ST = int(sys.argv[3]); seed = int(sys.argv[4]); rng = random.Random(seed)
mod = 8 ** (K + 1)
# target set: rebuild the level-K one-digit set by the same exact lifting as onedigit631.py (import-free copy, B32 only)
def child(B, P, e, md):
    Q = (-B - e) % 8; nb = (9 * B + e + P * Q) % md; return (nb // 8) % (md // 8)
S = {}
for P in range(1, 64, 8):
    for B in range(64):
        if (-child(B, P, 0, 64)) % 8 == (-child(B, P, 1, 64)) % 8: S[(B, P)] = (-child(B, P, 0, 64)) % 8
for k in range(2, K + 1):
    md = 8 ** (k + 1); inv9 = pow(9, -1, md); T = {}
    for (Bc, Pc), q in S.items():
        for t in range(8):
            P = (inv9 * Pc + t * 8 ** k) % md
            for e in (0, 1):
                for r in range(8):
                    Q = (-r - e) % 8; B = (inv9 * (8 * Bc - e - P * Q)) % md
                    if B % 8 != r or child(B, P, e, md) != Bc: continue
                    if S.get((child(B, P, 1 - e, md), (9 * P) % (8 ** k))) == q: T[(B, P)] = q
    S = T
phases = sorted(set(P for B, P in S))
per = 1
while pow(9, per, mod) != 1: per *= 2
first = {}
for s in range(per):
    v = pow(9, s, mod)
    if v in phases: first.setdefault(v, s)
s_target = min(first.values())
s_need = s_target if s_target >= ST + 1 else s_target + per        # the window must start after the stratum's first switch
P_t = pow(9, s_need, mod)
print(f'k = {K}: {len(S)} one-digit states on phases {phases}; stratum {ST}: window start step s = {s_need} (9^s = {P_t} mod 8^{K+1})', flush=True)
# one exact big-int walk of a random in-stratum prefix to step s_need - L, then cheap random suffixes of length L - 1 tracked
# mod 8^(L + K + 1) (enough precision for B_s mod 8^(K+1)); the winning word is re-walked in full with exact integers below.
L = min(40, s_need - ST - 1)
def walk(word, upto):
    B = 0; p9 = 9
    for s in range(1, upto):
        e = word[s - 1]; Q = (-B - e) % 8; B = (9 * B + e + p9 * Q) >> 3; p9 *= 9
    return B
prefix = [0] * (ST - 1) + [1] + [rng.randrange(2) for _ in range(s_need - L - ST)]
assert len(prefix) == s_need - L
Bp = walk(prefix, s_need - L + 1)                       # = B at step s_need - L + 1
MODL = 8 ** (L + K + 1); tries = 0; found = None
while found is None and tries < 200000:
    tries += 1; suf = [rng.randrange(2) for _ in range(L - 1)]; b = Bp % MODL; md = MODL
    for j, e in enumerate(suf):
        s = s_need - L + 1 + j; Q = (-b - e) % 8; b = ((9 * b + e + pow(9, s, md) * Q) % md) >> 3; md //= 8
    if (b % mod, P_t) in S: found = prefix + suf
word = found; B = walk(word, s_need)
assert (B % mod, P_t) in S
q_expect = S[(B % mod, P_t)]
# exact leaf re-walk of all 2^K continuations from the real carry
leaves = set()
for m in range(2 ** K):
    b = B
    for j in range(K):
        s = s_need + j; e = m >> j & 1; Q = (-b - e) % 8; num = 9 * b + e + pow(9, s) * Q
        assert num % 8 == 0; b = num // 8
    leaves.add((-b) % 8)
ok = leaves == {q_expect}
print(f'   found after {tries} random words: word length {len(word)} (first switch at step {word.index(1) + 1}), B_s mod 8^{K+1} = {B % mod}; '
      f'all {2 ** K} leaves land on q = {sorted(leaves)} (expected {q_expect}): {ok}', flush=True)
json.dump(dict(k=K, stratum=ST, seed=seed, tries=tries, s=s_need, phase=P_t, carry_mod=B % mod, q=q_expect, ok=ok,
               word=''.join(map(str, word))), open(sys.argv[5], 'w'))
