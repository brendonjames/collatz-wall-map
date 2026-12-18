# Build 478 analysis: size cap k_size(d), exhaustive caps by weight, all-minimum-weight-survivor scan, E1 certificate summary.
# Reads raw/P0_caps.txt, raw/P0_allsat.txt, raw/E1_cert_m79_86.txt, freecarry447 ladder (read-only). Writes raw/P0.txt, raw/ana.json.
import os, re, math, json
HERE = os.path.dirname(os.path.abspath(__file__)); RAW = os.path.join(HERE, '..', 'raw')
ARCH = os.path.abspath(os.path.join(HERE, '..', '..'))
if not os.path.isdir(os.path.join(ARCH, 'freecarry447')): ARCH = '/mnt/project-files'
mk = {}
for f in ('E1_ladder_K1_34.txt', 'E1_ladder_K35plus.txt'):
    for l in open(os.path.join(ARCH, 'freecarry447', 'raw', f)):
        m = re.match(r'K (\d+) m_K (\d+)', l)
        if m: mk[int(m.group(1))] = int(m.group(2))
def ksize(d):
    """largest k with m_k <= max z_d = floor((9/8)^d (8^d - 1 + 9)) - 9 (exact rational floor); k <= 44 known exactly"""
    zmax = (9**d * (8**d + 8)) // 8**d - 9
    k = 0
    while k + 1 in mk and mk[k + 1] <= zmax: k += 1
    return k, (k + 1 not in mk)
caps = []
for l in open(os.path.join(RAW, 'P0_caps.txt')):
    t = l.split()
    if t[0] != 'CAP': continue
    i = t.index('bydepth'); caps.append(dict(W=int(t[2]), nodes=int(t[4]), maxdepth=int(t[6]), premax=int(t[8]), postmax=int(t[10]), bydepth=[int(x) for x in t[i + 1:]]))
alls = []
for l in open(os.path.join(RAW, 'P0_allsat.txt')):
    m = re.match(r'ALLSAT m (\d+) K (\d+) solutions (\d+) premax (\d+) \(run starts at depth (-?\d+)\) postmax (\d+) nodes (\d+) ([\d.]+)s digits (.*)', l)
    if m: alls.append(dict(m=int(m.group(1)), K=int(m.group(2)), nsol=int(m.group(3)), premax=int(m.group(4)), start=int(m.group(5)), postmax=int(m.group(6)),
                           nodes=int(m.group(7)), sec=float(m.group(8)), digits=[int(x) for x in m.group(9).split()]))
L = []
def p(s): L.append(s); print(s)
p('Build 478 P0')
p('(a) size cap: a zero run of k digits starting at depth d means z_d free-runs k steps, so z_d >= m_k; and z_d + 9 <= (9/8)^d (Y_d + 9), Y_d = y0 mod 8^d < 8^d.')
ks = {d: ksize(d) for d in range(0, 31)}
p('    d : k_size(d) = ' + ' '.join(f'{d}:{ks[d][0]}{"+" if ks[d][1] else ""}' for d in range(0, 31)))
p('(b) exhaustive budget trees (every node of cost <= W): longest PRE-SEAM zero run (followed later by a nonzero digit) and longest final run')
for c in caps:
    p(f'    W={c["W"]:2d} nodes {c["nodes"]:>14,d} depth<= {c["maxdepth"]:2d}  premax {c["premax"]:2d}  postmax {c["postmax"]:2d}  premax/W {c["premax"]/c["W"]:.3f}  log2(nodes)/2 {math.log2(c["nodes"])/2:5.1f}')
last = caps[-1]
p(f'    by start depth (W = {last["W"]}): ' + ' '.join(f'{d}:{v}' for d, v in enumerate(last['bydepth']) if v))
viol = [(c['W'], d, v) for c in caps for d, v in enumerate(c['bydepth']) if v > ks.get(d, (99,))[0]]
p(f'    exhaustive caps never exceed the size cap k_size(d): {len(viol) == 0} (violations {viol[:5]})')
p('(c) ALL minimum-weight survivors (every input of weight tau_m* that survives m steps), m = 35..78')
for a in alls:
    p(f'    m={a["m"]:2d} tau*={a["K"]:2d}  #survivors {a["nsol"]:2d}  longest pre-seam zero run {a["premax"]} (starts at depth {a["start"]})  final run {a["postmax"]}  [{a["sec"]:.0f}s]')
if alls:
    p(f'    max over all of them: {max(a["premax"] for a in alls)}; histogram of per-m maxima: ' +
      str({k: sum(1 for a in alls if a["premax"] == k) for k in sorted(set(a["premax"] for a in alls))}))
cert = []
f = os.path.join(RAW, 'E1_cert_m79_86.txt')
if os.path.exists(f):
    for l in open(f):
        m = re.match(r'm (\d+) K (\d+) want (\w+) found (\w+) (\w+) nodes (\d+) ([\d.]+)s(?: weight (\d+) digits (.*))?', l)
        if m: cert.append(dict(m=int(m.group(1)), K=int(m.group(2)), want=m.group(3), found=m.group(4), ok=m.group(5), nodes=int(m.group(6)), sec=float(m.group(7)),
                               weight=int(m.group(8)) if m.group(8) else None, digits=[int(x) for x in m.group(9).split()] if m.group(9) else None))
json.dump(dict(ksize={d: v[0] for d, v in ks.items()}, caps=caps, allsat=alls, cert=cert), open(os.path.join(RAW, 'ana.json'), 'w'))
open(os.path.join(RAW, 'P0.txt'), 'w').write('\n'.join(L) + '\n')
