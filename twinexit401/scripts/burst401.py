"""Build 401 E1b: re-entry bursts along TWIN98 orbits.
After the first exit, how often and for how long does z_t mod 8 come back into {2, 6} (the pinned letters)?
Exact integer orbits, NS seeds (random z0 < 2^30 with z0 = 2, 6 mod 8, plus the 20 champions of the 2^30 scan), T steps each.
Coin-model prediction (PROVED for a uniform state mod 64: z_(t+1) mod 8 is a bijective function of z_t mod 64 inside each residue class mod 8,
so given z_t = 2 mod 8 and uniform above, the next residue is uniform): burst length k has probability (3/4)(1/4)^(k-1),
and P(pinned at t+1 | pinned at t) = P(pinned at t+1 | not) = 1/4."""
import sys, random, json, time
sys.dont_write_bytecode = True
RAW = '/mnt/project-files/twinexit401/raw'
NS = int(sys.argv[1]) if len(sys.argv) > 1 else 2000; T = int(sys.argv[2]) if len(sys.argv) > 2 else 10000
def twin(z):
    d = (-9 * z) % 8
    if d > 4: d -= 8
    return (9 * z + d) // 8
champ = [int(x.split(':')[0]) for x in open(f'{RAW}/E1_exit_2p30.txt').read().split('top')[1].split()]
rng = random.Random(401)
seeds = champ + [rng.randrange(1, 2 ** 27) * 8 + rng.choice((2, 6)) for _ in range(NS)]
t0 = time.time()
bursts = {}; trans = [[0, 0], [0, 0]]; letters = {}; cond = {}   # cond[k] = (continued, total) for a burst that has lasted k
reentry_gaps = {}; first_exit = []
for z0 in seeds:
    z = z0; prev = None; run = 0; exited = False; gap = 0
    for t in range(T):
        r = z % 8; p = 1 if r in (2, 6) else 0
        d = (-9 * z) % 8; d = d - 8 if d > 4 else d; letters[d] = letters.get(d, 0) + 1
        if prev is not None: trans[prev][p] += 1
        if p:
            if exited and run == 0: reentry_gaps[gap] = reentry_gaps.get(gap, 0) + 1
            run += 1; gap = 0
        else:
            if run:
                if exited:
                    bursts[run] = bursts.get(run, 0) + 1
                else: first_exit.append(run)
                for k in range(1, run + 1): c = cond.setdefault(k, [0, 0]); c[1] += 1; c[0] += (k < run)
            exited = True; run = 0; gap += 1
        prev = p; z = twin(z)
tot = sum(bursts.values())
out = []
say = lambda s: (out.append(s), print(s, flush=True))
say(f'{len(seeds)} orbits x {T} steps ({time.time()-t0:.0f}s); final size of last orbit {z.bit_length()} bits')
say(f'letter counts {dict(sorted(letters.items()))} (each should be ~1/8)')
p11 = trans[1][1] / sum(trans[1]); p01 = trans[0][1] / sum(trans[0])
say(f'transition: P(pinned -> pinned) = {p11:.5f}, P(free -> pinned) = {p01:.5f} (coin model 0.25 both); counts {trans}')
say(f're-entry bursts after first exit: {tot}; per orbit-step {tot/(len(seeds)*T):.5f} (coin model (3/4)(1/4) = {3/16:.5f})')
for k in range(1, 9):
    obs = bursts.get(k, 0) / tot; pred = 0.75 * 0.25 ** (k - 1)
    say(f'  burst length {k}: {bursts.get(k, 0)} = {obs:.6f}  vs coin model {pred:.6f}  ratio {obs/pred:.4f}')
say(f'  longest re-entry burst: {max(bursts)}')
for k in range(1, 7):
    c = cond.get(k)
    if c and c[1]: say(f'  memory: P(burst continues past {k} | lasted {k}) = {c[0]/c[1]:.5f} (n = {c[1]})')
json.dump(dict(bursts=bursts, trans=trans, letters=letters, cond=cond), open(f'{RAW}/E1_bursts.json', 'w'))
open(f'{RAW}/E1_bursts.txt', 'w').write('\n'.join(out) + '\n')
