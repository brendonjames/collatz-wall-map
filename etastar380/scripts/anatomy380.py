# Build 380 E2.1: ghost-stitching anatomy. Parity words of champions vs the population of deep cells (every cell the sieve
# emits with T_cell >= THR in the same decades; by the class/word bijection this is a near-uniform sample of admissible prefixes).
# Each word is cut at its own admissible length T_cell - 1 and decomposed as 1 0^{g1} 1 0^{g2} ... (gaps between consecutive 1s).
import sys, os, json, subprocess, statistics, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tstar380 import word, tcell, tstar
GHOSTS = {'(100)': (2,), '(1000)': (3,), '(10^4)': (4,), '(10^5)': (5,), '(10^6)': (6,), '(10^7)': (7,), '(1001000)': (2, 3), '(10010000)': (2, 4)}
def gaps(w):
    ones = [i for i, e in enumerate(w) if e]
    return [ones[i + 1] - ones[i] - 1 for i in range(len(ones) - 1)]
def ghost_cover(g, minrep=3):
    """letters covered by maximal stretches where the gap sequence repeats one catalog ghost pattern >= minrep gaps"""
    n = len(g); cov = [0] * n; best = (0, None)
    for name, pat in GHOSTS.items():
        p = len(pat)
        for ph in range(p):
            i = 0
            while i < n:
                j = i
                while j < n and g[j] == pat[(j - i + ph) % p]: j += 1
                if j - i >= max(minrep, p):
                    for x in range(i, j): cov[x] = 1
                    letters = sum(g[i:j]) + (j - i)
                    if letters > best[0]: best = (letters, name)
                i = max(j, i + 1)
    letters_cov = sum(g[x] + 1 for x in range(n) if cov[x]); total = sum(x + 1 for x in g)
    return letters_cov / max(total, 1), best
def stats(words):
    G = []; cov = []; lag = []; heavy = 0; pairs = 0; longest = []
    for w in words:
        g = gaps(w); G += g
        c, b = ghost_cover(g); cov.append(c); longest.append(b[0])
        for a, b2 in zip(g, g[1:]):
            lag.append((a, b2)); pairs += 1; heavy += (a + b2 <= 4)
    mx = statistics.mean([a for a, _ in lag]); my = statistics.mean([b for _, b in lag])
    cv = statistics.mean([(a - mx) * (b - my) for a, b in lag]); vx = statistics.pvariance([a for a, _ in lag]); vy = statistics.pvariance([b for _, b in lag])
    hist = {}
    for x in G: hist[min(x, 9)] = hist.get(min(x, 9), 0) + 1
    tot = len(G)
    return dict(words=len(words), gaps=tot, hist={k: round(v / tot, 4) for k, v in sorted(hist.items())}, mean_gap=round(statistics.mean(G), 3),
                ghost_cover=round(statistics.mean(cov), 4), longest_ghost_mean=round(statistics.mean(longest), 2),
                lag1_corr=round(cv / (vx * vy) ** 0.5, 4), heavy_pairs=round(heavy / pairs, 4), one_density=round(sum(sum(w) for w in words) / sum(len(w) for w in words), 4))
if __name__ == '__main__':
    SIEVE = sys.argv[1]; lad = json.load(open(sys.argv[2])); outp = sys.argv[3]
    pop = []
    for d in (11, 12, 13, 14):
        K0, K1 = 10 ** (d - 1), 10 ** d - 1; THR = lad[str(d)]['THR']
        p = subprocess.run([SIEVE, str(K0), str(K1), '0', str(THR)], capture_output=True, text=True)
        for line in p.stdout.split('\n'):
            f = line.split()
            if f and f[0] == 'CAND': k, tc = int(f[1]), int(f[2]); pop.append(word(k, tc - 1))
    champs = {}
    for d, r in lad.items():
        champs[f"T*-champion d={d} k0={r['champion']}"] = r['champion']
        champs[f"T_cell-champion d={d} k0={r['tcell_champ']}"] = r['tcell_champ']
    for k in (4, 53, 149, 8101, 690773, 9547742, 60983717, 396683704, 5328275054, 13272845, 9850069454682037, 14775104182023056, 56950096741513141):
        champs[f"named k0={k}"] = k
    cw = {}
    with open(outp, 'w') as f:
        for name, k in champs.items():
            if k in cw: continue
            tc = tcell(k); w = word(k, tc - 1); cw[k] = w; g = gaps(w); c, b = ghost_cover(g)
            f.write(f"{name}: T_cell={tc} T*={tstar(k)[0]} gaps={g} ghost-cover={c:.3f} longest ghost run={b}\n")
        deep = [w for k, w in cw.items() if len(w) >= 60]
        f.write("\nCHAMPIONS (words with T_cell >= 61): " + json.dumps(stats(deep)) + "\n")
        f.write("POPULATION (all deep cells of decades 11-14, T_cell >= THR): " + json.dumps(stats(pop)) + "\n")
        # shuffled-gap control: same gaps, randomly permuted within each population word (destroys order, keeps the gap law)
        random.seed(380); sh = []
        for w in pop:
            g = gaps(w); random.shuffle(g); s = [1]
            for x in g: s += [0] * x + [1]
            sh.append(s)
        f.write("POPULATION, gaps shuffled within each word: " + json.dumps(stats(sh)) + "\n")
    print(open(outp).read()[-1500:])
