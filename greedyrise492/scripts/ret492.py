"""Build 492 E2: how g visits I_11 (a 1 followed by exactly 11 zeros, i.e. r_q in [1 + (2/3)^12, 1 + (2/3)^11)).
Reads the exact 1-positions of g (from g492.py) and reports return gaps between consecutive visits, their spread, the
longest avoidance, counts per block of 10^5 letters, and the same for exactly-14 runs.  usage: ret492.py ONES NMAX OUT"""
import sys, math, hashlib
def main(path, NMAX, out):
    txt = open(path).read(); ones = [int(x) for x in txt.split()]
    L = []; say = lambda s: (L.append(s), print(s))
    say(f'g to {NMAX} letters (exact): {len(ones)} ones, density {len(ones) / NMAX:.6f}, sha256 of the 1-position list {hashlib.sha256(txt.encode()).hexdigest()[:16]}')
    runs = [(ones[k - 1], ones[k] - ones[k - 1] - 1) for k in range(1, len(ones))]
    say(f'longest zero run: {max(r for _, r in runs)} at q = {max(runs, key=lambda x: x[1])[0]}')
    rec = []; best = -1
    for q, r in runs:
        if r > best: best = r; rec.append((q, r))
    say('zero-run records (q, run): ' + ' '.join(f'({q},{r})' for q, r in rec))
    for Lx in (11, 14):
        v = [q for q, r in runs if r == Lx]
        gaps = [b - a for a, b in zip(v, v[1:])]
        mean = sum(gaps) / len(gaps); gs = sorted(gaps)
        q = lambda f: gs[min(len(gs) - 1, int(f * len(gs)))]
        lam = 1 / mean
        # under memoryless returns with rate lam per letter, P(max of n gaps >= G) ~ 1 - (1 - e^{-lam G})^n
        G = max(gaps); n = len(gaps); pmax = 1 - (1 - math.exp(-lam * G)) ** n
        blocks = [sum(1 for x in v if k * 100000 <= x < (k + 1) * 100000) for k in range(NMAX // 100000)]
        say(f'runs of exactly {Lx} zeros: {len(v)} visits; return gap mean {mean:.1f} letters, median {q(0.5)}, 90% {q(0.9)}, 99% {q(0.99)}, max {G} '
            f'(after q = {v[gaps.index(G)]}); memoryless chance of a max this large {pmax:.3f}')
        say(f'   visits per 10^5-letter block: {blocks}')
        cv = math.sqrt(sum((x - mean) ** 2 for x in gaps) / len(gaps)) / mean
        say(f'   coefficient of variation of the gaps {cv:.3f} (memoryless returns give 1)')
        if Lx == 11:
            # share of 1s that start a run of exactly 11 versus the Lebesgue share of I_11 inside [1, 3/2)
            w = (2 / 3) ** 11 - (2 / 3) ** 12
            say(f'   visit rate per 1 of g: {len(v) / len(ones):.6f}; width of I_11 / width of [1, 3/2): {w / 0.5:.6f}')
    open(out, 'w').write('\n'.join(L) + '\n')
if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3])
