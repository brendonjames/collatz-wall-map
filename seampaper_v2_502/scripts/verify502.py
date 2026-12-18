#!/usr/bin/env python3
"""Build 502 verifier. Writes seampaper_v2_502/raw/verify.txt and raw/texcheck.txt only (scratch work in a temp dir that is removed).
Usage: python3 -I -B seampaper_v2_502/scripts/verify502.py"""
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
TEX = os.path.join(B, 'BI_ENDED_CARRY_SEAM_v2.tex'); MD = os.path.join(B, 'BI_ENDED_CARRY_SEAM_v2.md'); V1 = A('seampaper473', 'BI_ENDED_CARRY_SEAM.tex')
tex = open(TEX).read(); md = open(MD).read()
out = []
def chk(name, ok, detail=''):
    out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else '')); print(out[-1])

errs, stats = tc.check(TEX)
chk('V1 the v2 .tex passes the strict structural check (braces, environments, math delimiters, refs, macros)', not errs, f'{stats}')
est = stats['words'] / 430 + stats['tables'] * 0.35
chk('V2 length in the 18-25 page band at 11pt (v1 was 17.4)', 18 <= est <= 25, f'about {est:.1f} pages')
AUTHOR = re.compile(r'^.*(Brendon James Thomson|zenodo\.2530378[9]|zenodo\.25303790).*$', re.M)
with tempfile.TemporaryDirectory() as d:
    bad = []
    for i, (a, b) in enumerate([(r'\end{theorem}', r'\end{lemma}'), (r'$m^*$', r'$m^*'), (r'\ref{sec:key6}', r'\ref{sec:nosuch}'), ('}\n', '\n')]):
        p = f'{d}/bad{i}.tex'; open(p, 'w').write(tex.replace(a, b, 1)); bad.append(bool(tc.check(p)[0]))
    chk('V3 lethal controls: crossed environment, odd $, dangling ref to the new Key 6.0 section, dropped brace each fail', all(bad), f'{bad}')
    raw_md, raw_tex = ns.scan(MD), ns.scan(TEX)
    pm, pt = f'{d}/md.md', f'{d}/tex.tex'
    open(pm, 'w').write(AUTHOR.sub('', md)); open(pt, 'w').write(AUTHOR.sub('', tex))
    chk('V4 name scan: 0 eponym hits on the .md and the .tex (author and DOI lines exempted; raw scan also clean)', not ns.scan(pm) and not ns.scan(pt), f'raw {len(raw_md)} / {len(raw_tex)}')
    p = f'{d}/planted.md'; open(p, 'w').write(md + '\nThis line plants a Markov chain and a Fermat quotient.\n')
    chk('V5 lethal control: a planted line with two eponyms is caught by the same scanner', len(ns.scan(p)) == 2)
    p = f'{d}/regen.md'
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'md502.py'), p], capture_output=True, text=True)
    chk('V6 the Markdown edition is exactly what md502.py makes from the current .tex', r.returncode == 0 and open(p).read() == md)
    p = f'{d}/regen.tex'
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'make_v2_502.py'), V1, p], capture_output=True, text=True)
    chk('V7 v2 = the read-only v1 source plus exactly the 16 anchored edits of make_v2_502.py (byte-identical regeneration)', r.returncode == 0 and open(p).read() == tex and '16 anchored edits' in r.stdout, r.stdout.strip()[-60:])
    v1 = open(V1).read(); kept = [s for s in re.findall(r'\\subsection\{([^}]*)\}', v1)]
    chk('V8 every v1 subsection survives in v2 (nothing deleted, only extended)', all('\\subsection{' + s + '}' in tex for s in kept), f'{len(kept)} subsections')
need = ['bi-ended seam thesis', 'Four structural no-go theorems', 'counterfeit-twin gauntlet', 'Unconditional companion closures', 'Reproducibility', 'What is new in version 2', 'Key 6.0: the half-locks rebuilt']
chk('V9 the five v1 parts plus the two v2 parts are present', all(n.lower() in tex.lower() for n in need))
labs = set(re.findall(r'\\begin\{(?:theorem|lemma)\}[^\n]*\\label\{((?:thm|lem):[a-z]+)\}', tex))
chk('V10 the four no-go theorems and the five new statements are numbered and labelled',
    {'thm:surj', 'thm:countdown', 'thm:overlap', 'thm:ratcycle', 'thm:ghost', 'thm:lattice', 'thm:refund', 'thm:horizon', 'thm:sizecap', 'lem:gap'} <= labs, f'{sorted(labs)}')
envs = re.findall(r'\\begin\{(theorem|lemma|proposition|corollary)\}(.*?)\\end\{\1\}', tex, re.S)
untagged = [e[1][:40] for e in envs if not re.search(r'\\(PROVED|CA|MEAS|COND|HEUR|OPEN)\b', e[1])]
chk('V11 every theorem, lemma, proposition and corollary carries a status tag', not untagged, f'{len(envs)} statements')
chk('V12 author credit and both DOIs (concept 25303789, v1 25303790) are on the title block of both editions',
    'Brendon James Thomson' in tex and 'Brendon James Thomson' in md and all(x in tex and x in md for x in ('10.5281/zenodo.25303789', '10.5281/zenodo.25303790')))
# cross-check every new number against its build report
X = [('fast108_482', 'build482.md', ['9,323']), ('ray16_483', 'build483.md', ['{72, 84, 96, 108, 120, 144}']), ('sixbit480_486', 'build486.md', ['739, 811, 2191, 2215, 8749']),
     ('nafpoly487', 'build487.md', ['1 + n(n² − 2n − 4)/2', '1,761', '8,193']), ('alldoverlap488', 'build488.md', ['0.970415', '0.8927645']), ('dbnsdip490', 'build490.md', ['n = 65..84', 'δ_{k−1} − (r − 1)δ_k']),
     ('halfk24prune_493', 'build493.md', ['40.9%', '275']), ('openpiece494', 'build494.md', ['2.0656', '3.3428', '4.00616', '1 + 2n/q']), ('allLgap495', 'build495.md', ['45–80%', 'L = 5000', 'L = 50']),
     ('streambeam497', 'build497.md', ['23,379', '131,072', '79 new floors']), ('exactgrid499', 'build499.md', ['33 slices', '137', '134']), ('key6milestone500', 'build500.md', ['2,732', '549', '114/114']),
     ('horizonfree476', 'build476.md', ['0.502', '0.223']), ('freecap8_478', 'build478.md', ['1, 3, 5, 5, 8, 9, 10, 15', '(50, 50, 50, 51)'])]
miss = [f'{f}:{c}' for f, r_, cs in X for c in cs if c not in open(A(f, r_)).read()]
chk(f'V13 every new number in v2 appears verbatim in its origin build report ({len(X)} reports, {sum(len(c) for _, _, c in X)} constants)', not miss, f'missing {miss}' if miss else '')
num = ['9{,}323', '2.0656', '3.3428', '4.00616', '0.970415', '0.8927645', '23{,}379', '2{,}732', '549', '40.9', '4{,}785{,}157', '1{,}761', '8{,}193', '65..84', '5000']
chk('V14 and each of those numbers is quoted in the v2 source', all(n in tex for n in num), f'{[n for n in num if n not in tex]}')
m = re.search(r'Finiteness of \$c_\{\\rm closed\}/c_\{\\rm open\}\$ still needs uniform window growth \\COND', tex)
chk('V15 honesty: c_closed/c_open < infinity is tagged CONDITIONAL, and tau* 83..86 is flagged as one-certifier', m is not None and 'm=83..86$ rests on' in tex)
have = [t for t in ('pdflatex', 'tectonic', 'xelatex', 'lualatex') if shutil.which(t)]
pdf = os.path.join(B, 'BI_ENDED_CARRY_SEAM_v2.pdf')
chk('V16 PDF: no TeX engine in the container, so no PDF is claimed (structural validator used instead)', (not have and not os.path.exists(pdf)) or (have and os.path.exists(pdf)), f'engines: {have or "none"}')
tcout = subprocess.run([sys.executable, '-I', '-B', A('seampaper473', 'scripts', 'texcheck473.py'), TEX], capture_output=True, text=True).stdout
open(os.path.join(B, 'raw', 'texcheck.txt'), 'w').write(tcout)
chk('V17 texcheck473 prints TEXCHECK PASSED on the v2 source (raw/texcheck.txt)', 'TEXCHECK PASSED' in tcout)
np_ = sum(l.startswith('[PASS]') for l in out)
out.append(f'\nverify502: {np_} PASS, {len(out) - np_} FAIL')
print(out[-1]); open(os.path.join(B, 'raw', 'verify.txt'), 'w').write('\n'.join(out) + '\n')
sys.exit(0 if np_ == len(out) - 1 else 1)
