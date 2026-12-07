# The Collatz Wall: Obstruction Map & AI Stress-Test

An open-source map of the mathematical obstructions blocking a proof of the **Collatz Conjecture** and **Erdős Problem #406**—and a negative-result benchmark for frontier AI models.

*Maintained by Brendon James Thomson, former Pure Mathematics PhD student at the University of Toronto.*

---

## Core Rule

This repository does **not** accept full proof claims. We only accept:
1. **Obstruction Maps:** Documenting a mathematical framework thrown at Collatz or Erdős #406 and the exact structural, spectral, or Diophantine wall where it breaks.
2. **Formalized Sub-Lemmas:** Clean reformulations, unconditional partial results, or exact algebraic reductions.
3. **AI Benchmark Runs:** Testing whether frontier models recognize the wall or hallucinate bogus proofs when subjected to lethal negative controls.

---

## The Wall Map (Four Volumes — Builds 97A–277)

- **Volume 1 (Builds 97A–202):** [Collatz Shop Log & Statistical Graveyard](vol1-collatz-shop-log.pdf) — Empirical lab log, exact laws, and the six statistical traps that killed our false positives.
- **Volume 2 (Builds 203–248):** [The Coupling Seam and the Minimal Core](vol2-coupling-seam-monograph.pdf) — Formal structural obstructions, Base-6 light-cone board dynamics, unconditional theorems, and the real half-circle shadow $Z$.
- **Volume 3 (Builds 249–272):** [Obstruction Taxonomy & Global/Non-Abelian Closures](vol3-obstruction-taxonomy.pdf) — Unifies Collatz and Erdős #406 around the Free/Forced Seam, audits all prior builds into Buckets A–D, and closes delayed potentials (Build 270), 2-Mahler $\odot$ 3-Mahler Hadamard overlaps (Build 271), and non-abelian Conway tiling groups (Build 272).
- **Volume 4 (Builds 273–277):** [Frontier Instruments, Profinite Ghosts & The Exact Price of the Seam](vol4-frontier-seam-audit.pdf) — Audits multi-center Diophantine interpolation (proving the $`\log_3 N`$ trit-budget tie and $`\lvert 2^q - 3^p \rvert_3 = 1`$), batched quadratic-phase transforms and carry-save deferral (degree-3 carry escape, symplectic $`W`$-AND lower bounds, and the #406 Window Lemma), and profinite / $`\Pi_1\text{–}\Pi_2`$ reductions ($`\mathbb{Q}_{(6)}^{+}`$ discreteness separation and #406's $`2^{\aleph_0}`$ Cantor ghosts), closing with the Frozen-Seam Theorem ($`2^{3^r - 1}`$ dying at exact trit $`r + 5`$ for all $`r \ge 4`$ via $`Q_\infty = -\frac{1}{2} - \frac{\log 4}{12}`$) and the $`\frac{p - 1}{p}P + 1`$ linear-lift law (killed as a dynamics detector by the plain-halving wire control).

---

## Executive Thesis: The Three-Legged Wall (Audit 269)

Across 277 builds, every proof strategy tested fails to hold three legs simultaneously:
1. **Digits (Exact Arithmetic):** Valuations, carries, integrality, and phase/location.
2. **Real Size:** Positivity, magnitude, and the infinite zero-tail ("cold feed") above a positive integer's top bit.
3. **Pointwise Aperiodic Infinite Horizon:** A forward statement about every seed, past its own bit-length, along an orbit that need not repeat.

| Bucket | Content | Characteristic Failure |
| :--- | :--- | :--- |
| **A** | Digits only (mirror-blind) | Holds verbatim on negative integers ($-1, -5, -17$); cannot separate positive from negative dynamics. |
| **B** | Size only / continuum | Height bounds and real-line dynamics; blind to integrality at primes $p \ge 5$. |
| **C** | Blurred (averages, $L^1 / L^2$ magnitudes) | Reads moduli, not phases; loses a power of the scale (e.g., $X^{0.28}$ on #406) or hits the $\log_3 N$ trit-budget tie. |
| **D** | Finite / pointwise / periodic | Exact on fixed rungs, moduli, rational ghosts, or closed loops; never crosses the forced-zone seam for aperiodic orbits. |

**The Closure Axis (Vol. 3–4):** Every all-length theorem in the archive lives on the **closed side** ($\Pi_1$: cycles, periodic residue scans, single integers, rational profinite ghosts), where independence from a consistent base theory implies truth. The open problem lives in the **aperiodic residue** ($\Sigma_2$: potential runaways and forced-zone middle digits), where no finite certificate exists.

---

## Lethal-Control Gauntlet

Every build is audited against mandatory negative controls before any claim is recorded:
- **$5x+1$:** Loops at $1, 13, 17$ and apparent runaways ($7$ reaches $2^{290}$ in $2{,}000$ steps); catches tools blind to $\log_2 q < 2$ vs. $\log_2 q > 2$.
- **Negative $3x+1$ cycles ($-1, -5, -17$):** Genuine integer cycles of the same map; catches sign-blind (Bucket A) invariants.
- **Base 4 & Base 5 for Erdős #406:** Base 4 has infinitely many hits (every even $n$, nilpotent doubling); Base 5 tests whether an argument relies on anything specific to base 3 beyond $2$ being a $p$-adic unit.
- **$B_3$ vs. $B_{3,2}$:** Provably convergent cooldown machine vs. worst-block $9/8$ boundary case; catches "complexity" metrics that convergent maps also exhibit.
- **Plain halving ($x \mapsto \lfloor x/2 \rfloor$):** A bare bit-reading wire; catches spectral or Koopman-lift instruments that price cyclic group scans rather than nontrivial dynamics.
- **Rational loop ghosts ($76/5$, $251/13$ in $\mathbb{Q}_{(6)}^{+}$):** Positive rational cycles of $T$ satisfying order, $2$-adic and $3$-adic integrality, and the closing product; isolates discreteness at primes $p \ge 5$ as mandatory.

---

## Standing Benchmarks

- **Collatz Loop Floor:** $10{,}781{,}274$ odd steps ($p_{16}$ convergent numerator of $\log_3 2$, with $q_{16} = 17{,}087{,}915$ total steps; Vol. 1, Build 118 & Vol. 4, Build 273).
- **Self-Contained Loop Length Bound:** $L \ge 125{,}743$ ($q_{12}$ convergent denominator of $\log_3 2$; Vol. 3, Builds 265 & 2
