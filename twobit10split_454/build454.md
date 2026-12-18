# Build 454 — weight 10 under the split sieve: most ghosts need four lifted copies, and the one cheap twin dies to the size clash

**Folder:** `twobit10split_454/` · **Read-only deps:** `twobit10_423/` (states and engine `run423.py`/`tb423.py`, run in place with bytecode off), `twobit8_389/` (`splitsieve389.py`, `plant389.py`, the originals of the ports), `twinclash424/` (the method behind the size clash), `harness294/`, `reposync411/`.

**Scripts:**
- `scripts/splitsieve454.py`: 389's sieve with a lifted-copy cap `kmax`. The diff is checked by the verifier.
- `scripts/plant454.py`: weight-10 plants.
- `scripts/sizeclash454.py`.
- `scripts/verify454.py`.

**Raw:**
- `P0_fixi_{1..10}.txt/json`
- `E1_split_all132_k2.txt`, `E1_split_all132_k3.txt`, `E1_ssfix_{i}_k3.txt`, `E1_ssfix_{i}_k4.txt`
- `E2_sizeclash.txt/json`
- `CTRL_plants_w10.json/txt`
- `verify.txt` (11/11), `harness.txt`, `namescan.txt`

## Short version

- **Weight 10 is still OPEN**, but the map is now much sharper.
- **P0 (fixed i = 1…10), COMPUTER-ASSISTED.** The engine closes **i = 5 and i = 10 outright** (i = 0 was already impossible by parity). The other eight leave 2 to 38 relaxed states each, 96 in total.
- **E1, split sieve, class mode (i ≥ 11, 132 states).**
  - **121 of the 132 states have no surviving split with ≤ 3 lifted copies.** Any real solution there must lift at least 4 of its free exponents.
  - Only 11 states keep a cheap repair: 5 with one copy, 2 with two copies, 4 with three copies.
  - The exact digit-2 ghosts themselves are all evicted by distinctness. The control below shows this is load-bearing.
- **E1, split sieve, fixed i.**
  - i = 2, 4 and 6: everything with ≤ 4 lifted copies is dead.
  - i = 3, 7, 8 and 9: only 4-copy splits survive (3, 1, 1 and 1 of them).
  - i = 1: one 1-copy twin survives, the repair of the census ghost (1, 24).
- **E2, size clash, COMPUTER-ASSISTED.** That single fixed-i one-copy twin reduces to 2^j − 3^Y = 16,718,167 with Y ≥ 124,426. It is **dead for every Y < 10³⁰⁰⁰**, by the same 5,756 certified convergents of log₂3 that 424 used.
- **The wall:** splits with ≥ 5 lifted copies overflow the meet-in-the-middle table (more than 6·10⁷ rows) and are counted as alive, as in 389. So is everything not tested.

## P0 — the fixed-i strip below the class depth

Class mode only speaks for i ≥ N = 11, the 2-adic depth at L = 124,416. So I ran 423's engine copy in fixed-i mode, main plus tail, through all 9 levels, for each i = 1…10 (`raw/P0_fixi_*.txt`, 8 s to 4 min each):

| i | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| relaxed survivors | 2 | 4 | 12 | 4 | **0** | 38 | 6 | 28 | 2 | **0** (dies at level 4) |

- **i = 5 and i = 10 are closed** (COMPUTER-ASSISTED, modulo the m ≥ N regime, which 423's census covers for small m).
- The rest are ghost-shaped, just like the class states.

**Tail classes (a₁ ≥ 6) in class mode: not rerun.** 423's attempt reached 13.5 M states at level 2 after 40 minutes. That is hours of work, outside the cap, and stays OPEN.

## E1 — the exact-versus-lifted split sieve at weight 10

### The port

389's sieve already reads the state period from the level list. It also already handles a general exact set E and any number of free slots, so weight 10 drops straight in: L = 124,416 and 8 free slots, which means 256 raw splits and up to 128 distinct ones.

The only change is a cap, `kmax`. Splits with more lifted copies than kmax are logged as *skipped*, never as dead. The verifier checks that this cap is the only change to the engine.

The board at L = 124,416 (S = 9, t mod 1,536, 2-adic mod 2²⁰): 257, 65537, 1459, 2917, 746497, 5038849, 139969, 18433, 1492993. Their t-periods are now tiny (1, 128, 3, 3, 3, 3, 1, 1, 6), because L already holds most of each 3-clock.

### Class mode, all 132 states (`raw/E1_split_all132_k3.txt`; 4 min on 4 cores)

| smallest lifted-copy count with an ALIVE split | states |
|---|---|
| 1 | 5 |
| 2 | 2 |
| 3 | 4 |
| none at ≤ 3 | **121** |

**The 11 cheap survivors by family (a₁, i mod 62208, m):**
- **One copy:** (0, 23, 0), (1, 24, 1), (1, 25, −1), (2, 24, 3), (2, 27, −3). These are the census ghosts (24, 25), (24, 27) and their relatives.
- **Two copies:** (0, 23, 6), (0, 29, −6). These are weight 8's 65-family positions, with one extra repeated pair stacked on top.
- **Three copies:** the same two, plus (2, 13, 15) and (2, 28, −15).

Almost every alive sample is t ≡ 0, the lifted-twin signature: a lift by a multiple of every t-period is invisible to the board. One three-copy split survives with a genuinely nonzero sample, t = (1506, 222, 252).

**Why the board is so weak here (MEASURED, explained).** At L = 31,104 (weight 8), 65537 had t-period 512 and could read t's low bits. At L = 124,416 its period drops to 128 and 18433's drops to 1. The bigger state period has already swallowed the clocks.
- So at weight 10 the sieve kills mostly through **forced lifts**: residues below 5 must lift, and triple repeats must lift twice. It kills much less through reading t.
- To read t again, the board needs primes whose 3-clock carries more 2-power than 124,416 = 2⁹·243, i.e. 2¹⁰ or more.

### Fixed i (`raw/E1_ssfix_*_k4.txt`; |Y| ≤ 4, 90 s in total)

| i | states | alive splits with ≤ 4 copies | cheapest alive |
|---|---|---|---|
| 1 | 2 | 42 | **1 copy** (the twin of the ghost (1, 24)) |
| 2, 4, 6 | 4, 4, 38 | **0** | — (only ≥ 5-copy splits remain, CAP) |
| 3 | 12 | 3 | 4 copies |
| 7, 8, 9 | 6, 28, 2 | 1 each | 4 copies |

So below the class depth, every fixed i except i = 1 now needs **at least 4 lifted copies**, and i = 2, 4, 6 need at least 5.

## E2 — the size clash on the one-copy twin

**Set-up.**
- With i fixed, a one-copy twin is a three-term equation with a fixed right side: (1 + 2^m)·2^i = 3^{a₁}(A + 3^y), which becomes 2^j − 3^Y = D.
- The i = 1 twin keeps 1, 5, 7, 9, 10, 11, 12, 14 exact and lifts one copy of 9.
- That gives D = 3A − 2 = 16,718,167 ≈ 3^15.1, with Y = 1 + y ≥ 124,426.
- At t = 0 it gives 2^24, i.e. 2 + 2^24 is the census ghost with a doubled 9. It is the exact relaxed ghost, which the verifier checks.

**Why it dies.**
- If 2^j − 3^Y = D with |D| tiny next to 3^Y, then |Y·log₂3 − j| < 3|D|/3^Y.
- Best approximation (elementary) says that between consecutive convergent denominators q_k ≤ Y < q_{k+1}, the gap is at least 1/(q_k + q_{k+1}).
- With Y ≥ 124,426, 3^Y beats 3|D|(q_k + q_{k+1}) by more than 10⁵ nats on every interval up to 10³⁰⁰⁰.
- Partial quotients up to 8,228 don't come close to mattering. The 3^Y factor wins by a landslide.

**Verdict:** **no solution for Y < 10³⁰⁰⁰** (COMPUTER-ASSISTED). Past that it is OPEN. The class-mode one-copy twins have i free, which leaves two unknown exponents, so they are not a fixed-D clash. They remain OPEN.

## Controls (`raw/verify.txt`, 11/11)

| control | result |
|---|---|
| port diff vs 389: only docstring, usage and the `kmax` cap | ✓ |
| fixed-i survivor ledger (i = 5, 10 at 0) | ✓ |
| rerun of the ≤ 2-copy sieve on 132 states == archived output | identical ✓ |
| ≤ 3-copy ledger: 121/132 with nothing alive | ✓ |
| **C1 lethal:** with distinctness OFF the all-exact ghost split is ALIVE (with it ON, that split is never generated), so distinctness is what evicts exact ghosts | ✓ |
| **C2 lethal:** 4/4 planted weight-10 identities (9 distinct exponents with 2²⁰ ∣ V, lifting 1, 2, 3 and 4 copies) keep their own split ALIVE | ✓ |
| size clash: 5,756 certified convergents, largest partial quotient 8,228 (matches 424) | ✓ |
| twin algebra and ghost (1, 24) digit check | ✓ |
| `harness294 --selftest` | PASSED |
| namescan | 0 hits |

## Ledger

| claim | tag |
|---|---|
| fixed i = 5 and i = 10 closed (weight 10) | COMPUTER-ASSISTED |
| class mode: 121/132 states need ≥ 4 lifted copies | COMPUTER-ASSISTED |
| fixed i = 2, 4, 6 need ≥ 5 copies; i = 3, 7, 8, 9 need ≥ 4 | COMPUTER-ASSISTED |
| exact digit-2 ghosts all evicted (distinctness) | COMPUTER-ASSISTED (C1 shows it is load-bearing) |
| i = 1 one-copy twin: no solution with Y < 10³⁰⁰⁰ | COMPUTER-ASSISTED |
| ≥ 5-copy splits, class tail a₁ ≥ 6, class one-copy twins, Y ≥ 10³⁰⁰⁰ | OPEN |
| weight 10 closed across ℕ² | OPEN |

## Next shop moves

1. **A deeper board.** Hunt for primes with 2¹⁰ ∣ 3-clock and 2-clock dividing 2⁹·3⁶. That is the only way to read t at L = 124,416, and 389's `psearch` C code is the right tool.
2. **A 5-copy meet-in-the-middle in C.** At about 3.6·10⁹ rows per half it is too big for numpy, but a C sorted-merge on the key could take it.
3. **Pin the class one-copy twins.** Use the 3-adic discrete log to tie i to m, the way 424 pinned the 65 family. That turns them into fixed-D clashes too.
