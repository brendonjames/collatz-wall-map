#!/usr/bin/env python3
"""audit356.py -- Build 356 P0: disk inventory 278-355, headline extraction, consistency of the standing
benchmarks against the reports that earned them, and prose / tag hygiene of the generated documents.

    python3 -I audit356.py inventory     # P0.1: every build folder and report, with its headline
    python3 -I audit356.py facts         # P0.1: each benchmark quoted in the 356 documents is found in its source report
    python3 -I audit356.py hygiene       # P0.2: zero person-named labels outside backticks, tags present
    python3 -I audit356.py all
Standard library only.
"""
import os, re, sys

ROOT = '/mnt/project-files'

def build_folders():
    out = {}
    for d in sorted(os.listdir(ROOT)):
        m = re.search(r'(\d{3})$', d)
        if m and 278 <= int(m.group(1)) <= 356 and os.path.isdir(os.path.join(ROOT, d)):
            out.setdefault(int(m.group(1)), []).append(d)
    return out

TAGS = ('PROVED', 'COMPUTER-ASSISTED', 'MEASURED', 'CONDITIONAL', 'HEURISTIC', 'OPEN')

def inventory(out=print):
    bf = build_folders(); missing = []; rows = []
    for n in range(278, 356):
        ds = bf.get(n, [])
        rep = [(d, f) for d in ds for f in os.listdir(os.path.join(ROOT, d)) if f == f'build{n}.md']
        if not rep: missing.append(n); continue
        d, f = rep[0]
        txt = open(os.path.join(ROOT, d, f), encoding='utf-8').read()
        title = NAME_RX.sub('[label]', txt.splitlines()[0].lstrip('# ').strip())   # titles are quoted with labels masked
        tags = {t: len(re.findall(r'\b' + re.escape(t) + r'\b', txt)) for t in TAGS}
        rows.append((n, d, len(txt), title, tags))
    for n, d, size, title, tags in rows:
        tg = ' '.join(f'{k[:4]}={v}' for k, v in tags.items() if v)
        out(f'{n} | {d}/build{n}.md | {size:6d} B | {title[:150]} | {tg}')
    out(f'INVENTORY: {len(rows)} of {356 - 278} reports present for 278-355; missing: {missing or "none"}')
    untagged = [n for n, *_, tags in rows if sum(tags.values()) == 0]
    out(f'reports with no status tag at all: {untagged or "none"}')
    return not missing

# Each standing benchmark the 356 documents quote, with the report that must contain it.
FACTS = [
    ('#406 census n <= 10^11', 'baseswitch306/build306.md', r'10¹¹'),
    ('#406 weight 18 closed (wt >= 20)', 'floors338/build338.md', r'wt₃\(2ⁿ\) ≥ 20'),
    ('#406 co-weight 9 closed (<= D - 10)', 'floors338/build338.md', r'D − 10'),
    ('#406 run count R = 4 closed (R >= 5)', 'r4ghost337/build337.md', r'runs₁\(2ⁿ\) ≥ 5'),
    ('#406 weight <= 34 forces n = 8 mod 2,246,166,211,421,844,227,880', 'cyclotail341/build341.md', r'2,246,166,211,421,844,227,880'),
    ('two-bit weight 4 = {40, 768, 1056, 2304} for all exponents', 'twobitfold331/build331.md', r'40, 768, 1056'),
    ('three bits vs two trits: 28, 82, 84, 324', 'primerelay333/build333.md', r'28, 82, 84'),
    ('weight-2 identity: 10, 12, 36', 'milestone320/build320.md', r'10, 12'),
    ('Rung 3a 0.897791 PROVED', 'fibercancel339/build339.md', r'0\.897791'),
    ('coherent fiber rate 0.8944 MEASURED', 'polyfiber342/build342.md', r'0\.8944'),
    ('B32 relay s_min exact to m = 78', 'pingpongtree319/build319.md', r's_min\(78\) = 48'),
    ('rho = 1/2 ratio = 3/4 + (3/8) X', 'coinmix343/build343.md', r'X'),
    ('B32 cone weight <= 28 drops within 106 returns', 'twoshell344/build344.md', r'106'),
    ('3x+1 scan below 2^38', 'collatzcone329/build329.md', r'2³⁸'),
    ('3x+1 cone weight <= 12 drops within 1242 steps', 'collatzjump345/build345.md', r'1242'),
    ('record cell [122224, 122225] extinct at t = 2,364,280', 'bingeexit332/build332.md', r'2,364,280'),
    ('[122224, 122225] extinction restated in 335', 'threeswitch335/build335.md', r'2,364,280'),
    ('[454000, 454001] alive at t >= 1,270,000', 'tuberenewal346/build346.md', r'1,270,000'),
    ('octave record 414,951 at [868684, 868685]', 'tuberenewal346/build346.md', r'414,951'),
    ('renewal law mu* = q/p^2', 'tuberenewal346/build346.md', r'q/p²'),
    ('half tube empty on [1, 10^17)', 'halftube334/build334.md', r'10¹⁷'),
    ('S(r) ~ 1.5510451884 (3/2)^r', 'halftube334/build334.md', r'1\.5510451884'),
    ('window invariance Psi = 0 in base 2q', 'invariance323/build323.md', r'Ψ ≡ 0'),
    ('base dichotomy: every non-power-of-2 base', 'basedichotomy336/build336.md', r'power of 2'),
    ('3x+1 two-child law (one free, one 1-bit child)', 'collatzcone329/build329.md', r'one free child'),
    ('5x+1 cycles 13, 17 keep the floor load-bearing', 'collatzcone329/build329.md', r'13 and 17'),
    ('real-shadow bridge z = y + 7', 'threeswitch335/build335.md', r'z = y \+ 7'),
    ('skew ring bijection via the flip lemma', 'skewadic347/build347.md', r'flip lemma'),
    ('ceiling ring degree t - 1', 'skewcarry348/build348.md', r't − 1'),
    ('ghost shadows are 0: x(W) + delta(W) = 0', 'skewghosts349/build349.md', r'x\(W\) \+ δ\(W\) = 0'),
    ('-9/19 = (100)^inf', 'skewghosts349/build349.md', r'−9/19'),
    ('record law kappa', 'ringdown350/build350.md', r'κ'),
    ('S(n) = 1.55104 (3/2)^n exact to n = 39', 'adelicskew351/build351.md', r'1\.55104'),
    ('volume meter vol <= sigma1^2 <= vol * #S', 'skewduality352/build352.md', r'σ₁'),
    ('3-adic mirror {0, -1}', 'dual32_353/build353.md', r'\{0, −1\}'),
    ('#406 odometer record depth 27 at n = 25458', 'dual32_353/build353.md', r'25458'),
    ('mirror -14 - y unique', 'skewgalois354/build354.md', r'−14 − y'),
    ('negative half-tube record 61 at -2,747,123', 'skewgalois354/build354.md', r'2,747,123'),
    ('-17 word 11110111000', 'skewgalois354/build354.md', r'11110111000'),
    ('witness -1/3 = 1010...', 'skewgibbs355/build355.md', r'−1/3'),
    ('s_min^odd 1, 2, 3, 4 at m = 1, 4, 10, 22', 'skewgibbs355/build355.md', r'm = 1, 4, 10, 22'),
    ('lambda_1 = 0.847 on B32', 'skewgibbs355/build355.md', r'0\.847'),
]

def facts(out=print):
    ok = True
    for name, path, rx in FACTS:
        try: txt = open(os.path.join(ROOT, path), encoding='utf-8').read()
        except OSError: out(f'  [MISSING FILE] {path}'); ok = False; continue
        hit = re.search(rx, txt)
        out(f"  [{'ok' if hit else 'NOT FOUND'}] {name}  <- {path}")
        ok &= bool(hit)
    # consistency: the record cell must not be called alive past its extinction in any 356 document
    for doc in DOCS:
        p = os.path.join(ROOT, doc)
        if not os.path.exists(p): continue
        txt = open(p, encoding='utf-8').read()
        for m in re.finditer(r'\[122224, 122225\][^.\n]{0,80}', txt):
            seg = m.group(0)
            if re.search(r'\balive\b', seg) and not re.search(r'extinct|died|EXTINCT|t = (460,050|1,000,000)|past t = ', seg):
                out(f'  [STALE] {doc}: {seg}'); ok = False
    out(f'FACTS {"PASSED" if ok else "FAILED"}: {sum(1 for _ in FACTS)} benchmarks traced to their reports')
    return ok

DOCS = ['xray322/UNIVERSAL_SEAM_SPEC_V2.md', 'skewspec356/SKEW_ADIC_SPEC.md',
        'harness294/MASTER_BRIEF_278_356.md', 'skewspec356/build356.md', 'harness294/BLINDSPOT_CHALLENGE.md']

# person-named labels (word-bounded; ambiguous English words are left out on purpose)
NAMES = r'''collatz lipschitz haar cauchy boolean möbius mobius moebius lyndon hensel terras lagarias lyapunov markov
fourier cantor walsh hadamard vandermonde gibbs perron frobenius ruelle walters hölder galois hedlund curtis
minkowski kloosterman weil euler gauss fermat riemann dirichlet ramanujan erdős erdos conway krasikov mahler
ostrowski postnikov wronskian kolmogorov shannon bernoulli dedekind kummer legendre jacobi lebesgue banach
hilbert pisot szemerédi furstenberg birkhoff kronecker weyl zeckendorf fibonacci pascal chebyshev stirling
poincaré cesàro liouville thue siegel diophantine turing gödel godel presburger peano hausdorff borel frostman
riesz plancherel parseval bézout bezout wieferich mersenne sierpiński mandelbrot ising boltzmann lagrange
laplace noether grothendieck kolakoski beatty sturmian rauzy lehmer selberg vinogradov littlewood bombieri
nyquist kac schur toeplitz hankel jordan gram schmidt householder krylov lanczos arnoldi rayleigh ritz'''.split()
NAME_RX = re.compile(r'\b(' + '|'.join(re.escape(n) for n in NAMES) + r')\b', re.I)

def strip_code(txt):
    txt = re.sub(r'```.*?```', '', txt, flags=re.S)
    return re.sub(r'`[^`\n]*`', '', txt)

def hygiene(out=print, docs=None):
    ok = True
    for doc in (docs or DOCS):
        p = os.path.join(ROOT, doc)
        if not os.path.exists(p): out(f'  [absent] {doc}'); continue
        txt = open(p, encoding='utf-8').read(); bare = strip_code(txt)
        hits = [(m.group(0), bare[max(0, m.start() - 30): m.end() + 30].replace('\n', ' ')) for m in NAME_RX.finditer(bare)]
        tags = sum(len(re.findall(r'\b' + t + r'\b', txt)) for t in TAGS)
        out(f"  [{'ok' if not hits else 'FAIL'}] {doc}: {len(hits)} person-named labels outside backticks; {tags} status tags")
        for h in hits[:10]: out(f'        {h}')
        ok &= not hits and tags > 0
    out(f'HYGIENE {"PASSED" if ok else "FAILED"}')
    return ok

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    res = True
    if mode in ('inventory', 'all'): res &= inventory()
    if mode in ('facts', 'all'): res &= facts()
    if mode in ('hygiene', 'all'): res &= hygiene()
    sys.exit(0 if res else 1)
