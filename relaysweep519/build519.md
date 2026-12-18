# Build 519: Lock 5a / Lock 6. Your invariant is a one-line theorem: every integer-preserving 9/8 relay has e₃ ≡ 5 and e₇ ≡ 1 mod 8, so e₇ − e₃ ≡ 4 mod 8 and v₂(e₇ − e₃) = 2, always. From there the carry-relay identity generalises exactly to every relay, and the corner count is 2^(K−1) on all of them. The ladder sweep to K = 54 turned up a plot twist. The five (+,+) classes are really three, because shifting by 4 swaps the two letters and maps gap g to gap −g. (+5, +1)'s ladder is exactly (+5, +9)'s plus 4 at every K from 2 to 54, and (+13, +1)'s is exactly (+5, +17)'s plus 4. The three genuinely different classes, |gap| = 4, 12 and 20, all sit on slope 2.00 ± 0.05

Folder: `relaysweep519/` (`scripts/`, `raw/`, this file). A relay (e₃, e₇) is the map y ≡ 3 mod 8 ↦ (9y + e₃)/8, y ≡ 7 mod 8 ↦ (9y + e₇)/8. A step is free when y ≡ 3 mod 4, and m_K is the least positive start that free-runs ≥ K steps. B₃,₂ is (+5, +9). The lethal control is B32P, (+5, −7).

**Read-only deps used:** `cubemitm508/` (its join engine `mitmcube508.c`, compiled unchanged into `/tmp`, its driver, and its B₃,₂ ladder for regression), `signalign448/` (the five-class list) and `cofactor475/` (the (+5, +17) context), `hullseries511/` (the y-chart conventions), `reposync411/`, `harness294/`. Nothing outside `relaysweep519/` was written. C went into `/tmp`. Python ran as `python3 -I -B`.

| file | what it does |
|---|---|
| `scripts/p0_519.py` | The invariants on a 36-relay grid (e₃ ∈ {−11, …, 29}, e₇ ∈ {−15, …, 25}): v₂, D_t/8^t mod 8, the general carry identity on 3,900 random steps each, and the corner count at K = 10 (`raw/P0.txt`, `raw/P0.json`). |
| `scripts/ladder519.py` | 508's driver with the relay passed as two offsets. Every returned corner is re-checked in Python big integers. |
| `scripts/e2_519.py` | Slope fits and replays (`raw/E2.txt`, `raw/E2.json`). |
| `scripts/verify519.py` | `raw/verify.txt`. |

---

## The short version

### 1. P0: the universal invariants (PROVED, then checked on 36 relays)

**(a) The valuation.** Integer preservation forces it. 9·3 + e₃ ≡ 0 mod 8 means e₃ ≡ 5 mod 8. 9·7 + e₇ ≡ 0 mod 8 means e₇ ≡ 1 mod 8. So **e₇ − e₃ ≡ 4 mod 8, and v₂(e₇ − e₃) = 2 for every valid relay, positive offsets or not.** (B32P has it too: −7 − 5 = −12.)

**(b) The cube generators.** The corner of a switch word ε is r = r₀ + Σ ε_t·D_t mod 2^(3K−1), with r₀ = −e₃ (the fixed point of letter L) and D_t = −(e₇ − e₃)·8^t·9^(−(t+1)). Since 9 ≡ 1 mod 8, **D_t/8^t ≡ −(e₇ − e₃) ≡ 4 mod 8 on every relay.** The generators always sit exactly at 4 × 8^t mod 8^(t+1). That's why every relay has the same 2^(K−1) corner cube.

**(c) The general carry-relay identity.** Build 510's c_t = −9^(−t)(y_t + 5) becomes, for any relay,

> **y_t + e₃ = 9^t·(r − S_t)/8^t  (mod 2^(3K−1−3t)),  S_t = r₀ + Σ_(i<t) ε_i D_i.**

Proof: both sides start at r + e₃. Both obey the same step rule X ↦ (9X + ε_t·(e₇ − e₃))/8. For the left side that's just the relay step rewritten around −e₃. For the right side it's the definition of D_t. Checked: 0 violations on 36 relays × 3,900 steps.

**(d) The count.** Exactly 2^(K−1) corners mod 2^(3K−1) on every relay (512 at K = 10, all 36). So the plain counting forecast for the least corner is 2^(2K) on every relay, the same 2.000 bits per step.

**A conjugacy you get for free (PROVED; this is the plot twist).** Shift by 4 instead of by 8. Then y ≡ 3 mod 8 becomes y + 4 ≡ 7 mod 8, so the two letters trade places, and free steps stay free (4 ≡ 0 mod 4). Writing it out:

> **step_(e₃, e₇)(y) + 4 = step_(e₇ − 4, e₃ − 4)(y + 4).**

So relay (e₃, e₇) is conjugate to (e₇ − 4, e₃ − 4), which flips the gap g = e₇ − e₃ to −g. (Checked on 20,000 random starts.) Combined with 448's y ↦ y + 8c shift, the five (+,+) classes pair up:

- (+5, +1) [gap −4] ↔ (+5, +9) [gap +4];
- (+13, +1) [gap −12] ↔ (−3, +9) ~ (+5, +17) [gap +12];
- (+21, +1) [gap −20] ↔ (−3, +17) ~ (+5, +25) [gap +20], outside the original five.

**So there are three genuine shapes, |gap| = 4, 12, 20, not five.**

### 2. E1/E2: the five ladders to K = 54 (COMPUTER-ASSISTED, exact)

Every rung was replayed in big integers (it free-runs exactly the recorded number of steps), and every ladder is monotone. The (+5, +9) ladder reproduces cubemitm508's B₃,₂ ladder at every K = 20..54.

**The conjugacy shows up exactly in the data:** (+5, +1)'s m_K is (+5, +9)'s **plus 4 at every K = 2..54.** (+13, +1)'s is (+5, +17)'s **plus 4 at every K = 2..54.** (At K = 1 both are 3.) For example, m₅₄ = …917655 on (+5, +9) and …917659 on (+5, +1).

| class | \|gap\| | fitted slope, K = 20..54 | mean log₂ m_K / K | range of log₂ m_K / K |
|---|---|---|---|---|
| (+21, +1) | 20 | **1.965** | 1.983 | 1.879 – 2.070 |
| (+13, +1) ≅ (+5, +17) | 12 | **2.051** | 1.995 | 1.657 – 2.108 |
| (+5, +1) ≅ (+5, +9) | 4 | **2.016** | 1.997 | 1.911 – 2.059 |

- **All three genuine classes sit on slope 2.00 ± 0.05,** and every mean is within 0.02 of 2. Slope fits over 35 rungs wobble by a few hundredths because the ladder moves in jumps (over-delivering rungs). The mean ratio is the steadier number.
- **The gap size doesn't matter.** |gap| = 20 (its m_K / K mean is 1.983) behaves like |gap| = 4 (1.997). That's what (b) and (d) predict: every relay has the same cube with generators at exactly 4 × 8^t. The gap only enters through the odd unit −(e₇ − e₃)/4, which shuffles which corner is which without changing how many there are.
- 475's "+12 at 1.66" mirage shows up here as the minimum of the range (1.657, at small K). By K = 54 the +12 class reads 2.05.

**Lethal control.** B32P, (+5, −7), passes every invariant in P0 (v₂ = 2, generators at 4 × 8^t, 2^(K−1) corners). Its ladder is still stuck at 7, which free-runs forever. **The invariants are shared by ghost and honest relays alike. The engine that makes the honest ladders climb is positivity, exactly as in Builds 511–515.**

---

## Status ledger

| claim | tag |
|---|---|
| v₂(e₇ − e₃) = 2 for every integer-preserving 9/8 relay | PROVED; 36/36 grid |
| D_t/8^t ≡ 4 mod 8 on every relay | PROVED; checked t < 13 |
| General carry-relay identity y_t + e₃ = 9^t (r − S_t)/8^t | PROVED; 0 violations in 140,400 checks |
| Exactly 2^(K−1) corners on every relay | PROVED (generator form) + checked K = 10 |
| Letter-swap conjugacy y ↦ y + 4: (e₃, e₇) ≅ (e₇ − 4, e₃ − 4), gap ↦ −gap | PROVED + checked |
| (+5, +1) = (+5, +9) + 4 and (+13, +1) = (+5, +17) + 4 at every K = 2..54 | COMPUTER-ASSISTED, exact |
| Five ladders to K = 54, replayed; three genuine classes, slopes 1.965 / 2.051 / 2.016, means 1.983–1.997 | COMPUTER-ASSISTED |
| Slope 2 for all K on every (+,+) relay | OPEN (the same Lock 5a sentence, now relay-independent) |

---

## Where it breaks, and the next welds

- **Lock 5a is now relay-independent.** Every (+,+) relay has the same cube, the same generators mod 8^(t+1), the same carry identity and the same counting forecast. So any proof of the slope-2 floor for B₃,₂ that only uses those facts plus positivity proves it for every (+,+) relay at once. Build 515's pinned-integers sentence is the target, and it doesn't care which relay you're on.
- **The gap enters only through one odd unit.** A natural next test is whether m_K for |gap| = 12 or 20 can be written as a relabelling of the |gap| = 4 corners by multiplication by that unit. If it can, there's really one Lock 5a ladder, not three.
