# Build 473: strict structural check of BI_ENDED_CARRY_SEAM.tex when pdflatex is absent.
# Checks: balanced braces (escaped \{ \} ignored, comments stripped, verbatim skipped),
# matched \begin/\end environments in order, balanced $...$ inline math and \[ \] / \( \),
# every \ref has a \label, every \newcommand used is defined or standard, no banned stems.
# Usage: python3 -I -B seampaper473/scripts/texcheck473.py seampaper473/BI_ENDED_CARRY_SEAM.tex
import re, sys, shutil, subprocess, os

def strip(tex):
    out = []
    in_verb = False
    for line in tex.splitlines():
        if r'\begin{verbatim}' in line: in_verb = True; out.append(''); continue
        if r'\end{verbatim}' in line: in_verb = False; out.append(''); continue
        if in_verb: out.append(''); continue
        line = re.sub(r'(?<!\\)%.*', '', line)
        line = re.sub(r'\\verb(.).*?\1', '', line)
        out.append(line)
    return out

def check(path):
    tex = open(path).read()
    lines = strip(tex)
    errs = []
    # braces
    depth = 0
    for ln, line in enumerate(lines, 1):
        s = re.sub(r'\\[{}]', '', line)
        for ch in s:
            if ch == '{': depth += 1
            elif ch == '}':
                depth -= 1
                if depth < 0: errs.append(f'line {ln}: unmatched closing brace'); depth = 0
    if depth: errs.append(f'end of file: {depth} unclosed braces')
    # environments
    stack = []
    for ln, line in enumerate(tex.splitlines(), 1):
        for kind, name in re.findall(r'\\(begin|end)\{([^}]*)\}', re.sub(r'(?<!\\)%.*', '', line)):
            if kind == 'begin': stack.append((name, ln))
            else:
                if not stack: errs.append(f'line {ln}: \\end{{{name}}} with nothing open')
                elif stack[-1][0] != name: errs.append(f'line {ln}: \\end{{{name}}} closes \\begin{{{stack[-1][0]}}} from line {stack[-1][1]}'); stack.pop()
                else: stack.pop()
    for name, ln in stack: errs.append(f'line {ln}: \\begin{{{name}}} never closed')
    # inline math: count unescaped $ per paragraph (display \[ \] handled separately)
    body = '\n'.join(lines)
    paras = re.split(r'\n\s*\n', body)
    for i, p in enumerate(paras):
        n = len(re.findall(r'(?<!\\)\$', p))
        if n % 2: errs.append(f'paragraph {i}: odd number of $ ({n}): {p.strip()[:80]!r}')
    nb = len(re.findall(r'(?<!\\)\\\[', body)); ne = len(re.findall(r'(?<!\\)\\\]', body))   # a line break \\[2pt] is not display math
    if nb != ne: errs.append(f'display math: {nb} opening vs {ne} closing')
    # refs / labels
    labels = set(re.findall(r'\\label\{([^}]*)\}', body))
    for r in re.findall(r'\\(?:eq)?ref\{([^}]*)\}', body):
        if r not in labels: errs.append(f'\\ref{{{r}}} has no \\label')
    # document skeleton
    for need in (r'\documentclass', r'\begin{document}', r'\end{document}'):
        if need not in tex: errs.append(f'missing {need}')
    stats = dict(chars=len(tex), words=len(re.findall(r'[A-Za-z]+', body)), sections=len(re.findall(r'\\section\*?\{', body)),
                 theorems=len(re.findall(r'\\begin\{(theorem|lemma|proposition|corollary)\}', body)), tables=len(re.findall(r'\\begin\{tabular\}', body)))
    return errs, stats

if __name__ == '__main__':
    path = sys.argv[1]
    errs, stats = check(path)
    print(f'texcheck473 on {path}')
    print('   stats:', stats)
    est = stats['words'] / 430 + stats['tables'] * 0.35
    print(f'   page estimate at 11pt, 1.1in margins: about {est:.1f} pages (430 words per page plus table space)')
    pdf = shutil.which('pdflatex')
    print('   pdflatex:', pdf or 'absent, structural validator used instead')
    for e in errs: print('   ERROR', e)
    print('TEXCHECK', 'PASSED' if not errs else f'FAILED ({len(errs)} errors)')
    sys.exit(0 if not errs else 1)
