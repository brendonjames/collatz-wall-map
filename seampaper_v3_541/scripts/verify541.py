#!/usr/bin/env python3
"""Build 541 verifier. Writes seampaper_v3_541/raw/verify.txt, raw/texcheck.txt, raw/harness.txt and raw/namescan.txt only
(scratch work in a temp dir that is removed).  Usage: python3 -I -B seampaper_v3_541/scripts/verify541.py"""
import sys, os, re, shutil, subprocess, tempfile, importlib.util
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..'))
ARCH = os.path.abspath(os.path.join(B, '..')); PF = '/mnt/project-files'
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join(PF, *a)
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
tc = load('tc', A('seampaper473', 'scripts', 'texcheck473.py')); ns = load('ns', A('reposync411', 'scripts', 'namescan411.py'))
TEX = os.path.join(B, 'BI_ENDED_CARRY_SEAM_v3.tex'); MD = os.path.join(B, 'BI_ENDED_CARRY_SEAM_v3.md'); V2 = A('seampaper_v2_502', 'BI_ENDED_CARRY_SEAM_v2.tex')
tex = open(TEX).read(); md = open(MD).read(); v2 = open(V2).read()
EXTRA = [('beam262k_537', 'build537.md', ['23,379', '61, 115, 0', 'K = 28..135', 'Tmax(67) = 61', '60.26']),
         ('atomladder539', 'build539.md', ['17,490', '87%', '0.91936', '0.93319', '0.89201', '0.0090', '0.9470', '53 resolved slices', 'T_cell = 131 and T\\* = 129'])]
EXTRA_TEX = ['262{,}144', '61,115,0', '17{,}490', '0.91936', '0.93319', '0.89201', '0.9470', '$53$ slices']
out = []
def chk(name, ok, detail=''):
    out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else '')); print(out[-1], flush=True)

errs, stats = tc.check(TEX)
chk('V1 the v3 .tex passes the strict structural check (braces, environments, math delimiters, refs, macros)', not errs, f'{stats}')
est = stats['words'] / 430 + stats['tables'] * 0.35
chk('V2 length in the 22-30 page band at 11pt (v2 was about 21)', 22 <= est <= 30, f'about {est:.1f} pages')
AUTHOR = re.compile(r'^.*(Brendon James Thomson|zenodo\.25303789|zenodo\.25303790).*$', re.M)
with tempfile.TemporaryDirectory() as d:
    bad = []
    for i, (a, b) in enumerate([(r'\end{theorem}', r'\end{lemma}'), (r'$m^*$', r'$m^*'), (r'\ref{sec:key7}', r'\ref{sec:nosuch}'), ('}\n', '\n')]):
        p = f'{d}/bad{i}.tex'; open(p, 'w').write(tex.replace(a, b, 1)); bad.append(bool(tc.check(p)[0]))
    chk('V3 lethal controls: crossed environment, odd $, dangling ref to the new Key 7.0 section, dropped brace each fail', all(bad), f'{bad}')
    raw_md, raw_tex = ns.scan(MD), ns.scan(TEX)
    pm, pt = f'{d}/md.md', f'{d}/tex.tex'
    open(pm, 'w').write(AUTHOR.sub('', md)); open(pt, 'w').write(AUTHOR.sub('', tex))
    chk('V4 name scan: 0 eponym hits on the .md and the .tex, raw and with the author and DOI lines exempted', not ns.scan(pm) and not ns.scan(pt) and not raw_md and not raw_tex, f'raw {len(raw_md)} / {len(raw_tex)}')
    p = f'{d}/planted.md'; open(p, 'w').write(md + '\nThis line plants a Markov chain and a Fermat quotient.\n')
    chk('V5 lethal control: a planted line with two eponyms is caught by the same scanner', len(ns.scan(p)) == 2)
    p = f'{d}/regen.md'
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'md541.py'), p], capture_output=True, text=True)
    chk('V6 the Markdown edition is exactly what md541.py makes from the current .tex', r.returncode == 0 and open(p).read() == md)
    p = f'{d}/regen.tex'
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'make_v3_541.py'), V2, p], capture_output=True, text=True)
    chk('V7 v3 = the read-only v2 source plus exactly the 19 anchored edits and 4 fills of make_v3_541.py (byte-identical regeneration)',
        r.returncode == 0 and open(p).read() == tex and '19 anchored edits' in r.stdout and '4 fills' in r.stdout, r.stdout.strip()[-70:])
    p = f'{d}/broken.tex'; open(p, 'w').write(v2.replace(r'\subsection{The post-seam identity in practice}', r'\subsection{The post-seam identity}', 1))
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'make_v3_541.py'), p, f'{d}/x.tex'], capture_output=True, text=True)
    chk('V8 lethal control: a v2 source with one anchor altered makes the builder stop (no silent partial edit)', r.returncode != 0 and 'anchor' in (r.stdout + r.stderr) and not os.path.exists(f'{d}/x.tex'))
kept = re.findall(r'\\subsection\{([^}]*)\}', v2)
chk('V9 every v2 subsection survives in v3 (nothing deleted, only extended)', all('\\subsection{' + s + '}' in tex for s in kept), f'{len(kept)} subsections')
chk('V10 the new parts are present: What is new in version 3, Keys 6.1 and 7.0 subsection, and the Version 3 gate paragraph',
    all(n in tex for n in ('What is new in version 3', r'\label{sec:key7}', r'\paragraph{Version 3.}', 'MAXBUILD = 541')))
labs = set(re.findall(r'\\begin\{(?:theorem|lemma)\}[^\n]*\\label\{((?:thm|lem):[a-z]+)\}', tex))
chk('V11 all ten labelled statements of v2 are still numbered and labelled',
    {'thm:surj', 'thm:countdown', 'thm:overlap', 'thm:ratcycle', 'thm:ghost', 'thm:lattice', 'thm:refund', 'thm:horizon', 'thm:sizecap', 'lem:gap'} <= labs, f'{len(labs)} labels')
envs = re.findall(r'\\begin\{(theorem|lemma|proposition|corollary)\}(.*?)\\end\{\1\}', tex, re.S)
untagged = [e[1][:40] for e in envs if not re.search(r'\\(PROVED|CA|MEAS|COND|HEUR|OPEN)\b', e[1])]
# every new paragraph carries a tag: split the inserted text into sentences ending a claim and require a tag per edit block
new_blocks = [b for b in tex.split('\n\n') if b not in v2 and ('build 5' in b or 'builds 5' in b)]
untag_blocks = [b[:50] for b in new_blocks if not re.search(r'\\(PROVED|CA|MEAS|COND|HEUR|OPEN)\b', b) and not b.lstrip().startswith(('\\title', '\\subsection', 'Version~2 was assembled')) and 'Version 3.' not in b]   # title block and the what-is-new summary page point to tagged sections
chk('V12 every theorem carries a status tag, and every new paragraph that reports a 505-540 result carries at least one', not untagged and not untag_blocks, f'{len(envs)} statements, {len(new_blocks)} new blocks; untagged {untag_blocks[:2]}')
chk('V13 author credit and both DOIs (concept 25303789, v1 25303790) on the title block of both editions, with Version 3',
    'Brendon James Thomson' in tex and 'Brendon James Thomson' in md and all(x in tex and x in md for x in ('10.5281/zenodo.25303789', '10.5281/zenodo.25303790'))
    and r'\large Version 3' in tex and '(Version 3)' in md)
X = [('halfk24close_505', 'build505.md', ['275', '557,408,600,212']), ('sixbitclose_506', 'build506.md', ['22 census values']),
     ('hypercarry510', 'build510.md', ['(S_t − r)/8^t = −9^(−t)·(y_t + 5)']), ('cubecomplexity515', 'build515.md', ['δ* = 1 − log 8 / log 9 ≈ 0.0536']),
     ('relaysweep519', 'build519.md', ['v₂(e₇ − e₃) = 2', '2^(K−1)']), ('mitm3way520', 'build520.md', ['2^128.79', 'K = 64']),
     ('multistepneff509', 'build509.md', ['2^(3k−1)', 'depth-30']), ('occupancylock512', 'build512.md', ['Z_(d+1)(F_r) = Z_d(F_(r+1)) + I_(d+1)(F_r)']),
     ('injectionbound514', 'build514.md', ['θ* = 4γ', '0.0754']), ('calendarproof517', 'build517.md', ['2^(3+3j)']),
     ('tau86close_516', 'build516.md', ['τ_83 = τ_84 = τ_85 = 52', 'τ_86 = 53']), ('key61arena513', 'build513.md', ['150/150']), ('key7arena521', 'build521.md', ['193', '197']),
     ('floors54_522', 'build522.md', ['1,450', '30,465', '665']), ('rayclash523', 'build523.md', ['307', '19 zeros', '25 seconds']),
     ('coweight12c_524', 'build524.md', ['j = 4..22', '19 top leaves']), ('r5fourlevel525', 'build525.md', ['1.866·10¹³', '1458']),
     ('twobit17lift_526', 'build526.md', ['invisible']), ('threebitw4_k16_527', 'build527.md', ['7 of 64']), ('sevenbitw3_528', 'build528.md', ['57 solutions', 'k ≤ 220']),
     ('wholeline529', 'build529.md', ['1.116950', '0.922337']), ('eighthmoment530', 'build530.md', ['3^(k−1)6^(k−1)', '2^(−½)']),
     ('dip70close_531', 'build531.md', ['w_min(2^69) ≥ 10', '2^14·3^7']), ('fatwindow532', 'build532.md', ['47,393']),
     ('nextladders533', 'build533.md', ['(306, 485)', '80,000', '0.0046', '1/8']), ('anchoredshare534', 'build534.md', ['349,406', '0.81', '0.68']),
     ('stripswap535', 'build535.md', ['mL + 8U', '25,000']), ('halfk25stem_536', 'build536.md', ['279', '2.35%']),
     ('kin26_foliage538', 'build538.md', ['0.99726', '1.00379', '0.351', '0.373', '0.466', '0.380'])] + EXTRA
miss = [f'{f}:{c}' for f, r_, cs in X for c in cs if c not in open(A(f, r_)).read()]
chk(f'V14 every new number in v3 appears verbatim in its origin build report ({len(X)} reports, {sum(len(c) for _, _, c in X)} constants)', not miss, f'missing {miss}' if miss else '')
num = ['275', '557{,}408{,}600{,}212', '0.0536', '2^{128.79}', '0.0754', '1{,}450', '30{,}465', '307', '1.866', '1.116950', '0.922337', '47{,}393',
       '80{,}000', '0.0046', '349{,}406', 'mL+8U', '25{,}000', '279', '0.99726', '1.00379'] + EXTRA_TEX
chk('V15 and each of those numbers is quoted in the v3 source', all(n in tex for n in num), f'{[n for n in num if n not in tex]}')
honest = [r'so the ratio stays \COND', r'$|k|=1$ holds for every $L$ rests on a non-approximation bound', r'whether $70$ is a second certified dip is \OPEN',
          r'weight $54$ & $1{,}450$ of $30{,}465$ cells certified, all $665$ weakest included (build 522) & \OPEN\ (priced)', r'$20$ zeros is \OPEN']
chk('V16 honesty: c_closed/c_open stays CONDITIONAL, |k| = 1 for every L is CONDITIONAL, weight 54, 20 zeros and the 70 dip stay OPEN', all(h in tex for h in honest), f'{[h[:30] for h in honest if h not in tex]}')
chk('V17 the score row is unchanged (strict 5/7, workshop 6/7 for Key 7.0)', r'\textbf{7.0} & 4/4 & $\tfrac12$ & $\tfrac12$ & 1 & \textbf{5/7} & \textbf{6/7}' in tex)
have = [t for t in ('pdflatex', 'tectonic', 'xelatex', 'lualatex') if shutil.which(t)]
pdf = os.path.join(B, 'BI_ENDED_CARRY_SEAM_v3.pdf')
chk('V18 PDF: no TeX engine in the container, so no PDF is claimed (structural validator used instead)', (not have and not os.path.exists(pdf)) or (have and os.path.exists(pdf)), f'engines: {have or "none"}')
tcout = subprocess.run([sys.executable, '-I', '-B', A('seampaper473', 'scripts', 'texcheck473.py'), TEX], capture_output=True, text=True).stdout
open(os.path.join(B, 'raw', 'texcheck.txt'), 'w').write(tcout)
chk('V19 texcheck473 prints TEXCHECK PASSED on the v3 source (raw/texcheck.txt)', 'TEXCHECK PASSED' in tcout)
h = subprocess.run([sys.executable, '-I', '-B', A('harness294', 'blindspot_harness.py'), '--selftest'], capture_output=True, text=True)
open(os.path.join(B, 'raw', 'harness.txt'), 'w').write(h.stdout + h.stderr)
chk('V20 blind-spot harness self-test passes (raw/harness.txt)', h.returncode == 0)
scan = []
for f in ('BI_ENDED_CARRY_SEAM_v3.md', 'BI_ENDED_CARRY_SEAM_v3.tex', 'build541.md'):
    p = os.path.join(B, f)
    if not os.path.exists(p): scan.append(f'{f}: MISSING'); continue
    r = subprocess.run([sys.executable, '-I', '-B', A('reposync411', 'scripts', 'namescan411.py'), p], capture_output=True, text=True)
    scan.append(f'{f}: rc {r.returncode} :: {r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""}')
open(os.path.join(B, 'raw', 'namescan.txt'), 'w').write('\n'.join(scan) + '\n')
chk('V21 namescan411 CLI: 0 hits on the .md, the .tex and build541.md (raw/namescan.txt)', all(' rc 0 ' in s and 'NAME SCAN CLEAN' in s for s in scan), '; '.join(scan))
pyc = [os.path.join(dp, f) for dp, dn, fn in os.walk(B) for f in fn if f.endswith('.pyc')] + [dp for dp, dn, fn in os.walk(B) if dp.endswith('__pycache__')]
chk('V22 no bytecode anywhere in seampaper_v3_541/', not pyc)
np_ = sum(l.startswith('[PASS]') for l in out)
out.append(f'\nverify541: {np_} PASS, {len(out) - np_} FAIL')
print(out[-1]); open(os.path.join(B, 'raw', 'verify.txt'), 'w').write('\n'.join(out) + '\n')
sys.exit(0 if np_ == len(out) - 1 else 1)
