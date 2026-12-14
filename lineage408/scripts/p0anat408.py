"""P0 (Build 408): seeds of the exact census champions (decoded from the archived deepest parity words) and the headroom anatomy
h(t) = FL[U_t] - t along each orbit, for the champion lineage K = 8..12 and the dead-end / runner-up stems.
FL[U] = floor(U log2 3) exactly (bit length of 3^U minus 1).  Cone rule: step t+1 allowed iff t+1 <= FL[U_(t+1)]."""
import sys, re
import glob; R345 = glob.glob('/mnt/project-files/*jump345')[0] + '/raw/'
FL = []; p = 1
for u in range(6000): FL.append(p.bit_length() - 1); p *= 3
def seed_of_word(word):
    r = 0; z = 0; U = 0; p3 = 1
    for t, c in enumerate(word):
        c = 1 if c == 'U' else 0; zo = z & 1; b = zo if c == 0 else 1 - zo
        if b: r += 1 << t; z += p3
        assert (z & 1) == c
        z = (3 * z + 1) >> 1 if c else z >> 1
        if c: U += 1; p3 *= 3
    return r
def orbit(x):
    t = U = 0; y = x; hs = [FL[0] - 0]; Us = [0]
    while True:
        o = y & 1; U2 = U + o
        if t + 1 > FL[U2]: return t, hs, Us
        y = (3 * y + 1) >> 1 if o else y >> 1; t += 1; U = U2; hs.append(FL[U] - t); Us.append(U)
def bits(x): return [i for i in range(x.bit_length()) if x >> i & 1]
words = {}
for K, f in [(9, '/tmp/w408/r_9.txt'), (10, '/tmp/w408/r_10.txt'), (11, '/tmp/w408/k11_408.txt'), (12, R345 + 'E1_K12_merged.txt')]:
    for line in open(f):
        if line.startswith('deepest'): words[K] = line.split()[-1]
out = []
def say(s): print(s); out.append(s)
champ = {}
for K in sorted(words):
    x = seed_of_word(words[K]); L, hs, Us = orbit(x); champ[K] = x
    # the census word is the word of this seed for L steps; its weight is S2 of the residue
    say(f'census champion K={K}: weight {bin(x).count("1")} life {L} (word length {len(words[K])}) bits {bits(x)}')
base8 = [0, 1, 2, 6, 39, 47, 98, 339]
lin = {'K8 champ': base8, 'K9 champ (dead end) +440': base8 + [440], 'K9 runner-up +501': base8 + [501],
       'K10 via 440: +440+530': None, 'K10 champ': bits(champ[10]), 'K10 via 501: +501+509': base8 + [501, 509],
       'K11 champ': bits(champ[11]), 'K12 champ': bits(champ[12])}
# best K10 extension of the dead-end K9 champion (exhaustive over the new bit in (440, L])
x9 = sum(1 << b for b in base8 + [440]); L9 = orbit(x9)[0]
bestL, bestb = max((orbit(x9 + (1 << b))[0], b) for b in range(441, L9 + 1)); lin['K10 via 440: +440+530'] = base8 + [440, bestb]
say(f'best one-bit extension of K9 dead-end champion: +{bestb} -> life {bestL}')
x9r = sum(1 << b for b in base8 + [501]); L9r = orbit(x9r)[0]
bL, bb = max((orbit(x9r + (1 << b))[0], b) for b in range(502, L9r + 1)); say(f'best one-bit extension of K9 runner-up: +{bb} -> life {bL}')
say('')
say('name | K | life L | Hmax[L-120,L] | Hmax[L-60,L] | argmax t | mean h on [L-120,L] | min h on [0,L] (=0 means the orbit touched the floor) | #t with h=0 | h at bit b positions')
rows = {}
for name, bl in lin.items():
    x = sum(1 << b for b in bl); L, hs, Us = orbit(x)
    w0 = max(0, L - 120); win = hs[w0:L + 1]; H = max(win); targ = w0 + win.index(H)
    H60 = max(hs[max(0, L - 60):L + 1]); mean = sum(win) / len(win)
    nz = sum(1 for h in hs if h == 0)
    say(f'{name} | {len(bl)} | {L} | {H} | {H60} | {targ} | {mean:.2f} | {min(hs)} | {nz} | ' + ' '.join(f'{b}:{hs[b] if b <= L else "-"}' for b in bl[-4:]))
    rows[name] = (bl, L, hs)
say('')
say('headroom profile of the K9 stems over their last 160 steps (every 10th step, h(t) = FL[U_t] - t):')
for name in ['K9 champ (dead end) +440', 'K9 runner-up +501', 'K8 champ']:
    bl, L, hs = rows[name]; say(f'{name} (L={L}): ' + ' '.join(f'{t}:{hs[t]}' for t in range(max(0, L - 160), L + 1, 10)))
say('')
# where can the next bit go profitably: life of x + 2^b for every b in (bmax, L] -- the "landing curve"
for name in ['K9 champ (dead end) +440', 'K9 runner-up +501']:
    bl, L, hs = rows[name]; x = sum(1 << b for b in bl)
    lives = [(b, orbit(x + (1 << b))[0]) for b in range(bl[-1] + 1, L + 1)]
    top = sorted(lives, key=lambda v: -v[1])[:6]
    say(f'{name}: one-bit landing curve over b in ({bl[-1]}, {L}]: top6 {top};  #b with life > {L + 50}: {sum(1 for b, l in lives if l > L + 50)}')
    # correlation of the landing life with the parent headroom at the bit position
    import statistics
    hb = [hs[b] for b, _ in lives]; lb = [l for _, l in lives]
    if len(set(hb)) > 1: say(f'   corr(h(b), life(x+2^b)) = {statistics.correlation(hb, lb):.3f}  (n={len(lb)})')
open('/mnt/project-files/lineage408/raw/P0_headroom.txt', 'w').write('\n'.join(out) + '\n')
