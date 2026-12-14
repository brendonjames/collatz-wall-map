# Build 381 E2: cluster heads in the half tube. A seed k is a head if no
# B-bit cell k' has ceil(3k'/2) = k (k = 1 mod 3 has no preimage at all).
# usage: heads381.py half.json
import sys, json, math
H = json.load(open(sys.argv[1]))
def pre(k):
    if k % 3 == 0: return 2 * k // 3
    if k % 3 == 2: return (2 * k - 1) // 3
    return None
hs = []; champ_heads = 0; nB = 0
for Bs in sorted(H, key=int):
    B = int(Bs)
    if B < 16: continue
    top = H[Bs]['top50'][:50]; lo = 1 << (B - 1)
    h = sum(1 for (_, k) in top if pre(k) is None or pre(k) < lo)
    hs.append(h / len(top))
    c = H[Bs]['champion']; nB += 1
    champ_heads += (pre(c) is None or pre(c) < lo)
    print(B, 'heads in top50', h)
th = sum(hs) / len(hs)
print('mean head fraction in top 50: %.3f -> shift %.2f steps' % (th, math.log(th) / math.log(4 / 3)))
print('uniform-density prediction 2/3 -> shift %.2f steps' % (math.log(2 / 3) / math.log(4 / 3)))
print('champions that are heads: %d of %d' % (champ_heads, nB))
