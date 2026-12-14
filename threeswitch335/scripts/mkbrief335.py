"""Patch MASTER_BRIEF_278_331.md -> MASTER_BRIEF_278_335.md (adds Builds 332-335: the 58-build campaign 278-335),
and scrubs the person-named labels that had crept into the prose (outside backticks). Refuses to write if any remain."""
import re
H = '/mnt/project-files/harness294/'
src = open(H + 'MASTER_BRIEF_278_331.md').read()
def rep(o, n, count=1):
    global src
    assert o in src, o[:90]; src = src.replace(o, n, count)
def line_append(prefix, add):
    global src
    L = src.split('\n')
    for k, l in enumerate(L):
        if l.startswith(prefix): L[k] = l.rstrip()[:-1].rstrip() + add + ' |'; src = '\n'.join(L); return
    raise AssertionError(prefix)
# ---- name scrub (mechanics instead of labels)
for o, n in (('completing the Cantor set', 'completing the {0,1} digit set'),
             ('For every Cantor K ≡ 1 mod 3', 'For every K ≡ 1 mod 3 whose base-3 digits are all 0 or 1'),
             ('Cantor-inverse units', 'digit-set-inverse units'),
             ('Collatz loop floor', '3x+1 loop floor'),
             ('2-adic/Fermat lifting', '2-adic lifting'),
             ('Gibbs-weighted', 'ρ-weighted'), ('Gibbs measure', 'ρ-weighted measure'), ('Gibbs law', 'weighted law'),
             ('Gibbs coin', 'weighted coin'), ('Gibbs averaging', 'weighted averaging'),
             ('Mersenne/power channel', 'all-ones/power channel'), ('Mersenne channel', 'all-ones channel'),
             ('Mersenne numbers', 'all-ones numbers 2ᵏ − 1')):
    rep(o, n, count=-1) if o in src else None
# ---- headers
rep('# Campaign document: Builds 278–331, the 54-build campaign', '# Campaign document: Builds 278–335, the 58-build campaign')
rep("`windowtube330/build330.md` and `twobitfold331/build331.md` directly. All 54 reports are on disk (§5).",
    "`windowtube330/build330.md`, `twobitfold331/build331.md`, `bingeexit332/build332.md`, `primerelay333/build333.md`, `halftube334/build334.md` and `threeswitch335/build335.md` directly. All 58 reports are on disk (§5).")
rep("It supersedes `MASTER_BRIEF_278_329.md`,", "It supersedes `MASTER_BRIEF_278_331.md`, `MASTER_BRIEF_278_329.md`,")
rep("329 and 331.)", "329, 331 and 335.)")
# ---- build bullets, after the 331 bullet
i = src.index('- Build 331 closed two-bit weight 4'); j = src.index('\n', i)
src = src[:j] + """
- Build 332 measured binge exits: a single binge does not always pay binary weight, at any depth, and two binges buy only a fixed weight discount, not a new slope (COMPUTER-ASSISTED to K = 20 on B₃,₂, K = 14 on B₅). **Build 330's background run finished: [122224, 122225] is EXTINCT at t = 2,364,280**, after peaking at 60,526 pieces; ξ\\*\\*\\* is confirmed to 9,854 digits. That is the new B₃,₂ tube record.
- Build 333 closed three bits against two trits for every exponent: **2ⁱ + 2ʲ + 2ᵏ = 3ᵃ + 3ᵇ only for 28, 82, 84, 324** (PROVED pins + COMPUTER-ASSISTED), with j ≤ 17 from 2-adic logarithms through 5, 17, 41, 193, 257, 59393, 65537 and a ≤ 5 from 3-adic logarithms. Base 5: w ≡ 3 mod 4 empty, w = 1 only 5, the 5-adic lens never dies; w = 4 and w = 5 stay OPEN.
- Build 334 turned the 3/2 half tube into a tree of parity words (k₀ mod 2ʳ decides r steps; live classes = admissible words, S(r) ~ 1.5510451884·(3/2)ʳ exactly). **Every ξ ∈ [1, 10¹⁷) leaves the half-open tube and every ξ ∈ [1, 10¹⁶) the closed one** (record 137, closed 139, both at 9,850,069,454,682,037). PROVED: no ξ > 0 has an eventually periodic parity word; every periodic phantom is ξ = 0 seen 2-adically (k(W) = −δ(W)).
- Build 335 built the real-shadow bridge: centring the B₃,₂ relay at the ghosts' midpoint (z = y + 7, z ↦ (9z ± 2)/8) makes every relay prefix's real shadow land on its own side of the (4/9, 5/9) gap, and **the gap's edges are exactly the extreme shadows** (PROVED; same for B₅ with z = y + 2 and the critical 3/2 tube). An infinite positive relay therefore gives an eternal tube point; the converse fails by an exact defect D_t (x_t is an integer shadow iff D_t = 0). ξ\\*\\*\\* has D₀ ≈ −0.6687: a phantom. The integer-anchored share of the real tube shrinks by exactly 4 per step (2 of 8 residues vs 8/9 of the circle)."""  + src[j:]
# ---- catalog entries 57-60 after entry 56
i = src.index('56. **Pin one exponent, fold the gap'); j = src.index('\n\n', i)
src = src[:j] + """

57. **A binge discount is a constant, not a slope (332, COMPUTER-ASSISTED).** Two consecutive binges can save a few bits of weight, through the free 3ʲ multiplier between them, but the saving does not grow with depth. Weight-floor arguments survive binges.

58. **Two places, two logarithms, fixed weight (333, PROVED + COMPUTER-ASSISTED).** A fixed-weight {2,3} identity is pinned by a 2-adic logarithm from one side and a 3-adic logarithm from the other; finite prime sieves then close every remaining slice. It needs the number of terms fixed.

59. **A tube survivor is a word that two digit machines agree on (334, PROVED).** In the 3/2 half tube the integer part's parity word must equal the greedy 3/2 expansion of the offset; periodic agreement forces ξ = 0. Survival statistics are then exact renewal counts.

60. **Real shadows: the tube is the relay with integrality forgotten (335, PROVED).** Centred at the ghosts' midpoint, a relay's real shadow lives exactly in the critical tube, edge for edge. The real tube keeps every itinerary; the relay additionally needs the defect D_t = 0 at every step, which costs a factor 4 per step. Real-tube extinction certifies the absence of infinite relays, never the reverse; real holdouts like ξ\\*\\*\\* are phantoms.""" + src[j:]
# ---- locations
rep("| 330 | `windowtube330/` |", """| 332 | `bingeexit332/` | `build332.md` (binge-exit census `scripts/exitweight332.c`, two-binge tree `scripts/twobinge332.c`, patcher `scripts/mkbrief332.py`) |
| 333 | `primerelay333/` | `build333.md` (census `scripts/census3bit333.c`, exponent solver `scripts/expsolve333.py`, bounds `scripts/jbound333.py`, `scripts/abound333.py`, base-5 `scripts/lensB5_333.py`) |
| 334 | `halftube334/` | `build334.md` (residue sieve `scripts/sievedz334.c`, big-integer fallback `scripts/champ334.py`, spectrum `scripts/spectrum334.py`, phantoms `scripts/ghosts334.py`) |
| 335 | `threeswitch335/` | `build335.md` (bridge `scripts/bridge335.py`, holdout defect `scripts/holdout335.py`, joint engine `scripts/joint335.py`, 35-check verifier `scripts/verify_threeswitch.py`); patcher for this file is `scripts/mkbrief335.py`; this file is `harness294/MASTER_BRIEF_278_335.md` |
| 330 | `windowtube330/` |""")
line_append('| **A** (local', '; binge discount constant (332); two-logarithm pins (333); word = expansion identity and phantom theorem (334); real-shadow bridge, exact gap edges, defect criterion (335)')
line_append('| **D** (finite window', '; [122224, 122225] extinct at 2,364,280 (332); three-bit identity closed (333); half tube empty to 10¹⁷ (334); holdout cell has 2 integer anchors, both 1 step (335)')
line_append('| **Empty cell** |', ' **After 335: still empty**')
rep("## 4. Audit 269 tally, Builds 278–331", "## 4. Audit 269 tally, Builds 278–335")
rep("## 5. Where everything lives (278–331)", "## 5. Where everything lives (278–335)")
rep("| `MASTER_BRIEF_278_331.md` | this file; supersedes", "| `MASTER_BRIEF_278_335.md` | this file; supersedes 278_331,")
rep("| File | State (checked in Build 332) |", "| File | State (checked in Build 335) |")
rep("329 and 332)", "329, 332 and 335)")
rep("**State of the empty cell after 54 builds.**", "**State of the empty cell after 58 builds.**")
src = src.rstrip('\n') + """

Builds 332–335 close finite faces and draw one new bridge. The record tube cell finally died at 2,364,280 steps (332). Three bits against two trits closed for every exponent (333). The 3/2 half tube became an exact tree of parity words, swept to 10¹⁷, with periodic phantoms shown to be ξ = 0 (334). And Build 335 showed the B₃,₂ critical tube is exactly the real shadow of the relay with integrality forgotten: every infinite relay would be an eternal tube point, the gap edges are the extreme shadows, and what separates a tube survivor from an integer relay is one exact defect that must stay 0 forever, at a cost of 4 per step. The empty cell is still empty after 58 builds.
"""
# ---- refuse to write if any person-named label remains outside backticks
t = re.sub(r'`[^`]*`', '', src)
bad = [n for n in ('Collatz', 'Fermat', 'Mahler', 'Erdős', 'Erdos', 'Cantor', 'Gibbs', 'Mersenne', 'Lyapunov', 'Terras', 'Lagarias', 'Markov', 'Hensel', 'Baker') if n in t]
assert not bad, bad
open(H + 'MASTER_BRIEF_278_335.md', 'w').write(src)
print('wrote MASTER_BRIEF_278_335.md', len(src), 'chars; name scan clean')
