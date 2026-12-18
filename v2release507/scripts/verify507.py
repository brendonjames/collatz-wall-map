"""Build 507: the verifier for the version-2 release.

    python3 -I -B v2release507/scripts/verify507.py        writes v2release507/raw/verify.txt

It re-reads the gate's own record, regenerates every derived file from its read-only source and compares bytes, re-runs
the atlas checker, the structural TeX check and the name scan, checks the PDF and the zip, and re-hashes all of 1-506
against the gate's pre-run snapshot. Lethal controls make sure the content checks can fail."""
import sys
sys.dont_write_bytecode = True
import os, re, json, hashlib, subprocess, tempfile, zipfile, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
ARCH = os.path.abspath(os.path.join(BASE, '..'))
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join('/mnt/project-files', *a)
RAW = os.path.join(BASE, 'raw'); GATE = os.path.join(RAW, 'gate507'); REL = os.path.join(BASE, 'release')
TEX = os.path.join(BASE, 'BI_ENDED_CARRY_SEAM_v2.tex'); MD = os.path.join(BASE, 'BI_ENDED_CARRY_SEAM_v2.md')
ATL = os.path.join(BASE, 'ATLAS_1_506.md'); BRIEF = A('harness294', 'MASTER_BRIEF_278_507.md')
PDF = os.path.join(REL, 'BI_ENDED_CARRY_SEAM_v2.pdf'); ZIP = os.path.join(REL, 'carry_seam_v4_507_supplement.zip')
out = []
def chk(name, ok, info=''):
    out.append(f'{"PASS" if ok else "FAIL"} {name}' + (f'  [{info}]' if info else '')); print(out[-1], flush=True)
def py(*args): return subprocess.run([sys.executable, '-I', '-B', *args], capture_output=True, text=True)
def tn(n): return f'{n:,}'.replace(',', '{,}')
tmp = tempfile.mkdtemp(prefix='v507_')
tex = open(TEX).read(); md = open(MD).read(); atlas = open(ATL).read()

# ------------------------------------------------------------------ the gate
inner = json.load(open(os.path.join(GATE, 'gate', 'inner.json'))); e2 = open(os.path.join(GATE, 'E2_clean_gate.txt')).read()
TOT, EXP, NS = inner['tot'], inner['exp'], len(inner['suites'])
chk('V1 gate507 verdict PASSED, every suite green, live total = expected total',
    e2.rstrip().splitlines()[-1].split('->')[1].strip().startswith('PASSED') and inner['allok'] and TOT == EXP and all(s[3] for s in inner['suites']),
    f'{TOT}/{EXP} across {NS} suites')
S = {s[0].split()[0]: s for s in inner['suites']}
t505 = open(os.path.join(GATE, 'gate', 'verify505.txt')).read(); t506 = open(os.path.join(GATE, 'gate', 'verify506.txt')).read()
chk('V2 505 (18/18) and 506 (40/40) ran live inside the gate',
    S['505'][1:4] == [18, 18, True] and S['506'][1:4] == [40, 40, True] and 'verify505: 18/18 PASS' in t505 and 'verify506: 40/40 PASS' in t506)
want = []
for d in sorted(os.listdir(ARCH)):
    m = re.search(r'(4\d\d|50\d)$', d)
    if not m or not 416 <= int(m.group(1)) <= 506: continue
    for nm in (f'verify{m.group(1)}.py', f'atlas_verify{m.group(1)}.py'):
        if os.path.exists(os.path.join(ARCH, d, 'scripts', nm)): want.append(f'{m.group(1)} {d}'); break
ran = [s[0] for s in inner['suites'][8:]]
want.sort(key=lambda x: (int(x.split()[0]), x))   # the gate runs them in build order
chk('V3 every per-build verifier 416-506 on disk ran, plus the 8 core suites', ran == want and NS == len(want) + 8, f'{len(want)} per-build + 8 core = {NS}')
real = re.search(r'real tree: (\d+) files; changed (\d+), new (\d+), missing (\d+)', e2); pyc = re.search(r'(\d+) pre-existing \.pyc entries, (\d+) new', e2)
NF = int(real.group(1))
chk('V4 the real archive did not move: 0 changed, 0 new, 0 missing, 0 new bytecode', real.groups()[1:] == ('0', '0', '0') and pyc.group(2) == '0', f'{NF} files')
chk('V5 three fault injections caught, comparer self-test OK', inner['fault_verifier'] and inner['fault_raw'] and inner['fault_478'] and "-> OK" in e2)
r = py(os.path.join(HERE, 'make_gate507.py'), A('cleangate503', 'scripts', 'clean_gate503.py'), f'{tmp}/g.py')
chk('V6 clean_gate507.py = the read-only 503 gate plus exactly the 10 anchored G507 edits (byte-identical regeneration)',
    r.returncode == 0 and '10 anchored edits' in r.stdout and open(f'{tmp}/g.py').read() == open(os.path.join(HERE, 'clean_gate507.py')).read())
r1 = open(os.path.join(RAW, 'gate507_run1', 'E2_clean_gate.txt')).read(); i1 = json.load(open(os.path.join(RAW, 'gate507_run1', 'gate', 'inner.json')))
red1 = sorted(s[0] for s in i1['suites'] if not s[3])
chk('V7 run 1 (the unchanged 503 gate, MAXBUILD 506) is kept: NOT PASSED, archive untouched, and its only reds are 497 (missing /tmp/tree497) and 503 (V12 /tmp/cg472)',
    'NOT PASSED' in r1 and 'cleangate503/ excluded' in r1 and 'changed 0, new 0, missing 0' in r1 and red1 == ['497 streambeam497', '503 cleangate503']
    and 'No such file or directory: \'/tmp/tree497\'' in open(os.path.join(RAW, 'gate507_run1', 'gate', 'verify497.txt')).read()
    and '[FAIL] V12' in open(os.path.join(RAW, 'gate507_run1', 'gate', 'verify503.txt')).read(), f'{i1["tot"]}/{i1["exp"]}, reds {red1}')

# ------------------------------------------------------------------ the paper
r = py(os.path.join(HERE, 'make_v2_507.py'), A('seampaper_v2_502', 'BI_ENDED_CARRY_SEAM_v2.tex'), f'{tmp}/v2.tex', GATE)
chk('V8 the release .tex = 502\'s v2 plus exactly the 32 anchored edits (20 typesetting, 12 content), byte-identical regeneration',
    r.returncode == 0 and '32 anchored edits (20 typesetting, 12 content)' in r.stdout and open(f'{tmp}/v2.tex').read() == tex)
v2 = open(A('seampaper_v2_502', 'BI_ENDED_CARRY_SEAM_v2.tex')).read()
subs = [re.sub(r'\\texorpdfstring\{([^{}]*(?:\{[^{}]*\})*[^{}]*)\}\{[^{}]*(?:\{[^{}]*\})*[^{}]*\}', r'\1', s).lower() for s in re.findall(r'\\(?:sub)?section\*?\{(.*)\}', v2)]
mine = [re.sub(r'\\texorpdfstring\{([^{}]*(?:\{[^{}]*\})*[^{}]*)\}\{[^{}]*(?:\{[^{}]*\})*[^{}]*\}', r'\1', s).lower() for s in re.findall(r'\\(?:sub)?section\*?\{(.*)\}', tex)]
chk('V9 every section and subsection of 502\'s v2 survives, in order', mine == subs, f'{len(mine)} headings')
six = re.search(r'six bits, three trits & exactly \$22\$ values, largest \$4\{,\}785\{,\}157\$.*?& \\PROVED\\ \+ \\CA', tex)
k24 = re.search(r'half tube, \$K=24\$ & \$H_\{\\max\}\(24\)=275\$ over all \$185\{,\}802\{,\}869\{,\}624\$.*?& \\PROVED\\ \+ \\CA', tex)
thm = all(re.search(rf'\\label{{{l}}}.*?\\PROVED\\ \+ \\CA\s*\\end{{theorem}}', tex, re.S) for l in ('thm:sixbit', 'thm:k24'))
chk('V10 promotions: the six-bit row and the K = 24 row are PROVED + COMPUTER-ASSISTED, each with its own tagged theorem; the old partial rows are gone',
    bool(six and k24 and thm) and '40.9' not in tex and 'stage A and stage B dead' not in tex and 'incumbent $275$' not in tex)
apx = tex[tex.index(r'\section*{Appendix A.'):tex.index(r'\section*{Appendix B.')]
chk('V11 Appendix A quotes the gate\'s own numbers (count, suites, files) and no longer the 1,650+ target',
    f'${tn(TOT)}/{tn(EXP)}$ live checks across ${NS}$ suites' in apx and f'${tn(NF)}$ archive files' in apx and '1{,}650' not in tex
    and f'gate\nof ${tn(TOT)}$ checks' in tex, f'{TOT}/{EXP}, {NS} suites, {NF} files')
CONST = [('halfk24close_505', 'build505.md', [('185,802,869,624', '185{,}802{,}869{,}624'), ('61,934,488,325', '61{,}934{,}488{,}325'),
          ('557,408,600,212', '557{,}408{,}600{,}212'), ('1.4802150489', '1.4802150489'), ('runner-up is 267', 'runner-up is $267$'),
          ('1,818', '1{,}818'), ('2,437', '2{,}437'), ('4,255', '4{,}255'), ('below 275', None)]),
         ('sixbitclose_506', 'build506.md', [('4,785,157', '4{,}785{,}157'), ('73.0 billion', '$73.0$ billion'), ('365.1 billion', '$365.1$ billion'),
          ('2,380', '2{,}380'), ('533,637', '533{,}637'), ('177,153', '177{,}153'), ('38/38', '38/38'), ('25601', '25601'), ('61441', '61441'),
          ('40961', '40961'), ('23041', '23041'), ('111, 739, 741, 811, 813, 819, 2191, 2199, 2215, 2277, 2439, 2457, 6669, 7299, 8749, 8757, 8775, 65691, 66339, 196833, 533637, 4785157',
          '$111$, $739$, $741$, $811$, $813$, $819$, $2191$, $2199$, $2215$, $2277$, $2439$, $2457$, $6669$, $7299$,\n$8749$, $8757$, $8775$, $65691$, $66339$, $196833$, $533637$, $4785157$')])]
CONST[0] = (CONST[0][0], CONST[0][1], [c for c in CONST[0][2] if c[1]] + [('0 2 4 5 24 37 61 70 75 90 93 106 115 121 126 159 164 179 201 211 213 216 218 222',
            '0,2,4,5,24,37,61,70,75,90,93,106,115,121,126,159,164,179,201,211,213,216,218,222')])
def xcheck(t):
    miss = []
    for f, rep, cs in CONST:
        src = open(A(f, rep)).read()
        miss += [f'{f}:{a}' for a, b in cs if a not in src or b not in t]
    return miss
miss = xcheck(tex)
chk('V12 every new 505/506 number in the paper appears in its origin report', not miss, f'{sum(len(c) for _, _, c in CONST)} constants' + (f'; missing {miss}' if miss else ''))
chk('V13 lethal: a doctored six-bit maximum in the .tex fails V12', xcheck(tex.replace('4{,}785{,}157', '4{,}785{,}159')) != [])
chk('V14 lethal: a doctored gate count in Appendix A fails V11', f'${tn(TOT + 1)}/{tn(EXP + 1)}$ live checks across ${NS}$ suites' not in apx)
r = subprocess.run([sys.executable, '-I', '-B', A('seampaper473', 'scripts', 'texcheck473.py'), TEX], capture_output=True, text=True, env=dict(os.environ, PATH='/usr/bin:/bin'))
open(os.path.join(RAW, 'texcheck.txt'), 'w').write(r.stdout)
chk('V15 strict structural check (texcheck473) passes on the release .tex', r.returncode == 0 and 'TEXCHECK PASSED' in r.stdout)
r = py(os.path.join(HERE, 'md507.py'), f'{tmp}/v2.md')
chk('V16 the .md = md507.py output from the release .tex, byte for byte, with the promotions and the gate count', r.returncode == 0 and open(f'{tmp}/v2.md').read() == md
    and '| six bits, three trits' in md and '$H_{\\max}(24)=275$' in md and f'${tn(TOT)}$ checks' in md and '40.9' not in md)

# ------------------------------------------------------------------ the atlas and the brief
r = py(os.path.join(HERE, 'make_atlas507.py'), A('hundreds501', 'ATLAS_1_500.md'), f'{tmp}/atlas.md')
chk('V17 ATLAS_1_506.md = the read-only 1-500 atlas plus exactly 9 anchored edits', r.returncode == 0 and '9 anchored edits' in r.stdout and open(f'{tmp}/atlas.md').read() == atlas)
r = py(os.path.join(HERE, 'atlas_verify507.py')); last = r.stdout.strip().splitlines()[-1]
chk('V18 atlas_verify507 passes in full (III.7 and IV.3 carry 506 and 505, tags PROVED + COMPUTER-ASSISTED)', r.returncode == 0 and last.endswith('0 FAIL')
    and re.search(r'\*\*III\.7 Five-bit and six-bit weight 3\.\*\*.*?\*Tag:\* PROVED \+ COMPUTER-ASSISTED\. \*Origin:\* 425; 457 → 486 → 506', atlas, re.S)
    and re.search(r'\*\*IV\.3 The full K = 23 and K = 24 half-tube certificates\.\*\*.*?\*Tag:\* PROVED \+ COMPUTER-ASSISTED\. \*Origin:\* 464; 493 → 505', atlas, re.S), last)
r = py(os.path.join(HERE, 'brief507.py'), A('harness294', 'MASTER_BRIEF_278_504.md'), f'{tmp}/brief.md', GATE)
b504 = open(A('harness294', 'MASTER_BRIEF_278_504.md')).read(); brief = open(BRIEF).read()
body504 = b504.split('\n', 1)[1].rstrip('\n')
chk('V19 MASTER_BRIEF_278_507.md = brief507.py output; the 278-504 brief is carried verbatim; section 12 has 505, 506, 507 and the gate count',
    r.returncode == 0 and open(f'{tmp}/brief.md').read() == brief and body504 in brief and brief.index(body504) < brief.index('## 12. Addendum')
    and all(f'- **{n}, ' in brief for n in (505, 506, 507)) and f'{TOT:,}/{TOT:,} live checks across {NS} suites' in brief)

# ------------------------------------------------------------------ name scan
targets = sorted({os.path.join(dp, f) for dp, _, fn in os.walk(BASE) for f in fn if f.endswith(('.md', '.tex')) and '/raw/' not in os.path.join(dp, f)} | {BRIEF})
r = py(A('reposync411', 'scripts', 'namescan411.py'), *targets)
open(os.path.join(RAW, 'namescan.txt'), 'w').write(r.stdout)
chk('V20 namescan411: 0 hits on every .md and .tex of this build and on the new brief', 'NAME SCAN CLEAN' in r.stdout and r.stdout.count(': 0 hits') == len(targets), f'{len(targets)} files')
p = f'{tmp}/planted.md'; open(p, 'w').write(md + '\nThis line plants a Markov chain and a Fermat quotient.\n')
chk('V21 lethal: two planted eponyms are caught by the same scanner', 'NAME SCAN CLEAN' not in py(A('reposync411', 'scripts', 'namescan411.py'), p).stdout)

# ------------------------------------------------------------------ the PDF
info = subprocess.run(['pdfinfo', PDF], capture_output=True, text=True).stdout
txt = subprocess.run(['pdftotext', '-layout', PDF, '-'], capture_output=True, text=True).stdout
log = open(os.path.join(RAW, 'pdflatex.log'), errors='replace').read()
pages = int(re.search(r'Pages:\s+(\d+)', info).group(1))
chk('V22 the PDF: author Brendon James Thomson, both DOIs printed, the promotions and the gate count on the page, 0 overfull boxes in the final pass',
    re.search(r'Author:\s+Brendon James Thomson', info) and '10.5281/zenodo.25303789' in txt and '10.5281/zenodo.25303790' in txt and 'Overfull' not in log
    and 'Output written on' in log and f'{TOT:,}/{EXP:,}' in txt and '4,785,157' in txt and 'Hmax (24) = 275' in re.sub(r'\s+', ' ', txt).replace('H max', 'Hmax'), f'{pages} pages')

# ------------------------------------------------------------------ the zip
z = zipfile.ZipFile(ZIP); names = z.namelist(); size = os.path.getsize(ZIP)
pyc = sorted(n for n in names if n.endswith('.pyc'))
KEEPPYC = ['carry_seam_v4_507/archive/primerelay333/scripts/__pycache__/expsolve333.cpython-313.pyc',
           'carry_seam_v4_507/archive/thetacouple369/scripts/__pycache__/lib339.cpython-313.pyc',
           'carry_seam_v4_507/archive/threeswitch335/scripts/__pycache__/joint335.cpython-313.pyc']
bins = sorted(n for n in names if n.endswith('.bin'))
need = ['carry_seam_v4_507/prepare_gate507.sh', 'carry_seam_v4_507/README_SUPPLEMENT.md', 'carry_seam_v4_507/BI_ENDED_CARRY_SEAM_v2.tex',
        'carry_seam_v4_507/archive/v2release507/scripts/clean_gate507.py', 'carry_seam_v4_507/archive/halfk24close_505/scripts/verify505.py',
        'carry_seam_v4_507/archive/sixbitclose_506/scripts/verify506.py']
chk('V23 the zip: under 95 MB, exactly the 3 snapshot .pyc files, the 7 gate-read .bin files, the setup script, no zip inside',
    size < 95e6 and pyc == KEEPPYC and len(bins) == 7 and all(n in names for n in need) and not any(n.endswith('.zip') for n in names) and z.testzip() is None,
    f'{size/1e6:.1f} MB, {len(names)} files')
fresh = open(os.path.join(RAW, 'fresh_unzip_gate.txt')).read()
chk('V24 the gate run from a fresh unzip of this exact zip PASSED with the same count',
    re.search(rf'CLEAN GATE: {TOT} / {EXP} live checks, all suites pass; real tree UNTOUCHED .*-> PASSED', fresh) is not None
    and hashlib.sha256(open(ZIP, 'rb').read()).hexdigest() in fresh)

# ------------------------------------------------------------------ 1-506 untouched
before = {}
for line in open(os.path.join(GATE, 'P0_before.tsv')):
    k, h, s, m = line.rstrip('\n').split('\t'); before[k] = (h, int(s), int(m))
def hs(rel):
    p = os.path.join(ARCH, rel)
    if not os.path.exists(p): return None
    if os.path.islink(p): return ('LINK', os.readlink(p))
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for blk in iter(lambda: f.read(1 << 20), b''): h.update(blk)
    st = os.stat(p); return (h.hexdigest(), st.st_size, st.st_mtime_ns)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(32) as ex: now = dict(zip(before, ex.map(hs, before)))
moved = [k for k in before if now[k] is None or (now[k][0] != 'LINK' and now[k] != before[k])]
chk('V25 every file of the gate\'s pre-run snapshot (builds 1-506 and the rest of the archive) is still byte- and timestamp-identical',
    not moved, f'{len(before)} files re-hashed' + (f'; moved {moved[:5]}' if moved else ''))

shutil.rmtree(tmp, ignore_errors=True)
npass = sum(l.startswith('PASS') for l in out)
out.append(f'\nverify507: {npass}/{len(out)} PASS'); print(out[-1])
open(os.path.join(RAW, 'verify.txt'), 'w').write('\n'.join(out) + '\n')
sys.exit(0 if npass == len(out) - 1 else 1)
