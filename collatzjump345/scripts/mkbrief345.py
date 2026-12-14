"""Build 345 brief sync: write harness294/MASTER_BRIEF_278_345.md from MASTER_BRIEF_278_339.md plus Builds 340-345 read from disk.
Line-anchored patches; asserts every anchor exists exactly once; then scans for person-named labels outside backticks.
Build 345's own numbers come from raw/B345_facts.json (written at the end of the build)."""
import re, json
H = '/mnt/project-files/harness294/'
F = json.load(open('/mnt/project-files/collatzjump345/raw/B345_facts.json'))
s = open(H + 'MASTER_BRIEF_278_339.md').read()
def sub1(old, new):
    global s
    assert s.count(old) == 1, ('anchor', old[:60], s.count(old)); s = s.replace(old, new)
def append_cell(prefix, text):
    global s
    lines = s.split('\n'); hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits)); l = lines[hits[0]].rstrip()
    assert l.endswith('|'); lines[hits[0]] = l[:-1].rstrip() + ' ' + text + ' |'; s = '\n'.join(lines)
sub1('# Campaign document: Builds 278–339, the 62-build campaign', '# Campaign document: Builds 278–345, the 68-build campaign')
s = s.replace('331, 335 and 339.)', '331, 335, 339 and 345.)', 1)
B340 = ('- Build 340 drew the cooling diagram of the relay partition function Z_m(ρ). Differencing 319\'s tree files gives the exact weight-depth '
        'spectrum N_m(w) for w ≤ 49, m ≤ 78 on B₃,₂ (112,091,088,655 nodes, no new tree run; 1550/1550 cells match full histograms to m = 30). '
        'On the coin model the zero-entropy floor is c_step = 3·H⁻¹(2/3) = 0.5218570 and the tree freezes onto its lightest word below '
        'ρ_f = 0.2105839 (PROVED). ρ = ¼ is on the warm side, and 327\'s "6% per step" drift was a young-tree transient: rigorous lower bounds give '
        'an average of at most 1.4% per step from m = 26 to 60 (COMPUTER-ASSISTED). The front lags c_step·m by about 1.15·ln m + 2.75 bits (MEASURED).')
B341 = ('- Build 341 proved the carry-drop lemma: folding a sum of w powers of 3 modulo 3^L − 1 gives a residue X with S₃(X) ≤ w and '
        'S₃(X) ≡ w mod 2 (PROVED, three lines). Least digit sums of the deep-tail classes are 16, 24, 30, 40 at L = 18, 36, 54, 72, so the '
        'tail leaves are empty for every weight ≤ 34 once j ≥ 7 and every weight ≤ 38 once j ≥ 12 (COMPUTER-ASSISTED), covering 325\'s and '
        '338\'s tails with no tables. Mapping all 4096 low-trit classes at L = 72: **if 2ⁿ ∈ 𝒞₃ with n > 8 and wt₃(2ⁿ) ≤ 34, then '
        'n ≡ 8 mod 2,246,166,211,421,844,227,880 (COMPUTER-ASSISTED)**; 2⁸\'s own class is the only one a fold can never kill.')
B342 = ('- Build 342 cut the pinned pool into polynomial fibers A = A₀ + 3^m t. The top m digits freeze to G_m(u₀) and the phase is a polynomial '
        'in t of the predicted degree (PROVED). The fiber-pair bound is dead in base 3: E_k ≤ 2·24^(k−1) is an exact do-nothing identity and '
        'pairing never beats it (unfreezing a trit costs 4·√3 against 2·3). New exact lemma: pairs with the same B₀ cancel to zero inside every '
        'fiber (PROVED). Summing B₁-low digits coherently and paying absolute values only on B₀ pairs gives Λ ≈ 16.38, **0.8944 per trit '
        '(MEASURED, k = 2..9)**, under 339\'s proved 0.8978; no α-by-α transfer constant below 24 exists.')
B343 = ('- Build 343 reduced the ρ = ½ relay ratio to one coin statistic: Z_(m+1)/Z_m = ¾ + (3/8)·X_m with X = 2p₀ − p₃ (PROVED, 0 failures in '
        'exact rationals to m = 32), so X ≤ 2/3 − δ eventually would give linear s_min growth and empty the relay cell. On B₃,₂, sup X = 0.397 '
        'and X sits in 0.238–0.260 from m = 16 (MEASURED to m = 32, 4.3·10⁹ words); the ghost control averages 0.684 → 2/3 (PROVED lower side). '
        'The coin at depth m is a fixed 2-to-1 function of z mod 32 (PROVED + exhaustive), so mixing is "is z mod 32 balanced inside its '
        'mod-4 class": the tilted law of z mod 256 is within 0.005 of uniform at m = 32.')
B344 = ('- Build 344 exhausted the 2³² pure cone to weight 28: 984,658,232,562 nodes, Emax(28) = 105, so **every y₀ ≥ 10 with S₂(y₀) ≤ 28 '
        'drops below itself within 106 B₃,₂ returns (COMPUTER-ASSISTED)**. The two-shell fast-forward is exact but not faster. The gap between '
        'the measured growth 3.33 and the saddle 3.55 is mostly the barrier law R ≈ (1/x*)(1 − 3/(2K)) from the square-root edge of a '
        'zero-drift walk (MEASURED: an exact-boundary coin model gives A = 3.5542 for B₃,₂ and 28.3296 for 3x+1); carries shrink the tree to '
        'a nearly frozen 3% of the coin count.')
B345 = open('/mnt/project-files/collatzjump345/raw/B345_bullet.txt').read().strip()
sub1('- Build 300 aimed the dual pincer', '\n'.join([B340, B341, B342, B343, B344, B345]) + '\n- Build 300 aimed the dual pincer')
append_cell('| **#406 weight floor**', '**341: wt₃ ≤ 34 forces n ≡ 8 mod 2.2·10²¹ (carry-drop fold through 3⁷², 3⁵⁴, 3¹⁰⁸); deep tails empty to weight 38**')
append_cell('| **Rung 3a character-sum rate**', '**342: B₀-block bound 0.8944 per trit (MEASURED k ≤ 9); same-B₀ zero lemma PROVED; fiber-pair bound dead**')
append_cell('| B₃,₂ binge price s_min(m)', '**340: exact spectrum N_m(w) to m = 78; front ≈ 0.5219·m + 1.15·ln m + 2.75 (MEASURED). 343: ratio = ¾ + (3/8)X, X ≈ 0.25 measured, threshold 2/3**')
append_cell('| **Full-excursion meter e_min(m)**', '**344: weight ≤ 28 ⇒ drop within 106 returns (9.8·10¹¹ nodes). ' + F['row'] + '**')
E = ('\n\n65. **Freezing is real but ρ = ¼ is warm (340, PROVED + COMPUTER-ASSISTED).** A transient drift on a young tree looked like a frozen '
     'phase. Exact spectra from old tree files settled it without a new run.\n\n'
     '66. **A digit sum can only drop under a fold (341, PROVED).** Folding mod 3^L − 1 is a carry machine that loses 2 per carry, so every '
     'tail class carries a floor; the one class it can never kill is the one holding a real solution (2⁸).\n\n'
     '67. **Pairing loses to coherence (342, PROVED identity + MEASURED rate).** Taking absolute values on pairs pays square-root cancellation '
     'on a sum that is only 3× longer; the cure is to sum whole same-B₀ blocks first.\n\n'
     '68. **One coin statistic decides the ρ = ½ ratio (343, PROVED).** The threshold X < 2/3 is sharp on the ghost control; on B₃,₂ the coin '
     'is a 2-to-1 read of z mod 32 and is measured balanced, which is a statement about averages, not about the lightest path.\n\n'
     '69. **The slow climb is the barrier, not the carries (344, MEASURED).** A zero-drift walk pinned at a square-root edge pays 3/(2K) per '
     'level; that explains most of the gap to the saddle.\n\n'
     '70. **' + F['lesson'] + '**')
lines = s.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('64. **Coset projection')); lines[i] = lines[i] + E; s = '\n'.join(lines)
sub1('## 4. Audit 269 tally, Builds 278–339', '## 4. Audit 269 tally, Builds 278–345')
append_cell('| **A** (local', '; carry-drop lemma (341); same-B₀ zero lemma, fiber-pair no-go (342); ratio-coin identity and 2-to-1 coin lemma (343); JUMP12 slack-guard lemma (345)')
append_cell('| **C** (statistics', '; freezing point 0.2105839, front lag (340); B₀-block rate 0.8944 (342); tilted coin balance X ≈ 0.25 (343); barrier law 3/(2K), carry factor 0.029 (344); greedy far-bit price (345)')
append_cell('| **D** (finite window', '; deep-tail floors and the 2⁸ class mod 2.2·10²¹ (341); 2³² cone to weight 28 (344); ' + F['tallyD'])
sub1('## 5. Where everything lives (278–339)', '## 5. Where everything lives (278–345)')
lines = s.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('| 340 |'))
lines[i] += ('\n| 341 | `cyclotail341/` | `build341.md` (`scripts/lib341.py`, `scripts/p0_341.py`, `scripts/e1_341.py`, `scripts/depth341.py`, `scripts/nodemap341.py`, `scripts/class8_341.py`, `scripts/anchor341.py`, `scripts/ctrl341.py`) |'
             '\n| 342 | `polyfiber342/` | `build342.md` (`scripts/lib342.py`, `scripts/p0_342.py`, `scripts/e1_342.py`, `scripts/block342.py`, `scripts/blocksup342.py`, `scripts/e2_342.py`, `scripts/ctrl342.py`) |'
             '\n| 343 | `coinmix343/` | `build343.md` (scanner `scripts/coinmix343.c`, `scripts/ana343.py`, `scripts/ana2_343.py`, `scripts/e2_343.py`, `scripts/ctrl343.py`) |'
             '\n| 344 | `twoshell344/` | `build344.md` (cone engine `scripts/twoshell344.c`, `scripts/merge344.py`, coin DP `scripts/conedp344.c`, `scripts/fit344.py`) |'
             '\n| 345 | `collatzjump345/` | `build345.md` (JUMP12 engine `scripts/collatzjump345.c`, shard runner `scripts/run12.sh`, `scripts/merge345.py`, guard checks `scripts/p0_345.py`, beam `scripts/steer345.py`, `scripts/verify345.py`, `scripts/ctrl345.py`; patcher for this file `scripts/mkbrief345.py`) |')
s = '\n'.join(lines)
lines = s.split('\n'); i = next(k for k, l in enumerate(lines) if l.startswith('| `MASTER_BRIEF_278_339.md`'))
lines[i] = '| `MASTER_BRIEF_278_345.md` | this file (Build 345); supersedes 278_339 and every earlier brief (all kept on disk unchanged) |'
s = '\n'.join(lines)
s = s.replace('(re-run in 322, 325, 327, 329, 332, 335 and 340)', '(re-run in 322, 325, 327, 329, 332, 335, 340 and 345)')
s = s.replace('| File | State (checked in Build 340) |', '| File | State (checked in Build 345) |')
s = s.rstrip('\n') + ('\n\nBuilds 340–345 work the weight meters from both ends. On the relay side the partition function is mapped exactly '
     '(340), the ρ = ½ ratio is reduced to one coin statistic with a sharp threshold (343), and the coin is measured balanced. On #406 a '
     'three-line fold lemma empties every deep tail to weight 38 and pins low-weight counterexamples to 2⁸\'s class (341). Rung 3a gets a '
     'coherent-block route measured at 0.8944 per trit (342). On the excursion cones B₃,₂ reaches weight 28 and the saddle gap is explained '
     '(344), and ' + F['closing'] + ' The wall is untouched.\n')
open(H + 'MASTER_BRIEF_278_345.md', 'w').write(s)
bad = re.compile(r"\b(Hensel|Fermat|Euler|Baker|Lyapunov|Terras|Lagarias|Parseval|H[öo]lder|Cauchy|Schwarz|Kloosterman|Weil|Gibbs|Shannon|Derrida|Fourier|Galois|Dirichlet|Riemann|Gauss|Legendre|Chebyshev|Hasse|Mahler|Catalan|Mihailescu|Collatz|Kolmogorov|Markov|Bernoulli|Boltzmann|Ising|Kesten|Bramson|Biggins|Airy|Jensen|Ramanujan|Hadamard|Ces[àa]ro|Stirling|Chernoff|Cram[ée]r)\b")
txt = re.sub(r'`[^`]*`', '', s)
hits = sorted(set(m.group(0) for m in bad.finditer(txt)))
newpart = re.sub(r'`[^`]*`', '', B340 + B341 + B342 + B343 + B344 + B345 + E + json.dumps(F, ensure_ascii=False))
newhits = sorted(set(m.group(0) for m in bad.finditer(newpart)))
print('MASTER_BRIEF_278_345.md written,', len(s.split('\n')), 'lines; person-named labels outside backticks in the NEW text:', newhits or 'none',
      '; in the inherited text:', hits or 'none')

# ---- BLINDSPOT_CHALLENGE.md resync (old copy saved in collatzjump345/raw/) ----
C = open(H + 'BLINDSPOT_CHALLENGE.md').read()
open('/mnt/project-files/collatzjump345/raw/BLINDSPOT_CHALLENGE_pre345.md', 'w').write(C)
def csub(old, new):
    global C
    assert C.count(old) == 1, ('challenge anchor', old[:60], C.count(old)); C = C.replace(old, new)
csub('Benchmarks below are synced to Build 329.', 'Benchmarks below are synced to Build 345.')
csub('(or prove the pinned 12^k hypothesis, which gives 0.849).',
     '(or prove the pinned 12^k hypothesis, which gives 0.849).\n- Build 342 measured a route below that ceiling: pairs with the same B₀ cancel to exactly zero inside every polynomial fiber (PROVED), '
     'and summing B₁-low digits coherently before taking absolute values gives Λ ≈ 16.38, **0.8944 per trit (MEASURED, k = 2..9, not proved)**. '
     'Pairing digit strings inside a fiber is dead (it never beats the exact identity E_k ≤ 2·24^(k−1)).')
csub('- two-bit #406 weight 4 with i ≥ 301',
     '- Build 341 adds a fold floor: if 2ⁿ ∈ 𝒞₃ with n > 8 and wt₃(2ⁿ) ≤ 34, then n ≡ 8 mod 2,246,166,211,421,844,227,880 (carry-drop lemma, PROVED, '
     'plus exact class tables, COMPUTER-ASSISTED), and every deep tail is empty to weight 38. A weight-20 entry may use this; it still has to close the shallow tree.\n'
     '- two-bit #406 weight 4 with i ≥ 301')
csub('every y₀ ≥ 10 in ℕ of weight ≤ 27 drops below itself within 101 returns, whatever the size (Builds 316 and 328, floor 2³²; the tree grows about 3.33× per weight, saddle 3.552,',
     'every y₀ ≥ 10 in ℕ of weight ≤ 28 drops below itself within 106 returns, whatever the size (Builds 316, 328 and 344, floor 2³²; the tree grows about 3.33× per weight, saddle 3.552, the gap being mostly a 3/(2K) barrier correction,')
csub('every x₀ ≥ 2 with binary weight ≤ 11 drops within 1010 steps; the tree grows about 20× per weight level (saddle 28.33).',
     F['challenge'])
csub('(uniform Gibbs coin, about 1.73^m paths)', '(uniform tilted coin, about 1.73^m paths; Build 343: the ratio is exactly ¾ + (3/8)X with X ≈ 0.25 measured and 2/3 the sharp threshold)')
open(H + 'BLINDSPOT_CHALLENGE.md', 'w').write(C)
txt = re.sub(r'`[^`]*`', '', C)
print('BLINDSPOT_CHALLENGE.md resynced to Build 345; person-named labels outside backticks:', sorted(set(m.group(0) for m in bad.finditer(txt))) or 'none')
