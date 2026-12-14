# Build 367 P0: re-derive every constant the brief quotes, and audit the 364-366 numbers on disk.
import json, math, re
from fractions import Fraction as F
RAW = '/mnt/project-files/partypooper367/raw/'
out = []
def say(s): out.append(s); print(s, flush=True)
def ceil_q(p, q): return math.log(p) / math.log(p * p / q)
say('## P0.1a relay ceilings  log p / log(p^2/q)  and  6 log p / log(p^2/q)  (brief value in brackets)')
for lab, p, q, bq, br in (('B32', 9, 8, 0.949122, 5.69473), ('C2', 3, 2, 0.730419, 4.38251), ('B5 (5/4)', 5, 4, 0.8783, 5.2697)):
    cq = ceil_q(p, q); cr = 6 * cq
    say(f'{lab}: quality {cq:.7f} [{bq}]  ratio {cr:.6f} [{br}]   match to quoted digits: q {abs(cq - bq) < 0.5 * 10 ** -len(str(bq).split(".")[1])}, ratio {abs(cr - br) < 0.5 * 10 ** -len(str(br).split(".")[1])}')
say('## P0.1b #406 splits from radheight364/raw')
for s in ('split1', 'split3'):
    d = [x for x in json.load(open(f'/mnt/project-files/radheight364/raw/E1_{s}.json')) if x[1] is not None]
    le64 = [x[1] for x in d if x[0] <= 64]; ge20 = [x[1] for x in d if x[0] >= 20]
    srt = sorted(le64)
    say(f'{s}: n <= 64: {len(le64)} factored, mean {sum(le64) / len(le64):.4f}, median {srt[len(srt) // 2]:.4f}, max {max(le64):.4f}, '
        f'share with q <= 1.05: {sum(1 for x in le64 if x <= 1.05) / len(le64):.3f}; all n: max {max(x[1] for x in d):.4f}, mean over n >= 20 {sum(ge20) / len(ge20):.4f}')
say('## P0.1c projective cancellation and the #406 threshold')
say(f'(w + 1)h - w h = h: exact (365 P0, 0 errors). #406 bits per term 1/0.315 = {1 / 0.315:.4f}; in nats {math.log(2) / 0.315:.4f} (brief 2.20)')
t = open('/mnt/project-files/projprox365/raw/E1_greedy.txt').read()
say('365 greedy rows on disk: ' + '; '.join(l.strip() for l in t.splitlines() if re.match(r'\s*n\s*=\s*(20|1000|10000|100000)\b', l))[:600])
say('## P0.1d half-tube criticality and the prefix-ghost exponent')
ok = all(F(3, 2) ** N * F(2, 3) ** N == 1 for N in range(0, 400))
say(f'3^N 2^-N (2/3)^N = 1 for N < 400: {ok};  mu = log(9/8)/log 9 = {math.log(9 / 8) / math.log(9):.5f} (304: 0.0536; 0.0566 with q_t ~ 8^t)  < 2')
say('## P0.1e Build 366 numbers on disk')
e2 = open('/mnt/project-files/frobmod366/raw/E2.txt').read()
say('twin prefix line: ' + [l for l in e2.splitlines() if 'champion lives' in l][0][:200])
fit = json.load(open('/mnt/project-files/frobmod366/raw/E1_fit.json'))
say('366 fit: ' + ', '.join(f'{k} rho {v["rho"]:.4f} floor {v["rho_sf"]:.4f}' for k, v in fit.items()))
open(RAW + 'P0.txt', 'w').write('\n'.join(out) + '\n')
