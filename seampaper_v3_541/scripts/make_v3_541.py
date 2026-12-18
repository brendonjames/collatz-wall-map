"""Build 541: make BI_ENDED_CARRY_SEAM_v3.tex from seampaper_v2_502/BI_ENDED_CARRY_SEAM_v2.tex (read-only).
Every edit is an anchored replacement: each anchor must occur exactly once in the text as it stands when
the edit is applied, or the script stops. So v3 is provably "v2 plus exactly these edits and nothing else".
Usage: python3 -I -B seampaper_v3_541/scripts/make_v3_541.py [V2_TEX] [OUT_TEX]"""
import sys, os
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.abspath(os.path.join(HERE, '..'))
V2 = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/seampaper_v2_502/BI_ENDED_CARRY_SEAM_v2.tex'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(BASE, 'BI_ENDED_CARRY_SEAM_v3.tex')
tex = open(V2).read()
EDITS = []
def edit(old, new, label):
    global tex
    if tex.count(old) != 1: raise SystemExit(f'anchor {label!r} found {tex.count(old)} times')
    tex = tex.replace(old, new); EDITS.append(label)

# ---------------------------------------------------------------- title block
edit(r'''\large Version 2}
\author{Brendon James Thomson\\[2pt]\small{Workshop builds 278--501; version 2 assembled at build 502}\\[2pt]
\small{Concept DOI \texttt{10.5281/zenodo.25303789}; version 1: \texttt{10.5281/zenodo.25303790}}}
\date{17 December 2026}''',
r'''\large Version 3}
\author{Brendon James Thomson\\[2pt]\small{Workshop builds 278--540; version 3 assembled at build 541}\\[2pt]
\small{Concept DOI \texttt{10.5281/zenodo.25303789}; version 1: \texttt{10.5281/zenodo.25303790};}\\
\small{version 2 is the second record under the concept DOI}}
\date{18 December 2026}''', 'title')

# ---------------------------------------------------------------- abstract
edit(r'''a horizon-free block factor, a $\rho^4$ shot-noise bound, and a proved pre-seam size cap.''',
r'''a horizon-free block factor, a $\rho^4$ shot-noise bound, and a proved pre-seam size cap.
Version~3 adds Keys 6.1 and 7.0: an all-switch run floor, a period theorem for the pre-seam calendar,
a slack-factor theorem, an over-delivery bound and relay-universal invariants, with every carry tax
$\tau^*_m$, $m\le 86$, now independently certified; the score is unchanged.''', 'abstract-key')
edit(r'''at least $18$ zeros below the top trit on the $2^8$ shadow ray,''',
r'''at least $19$ zeros below the top trit on the $2^8$ shadow ray,
the six-bit, three-trit equation closed with exactly $22$ solutions,
the weight-$24$ half tube closed at $H_{\max}(24)=275$,''', 'abstract-406')

# ---------------------------------------------------------------- what is new in version 3
edit(r'''\section*{What is new in version 2}
\addcontentsline{toc}{section}{What is new in version 2}''',
r'''\section*{What is new in version 3}
\addcontentsline{toc}{section}{What is new in version 3}

Version~2 was assembled at build 502 from builds 278--501 and released at build 507.
This version adds builds 505--540. Again the thesis, the four walls and the gauntlet are unchanged.
\begin{itemize}
\item \textbf{Keys 6.1 and 7.0} (Section~\ref{sec:key7}): eight new gears for the two half-locks and two
referees ($150$ and $193$ live checks). The score holds at strict $5/7$, workshop $6/7$. Both open
sentences are now one sentence each: slope~$2$ for every $K$ (5a), and a depth-uniform landing statement
modulo a small power of $2$ (5b).
\item \textbf{Closed outright:} $H_{\max}(24)=275$ over all of $\mathbb N$ (build 505); six bits against
three trits, exactly $22$ values (build 506); $\tau^*_m$ for $m=83..86$ (build 516), which removes the
single-certifier caveat of version~2.
\item \textbf{\#406:} the $2^8$ shadow ray loses $18$ zeros (build 523); weight $54$ is priced on all
$30{,}465$ cells and certified on the $665$ weakest (build 522); all $19$ co-weight-$12$ top leaves
$j=4..22$ are closed (build 524).
\item \textbf{Tubes:} the weight-$25$ incumbent is $279$ and a sound pruning bound walks $2.35\%$ of the tree
(build 536); every birth has an anchored twin and the closed/open ratio comes down to one share (build 534);
the forbidden list is exact to $10^6$ (build 532).
\item \textbf{Units, swap gap, ridge:} $w_{\min}(2^{69})\ge 10$ (build 531); the swap strip is pinned at both ends
and swept clean to $L=25{,}000$ (build 535); the whole-line envelope narrows Piece 2 of rung 3a to the lattice
copies (build 529).
\item \textbf{Beams, kin wall, grids:} doubling the beam to width $262{,}144$ gains nothing at $K=150$ and the cone at $B=67$ is
exact (build 537); the kin-wall bound holds to $t=26$ and $15x+1$ runs on a supercritical lineage chain (build 538); the exact atom
ladder is not sparse, and a finer grid brings $B_5$ within $0.009$ of its target (build 539).
\end{itemize}

\section*{What is new in version 2}
\addcontentsline{toc}{section}{What is new in version 2}''', 'whatsnew')

# ---------------------------------------------------------------- Key 6.1 and Key 7.0
edit(r'''\subsection{The post-seam identity in practice}''',
r'''\subsection{Keys 6.1 and 7.0: the gears multiply, the sentences shrink (builds 508--521)}\label{sec:key7}

\paragraph{Lock 5a.} The forced-switch zero-tail carry pushed up the octal digits is the relay itself,
$(S_t-r)/8^t=-9^{-t}(y_t+5)$, so the bottom-to-top carry automaton and the forward free run are one
machine (build 510) \PROVED. The all-switch coupled run floor is a theorem and exact at $s=0$: every fixed
number of switches costs exponentially many bits (build 511) \PROVED. The three-place product is exactly $1$,
and the compression lemma holds past the wall $\delta^*=1-\log 8/\log 9\approx 0.0536$ (build 515) \PROVED.
Every integer-preserving $9/8$ relay has $e_3\equiv 5$, $e_7\equiv 1\pmod 8$, so $v_2(e_7-e_3)=2$ always,
and the carry identity generalises to every relay with $2^{K-1}$ corners (build 519) \PROVED.
The exact free-run ladder reaches $K=64$: $m_{64}\approx 2^{128.79}$, and every $y<m_{65}$ coasts at most $64$
steps; the over-delivery bound $r_{(2)}(K)\le\mathrm{step}(m_K)$ holds on every over-delivering rung
(builds 508, 520) \PROVED\ \CA.

\paragraph{Lock 5b.} The $k$-step effective-size identity holds as a polynomial identity on every node of
the depth-$30$ tree, with a fiber exactly $2^{3k-1}$ wide (build 509) \PROVED\ \CA. The drain recursion
$Z_{d+1}(F_r)=Z_d(F_{r+1})+I_{d+1}(F_r)$ holds on every $(d,r)$ of that tree (build 512) \PROVED\ \CA.
The slack-factor threshold is exactly $\theta^*=4\gamma$ (build 514) \PROVED. The calendar sum
$D_j(u;h)$ is periodic in the phase with period $2^{3+3j}$, cell by cell, on all three machines (build 517)
\PROVED. A fuel gauge drops by exactly one per free step and the ghost sits at a full tank forever, but the
transfer bound it gives is no better than the run-length state (build 518) \PROVED\ / \MEAS.
Every $\tau^*_m$, $m=1..86$, has its own certificate: $\tau^*_{83}=\tau^*_{84}=\tau^*_{85}=52$ and
$\tau^*_{86}=53$ (build 516) \CA.

\begin{center}
\begin{tabular}{lcccccc}
\toprule
Key & Locks 1--4 & 5a & 5b & 6 & strict & workshop\\
\midrule
6.0 & 4/4 & $\tfrac12$ & $\tfrac12$ & 1 & 5/7 & 6/7\\
6.1 & 4/4 & $\tfrac12$ & $\tfrac12$ & 1 & 5/7 & 6/7\\
\textbf{7.0} & 4/4 & $\tfrac12$ & $\tfrac12$ & 1 & \textbf{5/7} & \textbf{6/7}\\
\bottomrule
\end{tabular}
\end{center}

The referees \texttt{key61\_arena.py} ($150$ checks) and \texttt{key7\_arena.py} ($193$ checks, $197$ with
\texttt{--full}) each run in under a second of CPU \CA. The two sentences are now: (5a) slope~$2$ for every $K$,
which build 519 showed is the same sentence on every relay \OPEN; (5b) a depth-uniform injection bound, which
builds 514, 517 and 518 each reduce to one landing statement modulo a small power of $2$ (a cell imbalance
below $0.0754$; a calendar sum of exactly $0$ for every $j\ge 2$; a bounded fuel gauge), each measured true on
$B_{3,2}$ and false on the ghost \OPEN. Read loosely, both half-locks ask whether the relay spreads its mass
evenly over a few low bits forever.

\subsection{The post-seam identity in practice}''', 'key7')

# ---------------------------------------------------------------- the version-2 tau caveat, now closed
edit(r'''$m=83..86$ rests on
one certifier.''',
r'''$m=83..86$ rested on
one certifier until build 516 closed it (Section~\ref{sec:key7}).''', 'key6-tau')

# ---------------------------------------------------------------- beam (build 537)
edit(r'''with $79$ new certified floors for $K=42..150$ (build 497) \CA.''',
r'''with $79$ new certified floors for $K=42..150$ (build 497) \CA. @@BEAM537@@''', 'beam')

# ---------------------------------------------------------------- #406 single bit
edit(r'''$2^8$ shadow ray & closed for $11$--$17$ zeros, so $\ge 18$ zeros (builds 422, 453, 483) & \CA\\''',
r'''$2^8$ shadow ray & closed for $11$--$18$ zeros, so $\ge 19$ zeros (builds 422, 453, 483, 523) & \CA\\
weight $54$ & $1{,}450$ of $30{,}465$ cells certified, all $665$ weakest included (build 522) & \OPEN\ (priced)\\
co-weight $12$, top leaves & all $19$ leaves $j=4..22$ closed (build 524) & \CA\\
$R=5$, ray $a\equiv 0 \bmod 1458$ & no solution with $a\le 1.866\cdot 10^{13}$ (build 525) & \CA\\''', '406-table')
edit(r'''gcd at least $12$, so the one-residue pinning lemma runs to $k=12$ and the ray loses $16$ and $17$
zeros \CA.''',
r'''gcd at least $12$, so the one-residue pinning lemma runs to $k=12$ and the ray loses $16$ and $17$
zeros \CA. Build 523 runs the cone at $s=9$ on all six moduli and a sum-set sieve kills every one of the
$307$ reverse-carry families ($k=2..12$, about $3\cdot 10^{13}$ lifted tuples) in $25$ seconds, so the ray
loses $18$ zeros as well \CA; $20$ zeros is \OPEN, and three moduli are provably not enough for that sieve.''', '406-ray')

# ---------------------------------------------------------------- #406 several bits
edit(r'''six bits, three trits, $a\ge 1$ & stage A and stage B dead: $g,h\le 17$ (build 486) & \CA\\''',
r'''six bits, three trits, $a\ge 1$ & stages A--E dead; exactly $22$ values in all (builds 486, 506) & \PROVED\ + \CA\\
seven bits, three trits & $57$ solutions for $k\le 220$; stage A at $NF=6$ dead (build 528) & \CA\ / \OPEN\\
two bits, weight $10$ & lifted twins are invisible to every lens; $\le 5$ copies die on two states (build 526) & \OPEN\\
three bits, weight $4$, $K=14$ & stage A dead; $K=16$ on $7$ of $64$ chunks (build 527) & \CA\ (partial)\\''', 'multibit')

# ---------------------------------------------------------------- half tube table
edit(r'''half tube, $K=24$ & incumbent $275$, unbeaten on $40.9\%$ of the tasks (build 493) & \CA\ (partial)\\''',
r'''half tube, $K=24$ & $H_{\max}(24)=275$ over all of $\mathbb N$, $557{,}408{,}600{,}212$ nodes (build 505) & \CA\\
half tube, $K=25$ & incumbent $279$; the champions' root closed at $279$ (build 536) & \CA\ (partial)\\''', 'tubes-table')
edit(r'''decade 18 & $33$ slices resolved; $T_{\rm cell}\ge 137$, $T^*\ge 134$ (builds 471, 499) & \CA\ (partial)\\''',
r'''decade 18 & @@E2_539@@ & \CA\ (partial)\\''', 'tubes-decade18')
edit(r'''$410$ such runs of length $11$ appear in the first $2\cdot10^5$ letters \MEAS.''',
r'''$410$ such runs of length $11$ appear in the first $2\cdot10^5$ letters \MEAS. The forbidden list is
exact to $10^6$: $47{,}393$ values with no undecided test; the density $h=\sum_t(2/3)^t[y<r_t]$ restricted to
the fat window is invariant, and its jumps sit on infinitely many distinct points (build 532) \PROVED\ \CA.''', 'forbidden')
edit(r'''Finiteness of $c_{\rm closed}/c_{\rm open}$ still needs uniform window growth \COND.''',
r'''Finiteness of $c_{\rm closed}/c_{\rm open}$ still needs uniform window growth \COND.
Build 534 gives every birth an anchored twin (the letter $e+q/2$ lands its image on an integer, checked on
$349{,}406$ births), so a positive share of births with a wide twin bounds $S_{\rm closed}/S_{\rm open}$
\PROVED; that share is measured at $0.81$ on $5/4$ and $0.68$ on $9/8$, so the ratio stays \COND, narrowed
to one share.''', 'anchored')

# ---------------------------------------------------------------- spine, merge, kin wall, ladders
edit(r'''$0.907$ ($B_{3,2}$) and $0.945$ ($B_5$) to three decimals \MEAS.
\end{itemize}''',
r'''$0.907$ ($B_{3,2}$) and $0.945$ ($B_5$) to three decimals \MEAS.
\item \textbf{Kin wall and foliage (build 538).} @@KIN538@@
\item \textbf{Atom ladder (build 539).} @@LADDER539@@
\item \textbf{Gate ladders (build 533).} The pair $(306,485)$ is the unique non-trivial landing with
$\varepsilon<0.0046$ for every $N\le 80{,}000$ \PROVED\ + \CA, and the pre-seam level-$1$ hazard is exactly
$1/8$ at every $m^*$ \CA.
\end{itemize}''', 'spine')

# ---------------------------------------------------------------- units, dip, ridge
edit(r'''upper-bound dips at $70,72,78,80$ are real is \OPEN.''',
r'''upper-bound dips at $70,72,78,80$ are real is \OPEN. The three gap lengths now come with their exact
multiplicities by hand, and a $2^{14}3^7$ residue table pushes $n=69$ to $w_{\min}(2^{69})\ge 10$ (build 531)
\PROVED\ \CA; whether $70$ is a second certified dip is \OPEN.''', 'units')
edit(r'''(build 488) \PROVED\ \CA. The generic part of the period is \OPEN, so the global rate $0.897791$ is
unchanged and $0.8927645$ is \COND.''',
r'''(build 488) \PROVED\ \CA. The generic part of the period is \OPEN, so the global rate $0.897791$ is
unchanged and $0.8927645$ is \COND. Build 529 proves both branches map each band into the next one down and
certifies a whole-line envelope $\sup R_d\le 1.116950\,\lambda_+^d$ for $d\ge 9$, with
$F_{d+1}\le 0.922337\,\lambda_+^{d+1}$ off the window \CA; the condition now sits only on the lattice copies.
Build 530 shows the fourth power sum $\sum_t|G_t|^4=3^{k-1}6^{k-1}$ exactly and splits the eighth moment into a
pair-locked part that falls at $2^{-1/2}$ per digit (proved for $p=1$) and a diagonal reduced to one number \OPEN.''', 'rung')

# ---------------------------------------------------------------- swap gap (build 535)
edit(r'''on every slice to $L=5000$; an exact cycle scan finds no new cycles to $L=50$ (build 495) \PROVED\ \CA.''',
r'''on every slice to $L=5000$; an exact cycle scan finds no new cycles to $L=50$ (build 495) \PROVED\ \CA.
Build 535 pins a strip hit $m^a+s2^b=kD$ at both ends: $k$ is odd, $v_2(1+km^{U-a})=b$ and
$v_m(k2^{L-b}-s)=a$, so for $|k|=1$ the gap is at most $mL+8U$ \PROVED. A solver built on the two pins
sweeps the strip clean for $m=3,5,7$ to $L=25{,}000$ in seconds, and a segmented meet-in-the-middle scan finds
no primitive cycle for $L=51..60$ \CA. That $|k|=1$ holds for every $L$ rests on a non-approximation bound for
$2^L/m^U$ \COND.''', 'swap')

# ---------------------------------------------------------------- appendix A
edit(r'''\paragraph{Why the copy.}''',
r'''\paragraph{Version 3.} The gate, widened to every build folder numbered $400$--$599$ and extended to
\texttt{MAXBUILD = 541}, runs from \texttt{cleangate542/}. It adds the per-build verifiers of builds
503--541, the Key 6.1 and Key 7.0 referees in full mode, and the atlas checker of build 540, and it again
requires the archive untouched; its result is recorded in \texttt{cleangate542/raw/}. The concept record
for all versions is \texttt{doi:10.5281/zenodo.25303789}.

\paragraph{Why the copy.}''', 'appendixA')

FILL = {}
exec(open(os.path.join(HERE, 'fill541.py')).read(), {'FILL': FILL})
for k, v in FILL.items():
    if tex.count(k) != 1: raise SystemExit(f'placeholder {k} found {tex.count(k)} times')
    tex = tex.replace(k, v)
if '@@' in tex: raise SystemExit('unfilled placeholder')
open(OUT, 'w').write(tex)
print(f'wrote {OUT}: {len(EDITS)} anchored edits ({", ".join(EDITS)}), {len(FILL)} fills')
