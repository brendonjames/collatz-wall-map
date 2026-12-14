"""Build 340 E2.2: write harness294/MASTER_BRIEF_278_339.md from MASTER_BRIEF_278_335.md plus Builds 336-339 read from disk.
Line-anchored patches; asserts every anchor exists exactly once; then scans the new file for person-named labels outside backticks."""
import re, sys
H = '/mnt/project-files/harness294/'
s = open(H + 'MASTER_BRIEF_278_335.md').read()
def sub1(old, new):
    global s
    assert s.count(old) == 1, ('anchor', old[:60], s.count(old)); s = s.replace(old, new)
def append_cell(prefix, text):
    global s
    lines = s.split('\n'); hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits)); l = lines[hits[0]].rstrip()
    assert l.endswith('|'); lines[hits[0]] = l[:-1].rstrip() + ' ' + text + ' |'; s = '\n'.join(lines)
sub1('# Campaign document: Builds 278–335, the 58-build campaign', '# Campaign document: Builds 278–339, the 62-build campaign')
s = s.replace('331 and 335.)', '331, 335 and 339.)', 1)
B336 = ('- Build 336 completed the base dichotomy for window potentials: a ×2^W-invariant window sum vanishes in every base that is not a power of 2, '
        'for every radius and every W (PROVED). Even bases B = 2^v·q reuse the near-collision proof with the pair (2^v, q); odd bases close with no '
        'near-collision at all, because repeated doubling drains the 2-part of B^L − 1 into the zero class and makes the sum periodic. Powers of 2 '
        'keep nonzero invariants, exactly where both mechanisms fail.')
B337 = ('- Build 337 closed **#406 run count R = 4 (runs₁(2ⁿ) ≥ 5, COMPUTER-ASSISTED)**: the lone two-pair ghost equation '
        '2^(a+9) = 512 + 3^b₃ − 3^a₃ + 3^T − 3^a₄ forces 2·3^(a₃−1) | a, which legalizes a depth-10 2-adic lens; at exponent clock 3840 '
        '(16 lens primes and 2¹⁰) no residue survives. A two-clock certificate independently shows no solution with n ≤ 10¹⁰⁰.')
B338 = ('- Build 338 closed **#406 weight 18 (wt₃(2ⁿ) ≥ 20) and co-weight 9 (wt₃(2ⁿ) ≤ D − 10)**, both COMPUTER-ASSISTED, hot and cold engines '
        'agreeing, 8/8 and 6/6 planted controls alive. Premise fix: ord₇₃(3) = 12, so 3¹⁸ − 1 = 2³·7·13·19·37·757; the single primes 757 '
        '(weight 18) and 530713 (co-weight 9) kill almost every tail pair.')
B339 = ('- Build 339 moved **Rung 3a to 0.897791 per trit (PROVED, rigorous cell numerics with interval cross-check): M_s ≤ 0.6602·0.806028^⌊s/2⌋**, '
        'below the 0.9253 distinctness ceiling. Above a class a mod 3^j the Cantor inverses form an exact affine copy of the digit set '
        '(A⁻¹ ≡ a⁻¹ − 3^j a⁻² A′ mod 3^m for m ≤ 2j), giving V_m ≤ V_j·T_(m−j) with T submultiplicative; T₁₀ ≤ 121367.09. Fixed-r coset '
        'projection is PROVED constant-only. The pinned pool reached k = 8: max_α E₈/12⁸ = 0.3557, down from 0.3854.')
sub1('- Build 300 aimed the dual pincer', B336 + '\n' + B337 + '\n' + B338 + '\n' + B339 + '\n- Build 300 aimed the dual pincer')
append_cell('| **#406 weight floor**', '**338: ≥ 20 (weight 18 closed: 144/144 tail residues dead, 86 certificates, 0 open, hot and cold)**')
append_cell('| **#406 co-weight ceiling**', '**338: wt₃(2ⁿ) ≤ D − 10 (co-weight 9 closed; 530713 kills the tail)**')
append_cell('| **#406 run-count floor R**', '**337: R ≥ 5 (R = 4 ghost equation empty at clock 3840; none with n ≤ 10¹⁰⁰)**')
append_cell('| Block equidistribution (2/3)^g', '**339: uniform while g ≤ 0.10882·r**')
append_cell('| **Rung 3a character-sum rate**', '**339: 0.897791 per trit, M_s ≤ 0.6602·0.806028^⌊s/2⌋ (affine-fiber recursion, T₁₀ rigorous); route ceiling ≈ 0.89276 (HEURISTIC)**')
E = ('\n\n61. **Window sums die in every base that is not a power of 2 (336, PROVED).** Odd bases close through the 2-part of B^L − 1 with no '
     'near-collision; even bases through the complementary odd multiplier. It shuts window potentials on every non-binary board.\n\n'
     '62. **A legal deep lens is a gift from the exponent (337, COMPUTER-ASSISTED).** A 3-adic divisibility of the exponent makes a '
     'deeper 2-adic lens legal, and depth 10 evicts the last residue class. It closes R = 4 without touching larger R.\n\n'
     '63. **One cyclotomic prime per floor (338, COMPUTER-ASSISTED).** 757 and 530713 each kill more than 99.9% of the surviving tail pairs. '
     'Floors keep falling one notch per build; the method does not scale to unbounded weight.\n\n'
     '64. **Coset projection is a constant; the fiber is a line (339, PROVED).** Restricting Cantor inverses to their residue classes mod 3^r '
     'only changes a constant, because the top fiber is still charged as all lifts. The fix is that the fiber is an affine Cantor copy, which '
     'breaks the 0.9253 distinctness ceiling; the remaining slack is the coupling of the stretch μ = βa⁻² to the outer class.')
lines = s.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('60. **Real shadows')); lines[i] = lines[i] + E; s = '\n'.join(lines)
sub1('## 4. Audit 269 tally, Builds 278–335', '## 4. Audit 269 tally, Builds 278–339')
append_cell('| **A** (local', '; base dichotomy for window sums (336); affine inverse lemma and fixed-r coset no-go (339)')
append_cell('| **C** (statistics', '; Rung 3a 0.897791 per trit, slope 0.10882 (339); pinned pool to k = 8 (339)')
append_cell('| **D** (finite window', '; #406 weight 18, co-weight 9 (338); R = 4 ghost equation (337)')
sub1('## 5. Where everything lives (278–335)', '## 5. Where everything lives (278–339)')
lines = s.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('| 335 |'))
lines[i] += ('\n| 336 | `basedichotomy336/` | `build336.md` (rank engine `scripts/rank336.py`, `scripts/sweep336.sh`, proof replay `scripts/verify336.py`) |'
             '\n| 337 | `r4ghost337/` | `build337.md` (`scripts/lib337.py`, `scripts/cert337.py`, `scripts/nm337.py`, `scripts/full337.py`, `scripts/cold337.py`, `scripts/ctrl337.py`) |'
             '\n| 338 | `floors338/` | `build338.md` (`scripts/w18engine.py`, `scripts/weight18_338.py`, `scripts/coweight338.py`, `scripts/verify338.py`, `scripts/plant338.py`, `scripts/plantco338.py`) |'
             '\n| 339 | `fibercancel339/` | `build339.md` (rigorous fiber engine `scripts/tsup339.c`, `scripts/prune339.py`, `scripts/certify339.py`, `scripts/ivcheck339.py`, all-α pinned engine `scripts/pinfft339.py`) |'
             '\n| 340 | `gibbsfreeze340/` | `build340.md` (spectrum `scripts/spec340.py`, `scripts/p0_340.py`, analysis `scripts/e1_340.py`, `scripts/ctrl340.py`; patcher for this file `scripts/mkbrief340.py`) |')
s = '\n'.join(lines)
lines = s.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('| `MASTER_BRIEF_278_335.md`'))
lines[i] = '| `MASTER_BRIEF_278_339.md` | this file (Build 340); supersedes 278_335 and every earlier brief (all kept on disk unchanged) |'
s = '\n'.join(lines)
s = s.replace('(re-run in 322, 325, 327, 329, 332 and 335)', '(re-run in 322, 325, 327, 329, 332, 335 and 340)')
s = s.replace('| File | State (checked in Build 335) |', '| File | State (checked in Build 340) |')
s = s.rstrip('\n') + ('\n\nBuilds 336–339 close three #406 rungs and move Rung 3a. The base dichotomy for window sums is complete (336). '
     'The R = 4 ghost equation is empty, so R ≥ 5 (337). Weight 18 and co-weight 9 are closed, so a counterexample needs at least 20 one-trits '
     'and at least 10 zero-trits (338). And the character-sum rate dropped from 0.925936 to 0.897791 per trit, crossing the old distinctness '
     'ceiling, because the Cantor inverses above a residue class lie on a line (339). The wall is untouched.\n')
open(H + 'MASTER_BRIEF_278_339.md', 'w').write(s)
# naming scan outside backticks
bad = re.compile(r"\b(Hensel|Fermat|Euler|Baker|Lyapunov|Terras|Lagarias|Parseval|H[öo]lder|Cauchy|Schwarz|Kloosterman|Weil|Gibbs|Shannon|Derrida|Fourier|Galois|Dirichlet|Riemann|Gauss|Legendre|Chebyshev|Hasse|Mahler|Catalan|Mihailescu|Collatz|Kolmogorov|Markov|Bernoulli|Boltzmann|Ising|Kesten|Bramson|Biggins)\b")
txt = re.sub(r'`[^`]*`', '', s)
hits = sorted(set(m.group(0) for m in bad.finditer(txt)))
newpart = re.sub(r'`[^`]*`', '', B336 + B337 + B338 + B339 + E)
newhits = sorted(set(m.group(0) for m in bad.finditer(newpart)))
print('MASTER_BRIEF_278_339.md written,', len(s.split('\n')), 'lines; person-named labels outside backticks in the NEW text:', newhits or 'none',
      '; in the inherited text:', hits or 'none')
