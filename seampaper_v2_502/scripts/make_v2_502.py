"""Build 502: make BI_ENDED_CARRY_SEAM_v2.tex from seampaper473/BI_ENDED_CARRY_SEAM.tex (read-only).
Every edit is an anchored replacement; the script fails loudly if an anchor is missing, so v2 is v1 plus exactly these edits.
Usage: python3 -I -B seampaper_v2_502/scripts/make_v2_502.py [V1_TEX] [OUT_TEX]"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
V1 = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/seampaper473/BI_ENDED_CARRY_SEAM.tex'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE, 'BI_ENDED_CARRY_SEAM_v2.tex')
tex = open(V1).read()
EDITS = []
def edit(old, new, label):
    global tex
    if tex.count(old) != 1: raise SystemExit(f'anchor {label!r} found {tex.count(old)} times')
    tex = tex.replace(old, new); EDITS.append(label)

# ---------------------------------------------------------------- title block
edit(r'''in the $\{2,3\}$ Carry Problems}
\author{Brendon James\\[2pt]\small{Workshop builds 278--472; manuscript assembled at build 473}}
\date{16 December 2026}''',
r'''in the $\{2,3\}$ Carry Problems\\[4pt]
\large Version 2}
\author{Brendon James Thomson\\[2pt]\small{Workshop builds 278--501; version 2 assembled at build 502}\\[2pt]
\small{Concept DOI \texttt{10.5281/zenodo.25303789}; version 1: \texttt{10.5281/zenodo.25303790}}}
\date{17 December 2026}''', 'title')

# ---------------------------------------------------------------- abstract
edit(r'''hierarchy of keys that pass it, ending at a seven-lock key that scores five locks
by proof and six in the workshop count.''',
r'''hierarchy of keys that pass it, ending at a seven-lock key that scores five locks
by proof and six in the workshop count. Version~2 rebuilds the two half-locks from exact parts:
a lattice identity and a switch refund that price every post-seam word at exactly $3K-1$ bits,
a horizon-free block factor, a $\rho^4$ shot-noise bound, and a proved pre-seam size cap.''', 'abstract-key')
edit(r'''$\wt(2^n)\ge 50$ and $\wt(2^n)\le D-12$ for every $n>8$ (computer-assisted),''',
r'''$\wt(2^n)\ge 52$ and $\wt(2^n)\le D-12$ for every $n>8$ (computer-assisted),
at least $18$ zeros below the top trit on the $2^8$ shadow ray,''', 'abstract-406')
edit(r'''and a mirror-tube decade-$17$ record.''',
r'''a mirror-tube decade-$17$ record, an open growth rate above $q/2$ on the $5/4$, $7/4$ and $9/8$ tubes,
and the swap gap $d_0\ge 3$ exactly on every slice to $L=5000$.''', 'abstract-closures')

# ---------------------------------------------------------------- what is new
edit(r'''\tableofcontents
''',
r'''\tableofcontents

\section*{What is new in version 2}
\addcontentsline{toc}{section}{What is new in version 2}

Version~1 (\texttt{doi:10.5281/zenodo.25303790}) was assembled at build 473 from builds 278--472.
This version adds builds 475--501. The thesis, the four no-go theorems and the gauntlet are
unchanged. What changed:
\begin{itemize}
\item \textbf{Key 6.0} (Section~\ref{sec:key6}): the post-seam half-lock now rests on an exact lattice
identity, a word--class bijection and a switch-refund law; the pre-seam half-lock on a horizon-free
block factor, a $\rho^4$ shot-noise bound and a proved size cap. The score is unchanged at
strict $5/7$, workshop $6/7$, and both open sentences are restated in sharper form.
\item \textbf{\#406:} the weight floor moves from $50$ to $52$ (all $9{,}323$ open cells certified);
the $2^8$ shadow ray floor moves from $16$ to $18$ zeros; the six-bit, three-trit equation loses its
$a=0$ branch and its stage A; the signed reach polynomials $1{,}761$ and $8{,}193$ hold for every even $n$.
\item \textbf{Tubes:} open growth exceeds $q/2$ on $5/4$, $7/4$, $9/8$; every open word is one interval on
$5/4$ and $9/8$; the on-chain birth law is proved; $33$ decade-$18$ slices are now resolved.
\item \textbf{Rung 3a:} the window half of the all-depth overlap lemma is a theorem.
\item \textbf{$\{2,3\}$ units and the swap gap:} the largest-gap formula needs no computer step;
$w_{\min}(2^n)\ge 9$ for $n=65..84$; $d_0\ge 3$ by size on a fixed share of all slices, and exactly to $L=5000$.
\item \textbf{Corrections.} Two queue phrasings ran ahead of the archive and are stated here at their
true strength: $c_{\rm closed}/c_{\rm open}<\infty$ remains \COND\ (build 494 narrows the condition but does
not remove it), and $\tau^*_m$ is independently re-certified to $m=82$, with $m=83..86$ resting on one certifier.
\end{itemize}
''', 'whatsnew')

# ---------------------------------------------------------------- Key 6.0 section
edit(r'''They are the two ends of the seam. 5a is the post-seam end (carries only), 5b is the pre-seam
end (input only). A proof of both, glued at $m^*$, is what the thesis says a proof must look like.
''',
r'''They are the two ends of the seam. 5a is the post-seam end (carries only), 5b is the pre-seam
end (input only). A proof of both, glued at $m^*$, is what the thesis says a proof must look like.

\subsection{Key 6.0: the half-locks rebuilt (builds 475--480, 500)}\label{sec:key6}

Write the relay family as $y\equiv 3\pmod 8\mapsto (9y+e_3)/8$ (letter $L$) and
$y\equiv 7\pmod 8\mapsto(9y+e_7)/8$ (letter $L'$); $B_{3,2}$ is $(e_3,e_7)=(5,9)$.
Let $F_K$ be the set of classes modulo $2^{3K-1}$ whose members take $K$ consecutive free steps.

\begin{theorem}[lattice identity and word bijection, builds 475, 479]\label{thm:lattice}
For a word with offsets $e_0,\dots,e_{K-1}$,
$8^K y_K = 9^K y_0 + C_w$ with $C_w=\sum_t e_t 8^t 9^{K-1-t}$.
Every word of $K-1$ letters owns exactly one class of $F_K$,
$r_w = 9^{-(K-1)}(3\cdot 8^{K-1}-C_w)\bmod 2^{3K-1}$, and
$F_K=\{r_0+\sum_j\varepsilon_j D_j\}$ with $D_j=-(e_7-e_3)8^j9^{-(j+1)}$, $\varepsilon_j\in\{0,1\}$.
The shadows of the two negative fixed points form the unique closest pair, at distance $|e_7-e_3|$. \PROVED\ \CA
\end{theorem}

\begin{theorem}[switch refund, build 475]\label{thm:refund}
Inside a one-letter run of length $\ell$ on offset $e$, $y+e=4\cdot 8^\ell u$ with $u$ odd, and at the
switch to offset $e'$,
$v_2\!\left(9^\ell u+(e'-e)/4\right)=3\cdot(\text{length of the next run})$
(at least $3\ell'-2$ into the final, cut-off run). Hence every word costs exactly $3K-1$ bits. \PROVED
\end{theorem}

The refund law is replayed live on all $2{,}732$ switches of every $B_{3,2}$ start below $2^{16}$ and on
all $549$ switches of the $(+5,+17)$ ladder records to $K=46$ \CA. A word's size is set by its
terminal zero digits, and those come from a fair coin, $P=1/4$ per child \MEAS; that coin is the
measured ladder slope $\log_2 m_K\approx 2K$. The $(+5,+17)$ relay's earlier slope of $1.66$ was a
short-ladder artefact: to $K=46$ it sits at $2.06$ \CA.

\begin{theorem}[horizon-free block factor and shot bound, builds 476, 477]\label{thm:horizon}
With every node given the same height $H$ below it,
$Q_k(v;H)=\sum_{|u|=k}\big(\rho^{S_u-S_v}Z_{H-k}(u)/Z_H(v)\big)^2$ telescopes exactly. The shot term obeys
$\mathrm{shot}\le 2\,(\max_u|D-\bar D|/g_j)/\sqrt{N_d}$ with $N_d=Z_d(\rho^2)^2/Z_d(\rho^4)$. \PROVED
\end{theorem}

On the ghost control the worst $8$-block factor at depth $8$ is $0.15,0.35,0.51,0.78,0.83$ for
$H=8,10,12,16,18$: the earlier contraction was a horizon effect. On $B_{3,2}$ at $H=18$ it stays
$\le 0.502$ ($\rho=1/2$) and $\le 0.223$ ($\rho=4/7$) at every depth $0..10$ \CA, but at fixed $H=12$
the worst node drifts upward with depth, $0.03\to 0.21\to 0.45$ at $d=2,8,16$ \MEAS.

\begin{theorem}[pre-seam size cap, build 478]\label{thm:sizecap}
A pre-seam zero run of $k$ digits starting at depth $d$ satisfies
$k\le k_{\max}(d)=\max\{k: m_k\le\lfloor(9/8)^d(8^d+8)\rfloor-9\}$, which is $1,3,5,5,8,9,10,15$ at
$d=1..8$. \PROVED
\end{theorem}

Walking the whole budget tree gives the exact cap for every input of binary weight $\le W$:
at most $8$ for $W\le 28$ and at most $16$ for $W\le 46$ \CA. The carry tax $\tau^*_m$ is independently
re-certified for $m=79..82$ ($50,50,50,51$) on top of $m\le 78$, two engines \CA; $m=83..86$ rests on
one certifier. The referee \texttt{key6\_arena.py} runs $114$ checks in $0.7$ seconds of CPU.

\begin{center}
\begin{tabular}{lcccccc}
\toprule
Key & Locks 1--4 & 5a & 5b & 6 & strict & workshop\\
\midrule
5.0 & 4/4 & $\tfrac12$ & $\tfrac12$ & 1 & 5/7 & 6/7\\
\textbf{6.0} & 4/4 & $\tfrac12$ & $\tfrac12$ & 1 & \textbf{5/7} & \textbf{6/7}\\
\bottomrule
\end{tabular}
\end{center}

The score does not move, because the new theorems are gears, not the two sentences the gears drive.
The sentences are sharper: (5a) an eternal run needs an infinite chain of exact $2$-adic coincidences
$9^\ell u\equiv -(e'-e)/4 \pmod{2^{3\ell'}}$, each priced by the fair coin \OPEN; (5b) the target is
$\sup_d\max_v Q_8(v;18)<1$ on $B_{3,2}$, which needs a tail bound on lopsided nodes that beats the
$2^d$ node count \OPEN.
''', 'key6')

# ---------------------------------------------------------------- beam line
edit(r'''$L(150)=23{,}051$ at width $16{,}384$, slope $160.9$, with no ceiling in sight (builds 408, 431)
\MEAS.''',
r'''$L(150)=23{,}051$ at width $16{,}384$, slope $160.9$, with no ceiling in sight (builds 408, 431)
\MEAS. A streaming refactor runs width $131{,}072$ to $L(150)=23{,}379$, so $E_{\max}(150)\ge 23{,}379$
with $79$ new certified floors for $K=42..150$ (build 497) \CA.''', 'beam')

# ---------------------------------------------------------------- 406 single bit
edit(r'''weight floor $\wt(2^n)$, $n>8$ & $\ge 50$ (build 421, $L=108$ alone) & \CA\\
weight $52$ & certified on the $250$ hardest of $9{,}323$ cells; the rest is a priced job (build 452) & \OPEN\\''',
r'''weight floor $\wt(2^n)$, $n>8$ & $\ge 52$: all $9{,}323$ open cells certified (builds 452, 482) & \CA\\''', '406-weight')
edit(r'''co-weight $D-13$ global & waits only on the leaf tree (build 453) & \OPEN\\''',
r'''co-weight $D-13$ global & waits only on the leaf tree; priced, not sped up by shared tables (builds 453, 484) & \OPEN\\''', '406-coweight')
edit(r'''$2^8$ shadow ray & closed for $11$--$15$ zeros (builds 422, 453) & \CA\\''',
r'''$2^8$ shadow ray & closed for $11$--$17$ zeros, so $\ge 18$ zeros (builds 422, 453, 483) & \CA\\''', '406-ray')
edit(r'''\paragraph{Honest note.} The target ``$\wt\ge 52$ for every $n$'' is not certified. The
$250$ hardest cells fall; every cell that reached $L=108$ came out at $56$ or higher \MEAS; the
full certificate is priced at roughly $66$ minutes for $L=78$ plus about $20$ hours at
$L=108$ on four threads \HEUR.''',
r'''\paragraph{Weight 52 (build 482).} Version~1 left $\wt\ge 52$ as a priced job. It is now done:
every one of the $9{,}323$ open $L=72$ cells is certified at threshold $52$ through the chain
$L=72\to 48\to 54\to 78\to 108$, in about $21$ minutes of wall time \CA. The speed came from
understanding the single bad phase of each cell, not from the faster kernel.

\paragraph{The shadow ray (build 483).} The moduli $\{72,84,96,108,120,144\}$ have every pairwise
gcd at least $12$, so the one-residue pinning lemma runs to $k=12$ and the ray loses $16$ and $17$
zeros \CA.''', '406-notes')

# ---------------------------------------------------------------- 406 several bits
edit(r'''two bits, weight $10$ & most ghosts need four lifted copies (build 454) & \OPEN\\''',
r'''two bits, weight $10$ & most ghosts need four lifted copies (build 454) & \OPEN\\
six bits, three trits, $a=0$ & exactly $739,811,2191,2215,8749,4{,}785{,}157$ (build 486) & \CA\\
six bits, three trits, $a\ge 1$ & stage A and stage B dead: $g,h\le 17$ (build 486) & \CA\\
signed reach mod $2^n+1$ & $R_{3,1}(n)=1+n(n^2-2n-4)/2$, $R_{4}(n)=1+n(5n^3-32n^2-32n+512)/24$, every even $n\ge 8$ (build 487) & \PROVED\ + \CA\\''', 'multibit')

# ---------------------------------------------------------------- tubes
edit(r'''tie-tube escape time & exactly a $7$-coupon collector, mean $726/35$ (build 441) & \PROVED\\''',
r'''tie-tube escape time & exactly a $7$-coupon collector, mean $726/35$ (build 441) & \PROVED\\
half tube, $K=23$ & $H_{\max}(23)=258$, full certificate (build 464) & \CA\\
half tube, $K=24$ & on-chain birth law (build 493) & \PROVED\\
half tube, $K=24$ & incumbent $275$, unbeaten on $40.9\%$ of the tasks (build 493) & \CA\ (partial)\\
decade 18 & $33$ slices resolved; $T_{\rm cell}\ge 137$, $T^*\ge 134$ (builds 471, 499) & \CA\ (partial)\\''', 'tubes-table')
edit(r'''\paragraph{Mirror tube.}''',
r'''\paragraph{Open growth on the $p/q$ tubes (build 494).} A relabelling lemma turns returns to a reference
piece into a renewal bound, and exact certificates give open growth at least $2.0656$ on $5/4$,
$3.3428$ on $7/4$ and $4.00616$ on $9/8$, each above $q/2$ \PROVED\ \CA. For $p=q+1$ every surviving open
word's live set is a single interval at every depth, and $S_{\rm closed}(n)/S_{\rm open}(n)\le 1+2n/q$
\PROVED. Finiteness of $c_{\rm closed}/c_{\rm open}$ still needs uniform window growth \COND.

\paragraph{Mirror tube.}''', 'openpiece')

# ---------------------------------------------------------------- units + swap gap + Rung 3a
edit(r'''The exact minima $w_{\min}(2^n)$ are known for every $n\le 64$ (builds 442, 461) \CA, the
exact-gap greedy floor is $0.7842\log_2 m$ \CA, and the gap theorem of build 461 closes the
greedy floor lemma of build 442 \PROVED.''',
r'''The exact minima $w_{\min}(2^n)$ are known for every $n\le 64$ (builds 442, 461) \CA, the
exact-gap greedy floor is $0.7842\log_2 m$ \CA, and the gap theorem of build 461 closes the
greedy floor lemma of build 442 \PROVED.

\begin{lemma}[largest circular gap, build 490]\label{lem:gap}
For $N=rq_k+q_{k-1}+s$ with $1\le r\le a_{k+1}$ and $0\le s<q_k$, the largest gap among
$0,\alpha,\dots,(N-1)\alpha$ on the circle is exactly $\delta_{k-1}-(r-1)\delta_k$. \PROVED
\end{lemma}

This was the one measured input of the build-461 floor, which is now a theorem for every $\alpha$
and $N$. A $128$-bit search brackets $w_{\min}(2^n)\ge 9$ for every $n=65..84$ \CA; whether the
upper-bound dips at $70,72,78,80$ are real is \OPEN.

\subsection{The swap gap}

Two words one swap apart never share a residue (build 428) \PROVED. A distance-$2$ collision
forces $|D|\mid 3$ or $|D|\mid m^\alpha\pm 2^\beta$, and no candidate appears on any of $120$ slices of
$3x+1$ and $5x+1$, so $d_0\ge 3$ (build 466) \PROVED. A size lemma closes a fixed share of all slices
for every $L$, $45$--$80\%$ depending on the machine, and the remaining close strip is closed exactly
on every slice to $L=5000$; an exact cycle scan finds no new cycles to $L=50$ (build 495) \PROVED\ \CA.

\subsection{Rung 3a: the ridge window}

The rung-3a ceiling is $\sqrt{\lambda/4}$ for the top eigenvalue $\lambda\in[3.1880715,3.1881137]$ of the
ridge's two-branch operator (build 458) \CA. One positive test function $g$ with $Lg\le\lambda_+ g$
bounds every deeper level at once, so on the window $F_{d+1}\le 0.970415\,\lambda_+^{d+1}$ for every
$d\ge 7$, and a twin symmetry $F_{d+1}(-1-\theta+u3^d)=F_{d+1}(\theta)$ carries it a third of a period
(build 488) \PROVED\ \CA. The generic part of the period is \OPEN, so the global rate $0.897791$ is
unchanged and $0.8927645$ is \COND.''', 'units-swap-rung')

# ---------------------------------------------------------------- appendix A
edit(r'''\paragraph{Why the copy.}''',
r'''\paragraph{Version 2.} The same gate, extended to \texttt{MAXBUILD = 502}, runs from
\texttt{cleangate503/} and adds the per-build verifiers of builds 475--502, the Key 6.0 referee
($114$ checks) and the atlas checker of build 501; its target is more than $1{,}650$ live checks with the
archive untouched, and its result is recorded in \texttt{cleangate503/raw/}. Version~1 of this paper is
\texttt{doi:10.5281/zenodo.25303790}; the concept record for all versions is
\texttt{doi:10.5281/zenodo.25303789}.

\paragraph{Why the copy.}''', 'appendixA')

open(OUT, 'w').write(tex)
print(f'wrote {OUT}: {len(EDITS)} anchored edits: {", ".join(EDITS)}')
