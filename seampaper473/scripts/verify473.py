#!/usr/bin/env python3
"""Build 473 verifier. Writes seampaper473/raw/verify.txt only (scratch work goes to a temp dir that is removed).
Run from the project root: python3 -I -B seampaper473/scripts/verify473.py"""
import sys, os, re, subprocess, tempfile, importlib.util
sys.dont_write_bytecode = True
ROOT = '/mnt/project-files'; B = f'{ROOT}/seampaper473'
TEX = f'{B}/BI_ENDED_CARRY_SEAM.tex'; MD = f'{B}/BI_ENDED_CARRY_SEAM.md'
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
tc = load('tc', f'{B}/scripts/texcheck473.py'); ns = load('ns', f'{ROOT}/reposync411/scripts/namescan411.py')
out = []; npass = 0; ntot = 0
def chk(name, ok, detail=''):
    global npass, ntot
    ntot += 1; npass += bool(ok); out.append(f'[{"PASS" if ok else "FAIL"}] {name}' + (f'  ({detail})' if detail else ''))
tex = open(TEX).read(); md = open(MD).read()

errs, stats = tc.check(TEX)
chk('V1 the .tex passes the structural check (braces, environments, math delimiters, refs)', not errs, f'{stats}')
est = stats['words'] / 430 + stats['tables'] * 0.35
chk('V2 length in the 15-20 page band at 11pt (430 words a page plus table space)', 15 <= est <= 20, f'about {est:.1f} pages')
with tempfile.TemporaryDirectory() as d:
    bad = []
    for i, (a, b) in enumerate([(r'\end{theorem}', r'\end{lemma}'), (r'$m^*$', r'$m^*'), (r'\ref{thm:ghost}', r'\ref{thm:nosuch}'), ('}\n', '\n')]):
        p = f'{d}/bad{i}.tex'; open(p, 'w').write(tex.replace(a, b, 1)); bad.append(bool(tc.check(p)[0]))
    chk('V3 lethal controls: a crossed environment, an odd $, a dangling ref and a dropped brace each fail the check', all(bad), f'{bad}')
    h_md = ns.scan(MD); h_tex = ns.scan(TEX)
    chk('V4 name scan: 0 hits on the Markdown edition and 0 on the LaTeX source', not h_md and not h_tex, f'{len(h_md)} / {len(h_tex)}')
    p = f'{d}/planted.md'; open(p, 'w').write(md + '\nThis line plants a Markov chain and a Fermat quotient.\n')
    chk('V5 lethal control: a planted line with two eponyms is caught by the same scanner', len(ns.scan(p)) == 2)
    p = f'{d}/regen.md'
    r = subprocess.run(['python3', '-I', '-B', f'{B}/scripts/md473.py', p], capture_output=True, text=True, cwd=ROOT)
    chk('V6 the Markdown edition is exactly what md473.py makes from the current .tex', r.returncode == 0 and open(p).read() == md)
need = ['bi-ended seam thesis', 'Four structural no-go theorems', 'counterfeit-twin gauntlet', 'Unconditional companion closures', 'Reproducibility']
chk('V7 the five parts the queue asked for are all there', all(n.lower() in tex.lower() for n in need))
labs = re.findall(r'\\begin\{theorem\}[^\n]*\\label\{(thm:[a-z]+)\}', tex)
chk('V8 the four no-go theorems are stated as numbered theorems (product modulus, countdown, overlap wall, rational cycles + ghosts)',
    {'thm:surj', 'thm:countdown', 'thm:overlap', 'thm:ratcycle', 'thm:ghost'} <= set(labs), f'{labs}')
envs = re.findall(r'\\begin\{(theorem|lemma|proposition|corollary)\}(.*?)\\end\{\1\}', tex, re.S)
untagged = [e[1][:40] for e in envs if not re.search(r'\\(PROVED|CA|MEAS|COND|HEUR|OPEN)\b', e[1])]
chk('V9 every theorem, lemma, proposition and corollary carries a status tag', not untagged, f'{len(envs)} statements, untagged: {untagged}')
tags = set(re.findall(r'\*\*\[([A-Z-]+)\]\*\*', md))
chk('V10 the Markdown uses exactly the six status tags, no others', tags == {'PROVED', 'COMPUTER-ASSISTED', 'MEASURED', 'CONDITIONAL', 'HEURISTIC', 'OPEN'}, f'{sorted(tags)}')
# numbers quoted in the paper, checked against the build reports that hold them
facts = [('377{,}116{,}958{,}760{,}730{,}747{,}068{,}258{,}043', 'freecarry447/build447.md', '377,116,958,760,730,747,068,258,043'),
         ('79{,}699{,}774{,}322{,}057{,}803', 'd18sieve471/build471.md', '79,699,774,322,057,803'),
         ('3.45918305654706262389', 'closeddrip392/build392.md', '3.45918305654706262389'),
         ('1.55104518844769809173', 'harness294/MASTER_BRIEF_278_444.md', '1.55104518844769809173'),
         ('13{,}044.40', 'logoracle460/build460.md', '13,044.40'), ('1{,}800.92', 'logoracle460/build460.md', '1,800.92'),
         ('59{,}599', 'logoracle460/build460.md', '59,599'), ('3{,}370{,}675{,}156', 'beta5merge443/build443.md', '3,370,675,156'),
         ('35{,}217', 'spinerace436/build436.md', '35,217'), ('726/35', 'softtree441/build441.md', '726/35'),
         ('268{,}435{,}454', 'twinexit401/build401.md', '268,435,454'), ('0.2188663', 'logoracle460/build460.md', '0.2188663'),
         ('$1{,}258/1{,}258$', 'readonlygate472/raw/E2_clean_gate.txt', '1258 / 1258'), ('\\ge 50$ (build 421', 'harness294/MASTER_BRIEF_278_444.md', '**≥ 50** (421)'),
         ('$\\le D-44$ (build 421)', 'harness294/MASTER_BRIEF_278_444.md', '**D − 44** (421)')]
miss = [a for a, f, s in facts if a not in tex or s not in open(f'{ROOT}/{f}').read()]
chk(f'V11 {len(facts)} quoted numbers appear in the paper and in the build report they come from', not miss, f'missing: {miss}')
chk('V12 honesty: the uncertified targets are tagged OPEN in the paper (weight 52 for all n, D-13 global, D-48 off-ray, locks 5a and 5b)',
    all(re.search(pat, tex, re.S) for pat in [r'weight \$52\$.*?\\OPEN', r'\$D-13\$ global.*?\\OPEN', r'\$D-48\$ off-ray.*?\\OPEN', r'infinitely many switches; \\OPEN', r'and horizon\. \\OPEN']))
out.append(f'VERIFY 473: {npass}/{ntot}')
os.makedirs(f'{B}/raw', exist_ok=True)
open(f'{B}/raw/verify.txt', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
sys.exit(0 if npass == ntot else 1)
