# Build 526: the ×17 lenses read t, but they can't close weight 10. Lifted twins are invisible to *every* lens, and four lifted copies give the new lenses too much room. The C join reaches 5 copies and kills two more fixed-i states outright

Folder: `twobit17lift_526/` (`scripts/`, `raw/`, this file).

**Read-only deps used:**
- `twobit10split_454/`: the split sieve, its fixed-i ledgers, its plant recipe and its state files.
- `twobit10board_485/`: the ×17 primes.
- `twobit10_423/`: the state file the plants sit on.
- `reposync411/` and `harness294/`.

`twobit8inhom_455/` and `twobit8_389/` were listed. I read them but didn't need them. Nothing outside this folder was written, and the compiled join lives in `/tmp`.

| file | what it does |
|---|---|
| `scripts/mitm526.c` | The C meet-in-the-middle for one lifted split. Side A (k/2 slots) is sorted, with a directory on its top bits. Side B is streamed over threads. Verify primes are checked on every key match. It stops at the first full hit. |
| `scripts/ss526.py` | 454's split sieve with only `run_split` swapped for the C join. It reads `splitsieve454.py` as text, drops its last `main()` line and runs it in a private namespace, so 454's state machine, globals, board and targets are its own code. The C join lifts the copy reach from ≤ 4 (454's numpy table cap) to **≤ 5**. |
| `scripts/reg526.sh` | Reruns all eight 454 fixed-i ledgers (≤ 4 copies) and diffs the verdicts. |
| `scripts/plant526.py` | 4- and 5-copy planted identities, built with 454's own plant recipe. |
| `scripts/e2_526.py` | The ×17 lens experiments (twins, 4-copy witnesses, counting). |
| `scripts/verify526.py` | Writes `raw/verify.txt`. |

**Raw files:**
- `REG_summary.txt` and `REG_fix{i}_k4.txt`
- `CTRL_plants526.json/.txt`
- `E1_w10_fix2_k5.txt` and `E1_w10_fix4_k5.txt`
- `E2_x17.txt/.json`
- `verify.txt`, `harness.txt` and `namescan.txt`

---

## The setting, in shop terms

Weight 10 lives on a state machine with period L = 124,416. A real solution has some free exponents sitting at their state residues ("exact") and some sitting a whole number of periods above ("lifted", y = r + L·t). The sieve guesses which slots are lifted, a **split**, and then asks the board of primes whether any choice of the lifts t could make the equation hold.

The trouble 454 and 485 found is that L has already eaten most of every board prime's 3-clock. So the board sees t only mod 1,536, through tiny windows: periods 1, 3, 6 and 128. 485 showed that the only primes below 10¹² that see more of t need the global 2-clock lifted by 17 (or 5, or 85).

## P0: the ×17 board (COMPUTER-ASSISTED)

| lens | 2-clock | 3-clock | t-period at L = 124,416 | new lifts per slot over t mod 1536 |
|---|---|---|---|---|
| 26113 | 13,056 = 2⁸·3·17 | 4,352 | **17** | 17 |
| 350318593 | 39,168 = 2⁸·3²·17 | 4,491,264 | **2,924** | 731 |
| 2439069697 | 39,168 | 406,511,616 | **264,656** | 16,541 |

Every 2-clock divides 2⁹·3⁶·17. So bolting these on means carrying m (and, in class mode, i) mod 17 on top of 454's global enumeration, and carrying each lifted t mod lcm(1536, period). That's the "m mod 17 lifted board". The orders are rechecked independently in the verifier.

## E1: the C join (COMPUTER-ASSISTED)

**Regression.** All eight of 454's fixed-i ledgers, i = 1, 2, 3, 4, 6, 7, 8 and 9 at ≤ 4 copies, come out **verdict-for-verdict identical** (`raw/REG_summary.txt`, 8/8). The only difference is the sample t printed after "e.g.": when two slots carry the same residue, the C join may meet the swapped tuple first.

**Lethal controls (`raw/CTRL_plants526.txt`).** I built four genuine weight-10 identities with 454's recipe: 9 distinct exponents and 2²⁰ ∣ V, lifting 4, 4, 5 and 5 copies, on 423's states 0 and 4. **4/4 keep their own split ALIVE** on the C join. The two 5-copy plants are the first 5-copy splits this sieve has ever been able to test.

**The 5-copy push, fixed i = 2 and i = 4.** These are 454's two smallest "only ≥ 5 copies left" strips: everything at ≤ 4 copies was already dead there. The run used a 7-minute deadline per strip. Splits not started by the deadline are logged CAP and counted alive, never dead. Each 5-copy split costs 1536 × 1536² ≈ 3.6·10⁹ probes per global choice, a few seconds each.

| strip | state (m class, exact set) | result |
|---|---|---|
| i = 2 | (124437 mod 373248, E = {4}), 8 free slots | **all 10 five-copy splits DEAD**, so every split with ≤ 5 lifted copies is dead (440 s) |
| i = 4 | (124437 mod 373248, E = {1, 4}), 7 free slots | **all 6 five-copy splits DEAD**, so every split with ≤ 5 copies is dead (307 s) |
| i = 4 | (248853 mod 373248, E = {1}) | 2 of 4 five-copy splits DEAD; 2 hit the deadline (CAP) |
| i = 2 (3 states), i = 4 (2 states) | — | not reached (CAP lines in the ledger) |

**So (COMPUTER-ASSISTED):** two of the four i = 2 states, and one of the four i = 4 states, now need **at least six lifted copies**. That's one more rung than 454 could reach. The ledgers list each state's splits by copy count.

## E2: what the ×17 lenses can and can't do

### 1. Lifted twins are invisible to every lens (PROVED, checked 5/5)

454's five cheap class-mode survivors (one lifted copy) all carry the sample t = 0. That's the lifted-twin signature. Here's the clean reason no lens will ever touch them:

> Take the exact relaxed ghost. It's a real integer identity (1 + 2^m)·2^i = 3^{a₁}(A + 3^y), with a doubled exponent. Lift the doubled exponent by L·t, where t is a multiple of the lens' t-period. Keep m and i fixed mod the lens' 2-clock. Then *every* term is unchanged mod p. An identity of integers holds mod every prime, so the twin passes every lens that exists, with any clocks.

The script rebuilds each ghost's exact integers from its state: (m, i) = (0, 23), (1, 24), (1, 24), (3, 24), (3, 24). It checks the integer identity, then checks it at all three ×17 lenses with t = 1536·17·period. **5/5 exact, 5/5 blind.**

So lens lifting, by 5, by 17 or by anything else, can never close the twins. **Only the size side can,** the way 454 killed the fixed-i twin with the 2^j − 3^Y clash. That's a real map correction: the ×17 plan was aimed at the wrong target for the cheap survivors.

### 2. Four lifted copies swamp the new lenses (COMPUTER-ASSISTED)

454 left 26 four-copy ALIVE witnesses in its fixed-i ledgers: 20 at i = 1 (all t = 0 twins of the ghost), 3 at i = 3, and one each at i = 7, 8 and 9. For each witness I extended it to the ×17 board, with every t_j → t_j + 1536·u_j and m → m + MODm·w (w mod 17), and counted extensions that pass:

| lens | expected per witness (17·n⁴/p) | found |
|---|---|---|
| 26113 (n = 17, full enumeration) | 54 | **26/26 extend** (37–97 each) |
| 350318593 (n = 731, meet in the middle) | 13,857 | **26/26 extend** (13,480–14,043) |
| 26113 and 350318593 jointly | 0.5 | **24/26 extend**; the i = 3 witness (6, 6, 6, 7) and the i = 7 witness have 0 |
| 2439069697 (n = 16,541, randomized search plus exact recheck) | 5·10⁸ | **26/26 extend** (found within 7·10³ to 8·10⁵ trials) |

Every hit is rechecked with plain modular powers. The counts sit right on the "honest random filter" estimate, so the lenses behave like independent dice. The two joint zeros fit an expected 0.5. They don't kill those splits, though: they only kill that one witness, and the split's other old-board solutions weren't enumerated.

### 3. The counting that settles it (HEURISTIC)

Expected extensions of one old-board witness with k lifted slots, all three ×17 lenses together (711,263 joint lifts per slot, 17 m-lifts):

| k | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| expected | 5·10⁻¹⁶ | 4·10⁻¹⁰ | 3·10⁻⁴ | **195** | 1.4·10⁸ |

So the ×17 board would be a guillotine for ≤ 3 lifted copies. But the sieve has already killed those, and the cheap ones left are twins, which no lens sees. At 4 or more copies the lifts have too many places to hide. **The ×17 lift is the wrong lever for weight 10.** The levers that still bite are:
- more lifted copies in the C join, as with the 5-copy deaths above;
- size clashes for the twins.

**Weight 8 (fixed i = 6, 7, 8) under ×17: not run.** At L = 31,104 the t-periods are bigger (34, 11,696 and 1,058,624), which makes the counting at 4 copies *worse* for the lenses, not better. This is logged as HEURISTIC; no explicit run was done.

## Status ledger

| claim | tag |
|---|---|
| ×17 board: orders and t-periods 17, 2,924, 264,656 | COMPUTER-ASSISTED |
| C join reproduces 454's 8 fixed-i ledgers (≤ 4 copies) verdict-for-verdict | COMPUTER-ASSISTED |
| 4/4 planted 4- and 5-copy identities ALIVE | COMPUTER-ASSISTED |
| i = 2 state (124437, {4}) and i = 4 state (124437, {1, 4}): every split with ≤ 5 lifted copies dead | COMPUTER-ASSISTED |
| i = 4 state (248853, {1}): 2 of 4 five-copy splits dead | COMPUTER-ASSISTED (partial, cap) |
| **Lifted twins of exact ghosts pass every lens, of any clock** | **PROVED** (5/5 rebuilt and checked) |
| All 26 four-copy witnesses extend through each ×17 lens; 24/26 through 26113 and 350318593 jointly | COMPUTER-ASSISTED |
| ×17 board cannot cut ≥ 4-copy splits (≈ 195 expected extensions per witness) | HEURISTIC |
| Weight 8 fixed i = 6, 7, 8 under ×17; remaining 5-copy states; ≥ 6 copies | OPEN |
| Weight 10 closed | OPEN |
