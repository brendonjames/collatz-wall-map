# Build 397: summary of the 3^m landing census (raw/E1_pow3.json), verdicts recomputed from the exact threshold.
import sys, json
sys.dont_write_bytecode = True
R = json.load(open(sys.argv[1])); out = []
def say(s): out.append(s); print(s)
cat = {}; distinct = {}; best = None; bests = None; sqrows = []
for r in R:
    key = (r['U'] + r['m'], r['K']); distinct.setdefault(key, []).append(r['m'])
    if r['thr'] < 1: v = 'q>1 free: 6(1 - rho) < 1, no factoring needed'
    elif r['full']: v = 'q>1 by a square part' if r['verdict'] == 'q>1' else 'q<1 (full factorization)'
    else:
        v = 'q>1 by a small square' if r['small_sq'] > r['thr'] else 'q<1 unless a prime >= 10^5 has its square in B'
    r['v'] = v; cat[v] = cat.get(v, 0) + 1
    if r['full'] and (best is None or r['q'] > best['q']): best = r
    if r['full'] and (bests is None or r['sigma'] > bests['sigma']): bests = r
    if r['sqprimes']: sqrows.append((r['m'], r['sqprimes'], round(r['thr'], 4)))
say(f'x0 = 3^m, m = 1..{len(R)}: verdicts {cat}')
say(f'   q > 1 share: {sum(v for k, v in cat.items() if k.startswith("q>1"))}/{len(R)}')
say(f'   fully factored: {sum(1 for r in R if r["full"])} (m <= 80, 5 s budget each)')
say(f'   distinct landing triples (U + m, K): {len(distinct)}; largest merge class: {max(distinct.values(), key=len)}')
say(f'   max q among fully factored: {best["q"]:.6f} at m = {best["m"]} (U = {best["U"]}, K = {best["K"]}); max sigma: {bests["sigma"]:.4f} at m = {bests["m"]}')
say(f'   rows with a repeated odd prime found: {sqrows}')
thr = sorted(r['thr'] for r in R)
say(f'   threshold 6(1 - rho) over m: min {thr[0]:.4f}, median {thr[len(thr)//2]:.4f}, max {thr[-1]:.4f}; share below 1: {sum(t < 1 for t in thr)/len(thr):.3f}')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
# second pass: distinct triples, the free lower bound q >= K log 2 / log(6B), and the last odd value before landing
sys.path.insert(0, '/mnt/project-files/twinbranch397/scripts')
from land397 import landing
import mpmath as mp
seen = {}; last = {}
for r in R:
    m = r['m']; U, K, C, odd = landing(3 ** m)
    lb = mp.log(2) * K / mp.log(6 * C)
    last[odd[-1]] = last.get(odd[-1], 0) + 1
    key = (U + m, K)
    if key not in seen: seen[key] = (m, r['v'], float(lb), odd[-1], r['thr'])
say(f'distinct triples: {len(seen)}; q > 1 among them: {sum(1 for v in seen.values() if v[1].startswith("q>1"))}')
say(f'   last odd value before the final power of 2, over m = 1..{len(R)}: {dict(sorted(last.items()))}')
say('   per distinct triple: first m, verdict, free lower bound K log2/log(6B), last odd value, 6(1 - rho):')
for key, v in sorted(seen.items(), key=lambda kv: kv[1][0]):
    say(f'     m = {v[0]} (U+m, K) = {key}: {v[1]}; q >= {v[2]:.6f}; last odd {v[3]}; threshold {v[4]:.4f}')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
