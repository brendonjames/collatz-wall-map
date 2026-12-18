# Build 521: Key 7.0. The referee runs 193 checks in about 0.7 s of CPU time (197 with `--full`), all passing. The score holds at strict 5/7, workshop 6/7. Seven builds' worth of new theorems and certificates are now in one place, and both open sentences got sharper

Folder: `key7arena521/` (`scripts/`, `raw/`, `KEY7_SPEC.md`, this file).

**Read-only deps used:** `key61arena513/` (imported as layers 1–4; it imports `key6milestone500/` and Key 5.0's arena in turn), `injectionbound514/`, `cubecomplexity515/`, `tau86close_516/`, `calendarproof517/`, `fueltransfer518/`, `relaysweep519/`, `mitm3way520/` (their raw files and verifiers), `freecap8_478/` (the m ≤ 82 certificates and incumbents), `reposync411/`, `harness294/`. Nothing outside `key7arena521/` was written. Python ran as `python3 -I -B` with bytecode writing off before any import.

| file | what it does |
|---|---|
| `KEY7_SPEC.md` | The spec sheet. Every Lock 5a / 5b part with its tag and the arena checks that back it. |
| `scripts/key7_arena.py` | The referee: `--verify` (193 checks) and `--verify --full` (197). It writes nothing. |
| `scripts/verify521.py` | Runs the referee in both modes and writes `raw/verify.txt`, `raw/key7_fast.txt`, `raw/key7_full.txt`. |

---

## What the arena does

Picture Key 6.1's arena as a sealed box. Key 7.0 doesn't open it. It calls the box's own layer functions (Key 6.0's layers 1–3, then Key 6.1's layer 4, lethals and flags) and collects their 148 results. Then it bolts a fifth layer onto the outside:

- **15 Lock 5a checks.** The live ones redo the arithmetic:
  - the three-place product is exactly 1 for M < 80;
  - exactly 2^m starts below 8^m free-run m steps, for m ≤ 5;
  - v₂(e₇ − e₃) = 2 on the whole 36-relay grid, from integrality alone;
  - D_t/8^t ≡ 4 mod 8 on six relays;
  - the general carry identity, walked forward on three non-B₃,₂ relays;
  - the letter-swap conjugacy, step by step on 1,000 starts;
  - m₆₃ and m₆₄ walked forward 63 and 64 steps in exact integers;
  - the slope recomputed over K = 20..64;
  - the over-delivery bound re-proved on every stored rung, plus its one-line lemma on 400 random starts.
- **14 Lock 5b checks.** The live ones:
  - the coin-3 floor polynomial;
  - the m = 85, 86 witnesses walked through the digit tree;
  - a brute-force τ_m* for m ≤ 12;
  - the period theorem and halving lemma recomputed at j = 2 from the kernel definition;
  - fuel dropping by exactly one per step on 7,500 starts, and the ghost's infinite fuel.
- **7 verifier checks**: the last line of each `raw/verify.txt` for 514–520.
- **7 lethal mutations.**
  - B32P's τ_m* freezes at 3.
  - A one-bit flip kills the m = 86 witness.
  - The over-delivery *equality* is false at K = 12 and 36, so only the inequality is claimed.
  - Relay (5, 5) isn't even integer-preserving.
  - The ghost's node-wise growth beats every honest value.
  - m₆₄ − 4 fails before 64 steps while m₆₄ + 2^191 doesn't.
  - B32P's N = −9 kills the compression lemma.
- **Score and time.** The score row is asserted equal to Key 6.1's. The whole run must stay under 1.5 s of CPU.

So that's 148 + 45 = 193. `--full` adds the harness selftest, name scans of both md files, and a `.pyc` scan of the three arena folders.

## One correction found while wiring it

518's claims table says the fuel-state bound sits "within 0.03" of the run-length state. On the stored rationals, the widest gap is **0.042**, at (B₃,₂, ρ = 4/7, k = 8, H = 18). There the fuel state is *looser*, not tighter. 518's own verifier only asserted the direction that matters: fuel never beats run by more than 0.02. So the conclusion (no separation) stands. The arena checks the correct form, and the spec sheet states the 0.042. 518 itself is archived and wasn't touched.

## The score, honestly

| Key | strict | workshop | what moved |
|---|---|---|---|
| 6.1 | 5/7 | 6/7 | all-s floor, anti-shadow, drain recursion |
| **7.0** | **5/7** | **6/7** | period theorem, slack-factor theorem, over-delivery bound, relay-universal invariants; τ_m* to 86, ladder to 64 |

Nothing moves on the seven-lock scale, because no build proved an all-K or all-d sentence:
- **Lock 5a's open sentence:** slope 2 for every K (the hull lemma in Key 6.1's form). 519 showed it's the *same* sentence on every relay, and 515 showed that structured words give it no purchase.
- **Lock 5b's open sentence:** a depth-uniform injection bound. 514, 517 and 518 each reduced it to one landing statement mod a small power of 2:
  - cell imbalance < 0.0754 (514);
  - a coin-level calendar sum of exactly 0 for every j ≥ 2, equivalently a mod-4 sibling collision rate of exactly 1/4 (517);
  - a bounded fuel gauge (518).

  All three are measured true on B₃,₂ and false on the ghost, and none is proved for every depth.

Read loosely: the bench keeps finding that both half-locks are the same question asked three ways, "does the relay spread its mass evenly over a few low bits, forever?". The records answer "yes, like a fair coin" every time we look, and that's exactly the property nobody can prove.

## Claims

| claim | tag |
|---|---|
| Key 7.0 arena 193/193 (`--full` 197/197), CPU < 1.5 s | COMPUTER-ASSISTED |
| Every sentence in `KEY7_SPEC.md` is backed by at least one arena check (tags in the spec) | — (bookkeeping) |
| 518's "within 0.03" should read "never better by > 0.02; widest gap 0.042" | COMPUTER-ASSISTED (stored rationals) |
| Key 7.0 scores strict 5/7, workshop 6/7 | PROVED (by the score rule) |
| Slope 2 for all K; uniform injection bound | OPEN |
