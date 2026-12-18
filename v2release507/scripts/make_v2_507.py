"""Build 507: make the release edition of BI_ENDED_CARRY_SEAM_v2.tex from seampaper_v2_502/BI_ENDED_CARRY_SEAM_v2.tex (read-only).

Every edit is an anchored replacement. An anchor must occur exactly once, or the script stops, so the release edition is
"502's v2 plus exactly these edits". Two kinds of edit, each marked:
  T  typesetting only (the same fixes the version-1 upload needed: vector fonts, no \\tag@ clash, full-width tables,
     plain-text bookmarks, capitalised section titles); no mathematical content changes;
  C  content: builds 505 and 506 promoted to PROVED + COMPUTER-ASSISTED, the build-507 gate numbers in Appendix A.
The gate numbers are read from raw/gate507/ (the gate's own output), never typed in.
Usage: python3 -I -B v2release507/scripts/make_v2_507.py [V2_TEX] [OUT_TEX] [GATE_DIR]"""
import sys, os, re, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
ARCH = os.path.abspath(os.path.join(BASE, '..'))
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join('/mnt/project-files', *a)
V2 = sys.argv[1] if len(sys.argv) > 1 else A('seampaper_v2_502', 'BI_ENDED_CARRY_SEAM_v2.tex')
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE, 'BI_ENDED_CARRY_SEAM_v2.tex')
GATE = sys.argv[3] if len(sys.argv) > 3 else os.path.join(BASE, 'raw', 'gate507')

# ---------------------------------------------------------------- the gate's own numbers
inner = json.load(open(os.path.join(GATE, 'gate', 'inner.json')))
e2 = open(os.path.join(GATE, 'E2_clean_gate.txt')).read()
TOT, EXP, NSUITES = inner['tot'], inner['exp'], len(inner['suites'])
NFILES = int(re.search(r'(\d+) files hashed', e2).group(1))
SECS = int(re.search(r'-> PASSED\s+\((\d+) s\)', e2).group(1))
assert inner['allok'] and TOT == EXP and 'real tree: %d files; changed 0, new 0, missing 0' % NFILES in e2
def tn(n): return f'{n:,}'.replace(',', '{,}')

tex = open(V2).read()
EDITS = []
def edit(old, new, label):
    global tex
    if tex.count(old) != 1: raise SystemExit(f'anchor {label!r} found {tex.count(old)} times')
    tex = tex.replace(old, new); EDITS.append(label)
def table(begin_old, begin_new, label):
    """retype one tabular as tabularx: the begin line is the anchor, and its own \\end{tabular} is the first one after it"""
    global tex
    if tex.count(begin_old) != 1: raise SystemExit(f'anchor {label!r} found {tex.count(begin_old)} times')
    i = tex.index(begin_old); j = tex.index(r'\end{tabular}', i)
    tex = tex[:i] + begin_new + tex[i + len(begin_old):j] + r'\end{tabularx}' + tex[j + len(r'\end{tabular}'):]
    EDITS.append(label)

# ================================================================ T: typesetting
edit(r'''\usepackage[margin=1.1in]{geometry}
''', r'''\usepackage[margin=1.1in]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{microtype}
''', 'T fonts')
edit(r'''\usepackage{array}
''', r'''\usepackage{array}
\usepackage{tabularx}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\newcolumntype{L}[1]{>{\raggedright\arraybackslash}p{#1}}
''', 'T tabularx')
edit(r'''\usepackage[hidelinks]{hyperref}
''', r'''\usepackage[hidelinks]{hyperref}
\hypersetup{pdfauthor={Brendon James Thomson},pdftitle={The Bi-Ended Carry Seam (Version 2)},
  pdfsubject={Concept DOI 10.5281/zenodo.25303789; version 1 DOI 10.5281/zenodo.25303790}}
''', 'T PDF metadata')
edit('\\newcommand{\\tag@}[1]{\\textsc{#1}}\n', '', 'T drop the unused tag@ macro (clashes with amsmath)')
edit(r'\newcommand{\CA}{\textsf{[COMPUTER-ASSISTED]}}', r'\newcommand{\CA}{\mbox{\textsf{[COMPUTER-ASSISTED]}}}', 'T CA unbreakable')
edit(r'''a Counterfeit-Twin Gauntlet, and a Ledger of Unconditional Closures\\
in the $\{2,3\}$ Carry Problems\\[4pt]''', r'''a Counterfeit-Twin Gauntlet, and a Ledger\\
of Unconditional Closures in the $\{2,3\}$ Carry Problems\\[4pt]''', 'T title breaks')
edit(r'''\begin{document}
\maketitle
''', r'''\begin{document}
\setlength{\emergencystretch}{3em}
\tolerance=600
\maketitle
''', 'T line breaking')
table(r'\begin{tabular}{ll}', r'\begin{tabularx}{\linewidth}{lY}', 'T tags table')
table(r'\begin{tabular}{p{3.6cm}p{3.2cm}p{6.2cm}}', r'\begin{tabularx}{\linewidth}{L{3.6cm}L{3.2cm}Y}', 'T walls table')
table(r'\begin{tabular}{llp{7.2cm}}', r'\begin{tabularx}{\linewidth}{llY}', 'T locks table')
table(r'\begin{tabular}{p{4.6cm}p{5.4cm}l}', r'\begin{tabularx}{\linewidth}{L{3.9cm}YL{4.35cm}}', 'T 406 single-bit table')
table(r'\begin{tabular}{p{5.2cm}p{5.4cm}l}', r'\begin{tabularx}{\linewidth}{L{3.9cm}YL{4.35cm}}', 'T 406 several-bits table')
table(r'\begin{tabular}{p{5.4cm}p{5.6cm}l}', r'\begin{tabularx}{\linewidth}{L{3.9cm}YL{4.35cm}}', 'T half-tube table')
edit(r'$c_{\rm closed}/c_{\rm open}=62/27-(2/9)S_{101}(2/3)$ & \PROVED',
     r'$c_{\rm closed}/c_{\rm open}={}$\allowbreak$62/27-(2/9)S_{101}(2/3)$ & \PROVED', 'T width-resonance break')
edit(r'\subsection{product-modulus surjectivity', r'\subsection{Product-modulus surjectivity', 'T cap 1')
edit(r'\subsection{the deterministic $3$-adic shift}', r'\subsection{The deterministic \texorpdfstring{$3$}{3}-adic shift}', 'T cap 2')
edit(r'\subsection{the real-shadow overlap wall}', r'\subsection{The real-shadow overlap wall}', 'T cap 3')
edit(r'\subsection{rational-cycle reduction', r'\subsection{Rational-cycle reduction', 'T cap 4')
edit(r'\section{Unconditional companion closures across the $\{2,3\}$ systems}',
     r'\section{Unconditional companion closures across the \texorpdfstring{$\{2,3\}$}{\{2,3\}} systems}', 'T bookmark 1')
edit(r'\subsection{$\{2,3\}$-unit decompositions}', r'\subsection{\texorpdfstring{$\{2,3\}$}{\{2,3\}}-unit decompositions}', 'T bookmark 2')

# ================================================================ C: content
edit(r'''\author{Brendon James Thomson\\[2pt]\small{Workshop builds 278--501; version 2 assembled at build 502}\\[2pt]''',
     r'''\author{Brendon James Thomson\\[2pt]\small{Workshop builds 278--506; version 2 assembled at build 502, release edition at build 507}\\[2pt]''',
     'C author line')
edit(r'''at least $18$ zeros below the top trit on the $2^8$ shadow ray,
the half tube empty on $[1,10^{18})$,''', r'''at least $18$ zeros below the top trit on the $2^8$ shadow ray,
exactly $22$ solutions of the six-bit, three-trit equation,
the half tube empty on $[1,10^{18})$, its deepest walk at $24$ binary ones ($H_{\max}(24)=275$),''', 'C abstract closures')
edit(r'''Every claim carries one of six status tags, and every number is replayed by a live gate
of more than one thousand checks that runs against a scratch copy of the archive and''',
     rf'''Every claim carries one of six status tags, and every number is replayed by a live gate
of ${tn(TOT)}$ checks that runs against a scratch copy of the archive and''', 'C abstract gate')
edit(r'''This version adds builds 475--501. The thesis,''',
     r'''This version adds builds 475--506. The thesis,''', 'C whatsnew range')
edit(r'''the six-bit, three-trit equation loses its
$a=0$ branch and its stage A;''', r'''the six-bit, three-trit equation is closed in all of $\N^9$
with exactly $22$ solutions, the largest $4{,}785{,}157$ (builds 486, 506);''', 'C whatsnew 406')
edit(r'''the on-chain birth law is proved; $33$ decade-$18$ slices are now resolved.''',
     r'''the on-chain birth law is proved; the deepest walk among all $185{,}802{,}869{,}624$ starts with
$24$ binary ones is exactly $H_{\max}(24)=275$ (builds 493, 505); $33$ decade-$18$ slices are now resolved.''', 'C whatsnew tubes')
edit(r'''six bits, three trits, $a=0$ & exactly $739,811,2191,2215,8749,4{,}785{,}157$ (build 486) & \CA\\
six bits, three trits, $a\ge 1$ & stage A and stage B dead: $g,h\le 17$ (build 486) & \CA\\''',
     r'''six bits, three trits & exactly $22$ values, largest $4{,}785{,}157$: $6$ with $a=0$, $16$ with $a\ge 1$ (builds 486, 506) & \PROVED\ + \CA\\''',
     'C 406 six-bit row')
edit(r'''through $19,757$, and $a\le 1$ by inspection.
''', r'''through $19,757$, and $a\le 1$ by inspection.

\paragraph{Six bits against three trits (builds 457, 486, 506).} The equation
\[
2^f+2^g+2^h+2^i+2^j+2^k=3^a+3^b+3^c,\qquad f<g<h<i<j<k,\quad a<b<c,
\]
asks for a number with exactly six binary ones and exactly three ternary ones. The bottom bit is
forced to $2^0$ (build 457). The $a=0$ branch is closed and $a\ge 1$ forces $g,h\le 17$ (build 486).
Build 506 removes the rest in three stages. Reading both sides modulo $8$ pins the parity of the
three ternary exponents from $g$ and $h$ alone, and modulo $3$ pins how many free binary exponents
are odd; each slice is then swept in one parity class only, which the symmetry of the sieve makes complete.
Stage C ($136$ slices with three free bits at or above $18$, $73.0$ billion sieve cells) shows $i\le 17$;
stage D ($680$ slices with two free bits at or above $18$, $365.1$ billion cells) shows $j\le 17$;
stage E ($2{,}380$ slices with one free bit at or above $18$) is certified slice by slice by the
weight-$3$ lens with $0$ open leaves, and the box $k\le 17$ is enumerated exactly. The only solution
with $k\ge 18$ is $533{,}637=1+2^2+2^7+2^{10}+2^{13}+2^{19}=3^2+3^7+3^{12}$ \CA.
The $38$ states that slip past the first modulus $23041$ are all \emph{ghosts}: each is the shadow of
an exact small identity whose free bits sit below $18$, most of them with a repeated ternary digit, such as
$1+2^{10}+2^{12}+2^{13}+2^{15}+2^{17}=177{,}153=3+3+3^{11}$. A ghost agrees with the true residues
up to a fixed $2$-adic depth, so it survives every modulus whose $3$-clock is no deeper, and the first
deeper modulus ($25601$, $61441$ or $40961$) kills it ($38/38$ explained) \CA.

\begin{theorem}[Six bits, three trits]\label{thm:sixbit}
The solutions of $2^f+2^g+2^h+2^i+2^j+2^k=3^a+3^b+3^c$ with $f<g<h<i<j<k$ and $a<b<c$ in $\N^9$
are exactly the $22$ numbers
$111$, $739$, $741$, $811$, $813$, $819$, $2191$, $2199$, $2215$, $2277$, $2439$, $2457$, $6669$, $7299$,
$8749$, $8757$, $8775$, $65691$, $66339$, $196833$, $533637$, $4785157$.
The largest is $4{,}785{,}157=2^0+2^2+2^{10}+2^{16}+2^{19}+2^{22}=3^0+3^7+3^{14}$. \PROVED\ + \CA
\end{theorem}
''', 'C six-bit paragraph and theorem')
edit(r'''half tube, $K=24$ & incumbent $275$, unbeaten on $40.9\%$ of the tasks (build 493) & \CA\ (partial)\\''',
     r'''half tube, $K=24$ & $H_{\max}(24)=275$ over all $185{,}802{,}869{,}624$ weight-$24$ starts; one champion, runner-up $267$ (builds 493, 505) & \PROVED\ + \CA\\''',
     'C half-tube K=24 row')
edit(r'''\paragraph{Forbidden gaps.} In the half-tube boundary string''',
     r'''\paragraph{Weight 24, closed (builds 493, 505).} Each odd start $r$ with $K$ binary ones walks the
half tube with its bottom pinned at $0$: the letter at step $t$ is the parity of the running numerator $k$,
the cell top $x$ starts at $1/2$, letter $1$ kills the walk when $3x\le 1$ and otherwise sends $x$ to $(3x-1)/2$,
letter $0$ sends $x$ to $\min(3x,1)/2$, and $k$ becomes $(3k+\text{letter})/2$. Its death step is $T(r)$, and its
children are $r+2^a$ for every $a$ between its top bit and $T(r)-1$. Every member of the weight-$24$ tree descends
from exactly one of the $4{,}255$ weight-$8$ roots. Build 493 ran $1{,}818$ of them; build 505 ran the other $2{,}437$
with no deadline, and the two lists are disjoint and cover all $4{,}255$ with $0$ missing. The glued tree holds
$61{,}934{,}488{,}325$ weight-$23$ and $185{,}802{,}869{,}624$ weight-$24$ integers, exactly the counts the complete
weight-$23$ tree of build 464 predicts, and every row for weights $1$ to $23$ matches build 464, histograms included \CA.
The other $59\%$ of the tree tops out at $252$, below even the weight-$23$ record $258$.

\begin{theorem}[The half tube at weight 24]\label{thm:k24}
Among all odd integers with exactly $24$ binary ones, the largest half-tube death step is $H_{\max}(24)=275$,
reached by exactly one integer, with binary ones at
$0,2,4,5,24,37,61,70,75,90,93,106,115,121,126,159,164,179,201,211,213,216,218,222$.
The runner-up is $267$. The tree has $557{,}408{,}600{,}212$ weight-$25$ children, so
$R(24)=557{,}408{,}600{,}212/(4\cdot 3^{23})\approx 1.4802150489$. \PROVED\ + \CA
\end{theorem}

\paragraph{Forbidden gaps.} In the half-tube boundary string''', 'C weight-24 paragraph and theorem')
edit(r'''\paragraph{Version 2.} The same gate, extended to \texttt{MAXBUILD = 502}, runs from
\texttt{cleangate503/} and adds the per-build verifiers of builds 475--502, the Key 6.0 referee
($114$ checks) and the atlas checker of build 501; its target is more than $1{,}650$ live checks with the
archive untouched, and its result is recorded in \texttt{cleangate503/raw/}. Version~1 of this paper is''',
     rf'''\paragraph{{Version 2.}} Build 503 widened the gate's folder pattern so that it sees builds 480 and up.
Build 507 adds two fixes so that it can also replay builds 503 and later (the scratch directory that
build 503's own checker forbids is now removed as soon as the gate makes it, and the helper binary of
build 497 is built in place), and it protects build 503's folder like every other:
\begin{{verbatim}}
python3 -I -B v2release507/scripts/clean_gate507.py /tmp/gate_out 506
\end{{verbatim}}
It adds the Key 6.0 referee ($122$ checks with \texttt{{--full}}), every per-build verifier from build 474
through build 506 (the atlas checker of build 501 and the gate's own checker of build 503 among them)
and a third fault injection.
At build 507 it read ${tn(TOT)}/{tn(EXP)}$ live checks across ${NSUITES}$ suites, with
${tn(NFILES)}$ archive files re-hashed and $0$ changed, $0$ new, $0$ missing, in ${SECS}$ seconds \CA;
the record is in \texttt{{v2release507/raw/gate507/}}. The released supplement, unzipped into an empty
folder and run the same way, reads the same count \CA. Version~1 of this paper is''', 'C appendix A version 2')
edit(r'''and about $20$ minutes of wall time on a small machine. The gate rebuilds the scratch
directories and the key-3.3 count dump inside the copy before the suites run.''',
     r'''and about $20$ minutes of wall time on a small machine. The gate rebuilds the scratch
directories, the key-3.3 count dump and the one helper binary of build 468 inside the copy before the
suites run. Build 502's checker ties the presence of a TeX engine to the presence of a PDF in its own
folder, which holds none; on a machine with TeX, run the gate with the engines off the search path
(the supplement's \texttt{prepare\_gate507.sh} builds such a path).''', 'C appendix A prerequisites')

open(OUT, 'w').write(tex)
print(f'wrote {OUT}: {len(EDITS)} anchored edits ({sum(e.startswith("T") for e in EDITS)} typesetting, {sum(e.startswith("C") for e in EDITS)} content); '
      f'gate {TOT}/{EXP}, {NSUITES} suites, {NFILES} files, {SECS} s')
