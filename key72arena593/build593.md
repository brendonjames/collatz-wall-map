# Build 593: Key 7.2, the seam referee

**Short version: `key72_arena.py` is up. It imports Key 7.1 read-only and keeps every one of its 222 checks, then adds a seventh layer of 66 checks for Builds 552–592: live big-integer re-derivations where they're cheap, stored-record checks where they're not, a verifier ledger for all 41 builds, and four planted faults it has to catch. Fast mode reports 279/279 in about 1.1 s of CPU (the limit is 3.0 s). Full mode reports 288/288 in about 2.1 s, counting the child processes (the limit is 8.0 s). `--fault-test` catches 4/4. The score doesn't move: strict 5/7, workshop 6/7, and no 6/7 claim. Everything 552–592 added is either a finite certificate or a closed form, not the all-K law Lock 5a or Lock 5b needs.**

Verifier: `raw/verify.txt` (0 FAIL). Referee outputs: `raw/arena_fast.txt`, `raw/arena_full.txt`, `raw/fault_test.txt`.

Folder: `key72arena593/`. Read-only deps: `milestone551/` (Key 7.1, and through it Keys 7.0, 6.1, 6.0 and 5.0), the build folders 552..592, `reposync411/`, `harness294/`. The referee writes nothing at all (stdout only). No C.

## How it's put together

Same pattern as every Key since 6.1: nothing gets copied. Bytecode writing goes off first, then `milestone551/scripts/key71_arena.py` is imported, and its layer functions are called in order: base, calendar, ladder, verifiers, flags, lethals, score. Key 7.1's own time check is re-issued against Key 7.1's own clock, so all 216 of its fast-mode checks come through with their original tags (`K71:`). In `--full` mode, Key 7.1's six full-mode checks (the harness, the four name scans of milestone551's markdown, the .pyc scan) run too, which makes 222.

Layer 7 (`K72-*`):

| group | what it checks | live or stored |
|---|---|---|
| K72-TAU | The τ_89 witness word (coin rule, weight 55, octal input free-runs 89 steps). 591's full (89, 54) exhaustion line. Certified τ_89 = 55, floor 55. | witness live, rest stored |
| K72-MOM | The 590 table, rebuilt from (1, 0) with the 2×2 step, all 11 rows (S, C, Z). The order-2 recurrence. The closed form with √79, checked exactly as pairs (p, q) = p + q√79. The fourth-moment regression 3^(k−1)·6^(k−1). | live |
| K72-UNIT | All five unit witnesses re-summed to 2^n (n = 71, 73..76). The REFUTED lines for n = 71 (twice) and n = 73. | live + stored |
| K72-COV | 587's coverage fraction as an exact rational. 589's EXACT cone-68 line. The 11 cycle slices, each with 0 primitive cycles. | live + stored |
| K72-V-552..592 | Each build's `raw/verify.txt`: the last line shows 0 FAIL, and no FAIL line appears anywhere. | stored |
| K72-F | 592's auditor output shows 0 FAIL. 586, 588 and 590 tag their leftovers OPEN. | stored |
| K72-L1..L4 | The four planted faults (below), run in place. | live |
| K72-SCORE, K72-TIME | Score row, CPU budget. | live |

## The four planted faults (`--fault-test`)

Each fault feeds a mutated input to the same pure check function the arena uses. A fault counts as caught when that check returns False.

1. **τ witness:** one digit of the 89-digit word is flipped to its other coin (t → t − 4). The word fails at weight 55 and at weight 54.
2. **Moment table:** a_11 + 1. The 2×2 step from (1, 0) no longer reproduces the row.
3. **Closed form:** 8 in place of 7 in (7 + √79). The identity in Q(√79) fails at k = 1 already.
4. **Records:** one unit-witness term 2^8 becomes 2^9, so the sum misses 2^71. And one PASS line in 591's `verify.txt` is turned into FAIL, which the ledger rejects.

The 593 verifier adds a fifth, independent mutation of its own: b_7 + 3 in a copy of the 590 table, fed to the referee's `moments_ok`.

## Scoreboard

| key | locks 1–4 | 5a | 5b | 6 | strict | workshop |
|---|---|---|---|---|---|---|
| 7.0 | 4/4 | 1/2 | 1/2 | 1 | 5/7 | 6/7 |
| 7.1 | 4/4 | 1/2 | 1/2 | 1 | 5/7 | 6/7 |
| **7.2** | 4/4 | 1/2 | 1/2 | 1 | **5/7** | **6/7** |

Why it doesn't move: τ_89 = 55 is a finite rung. The moment closed form is exact for every k, but it's a moment identity, not the uniform shell law Lock 5b needs. And the dips are finite certificates. Controls C1–C4 are untouched and fire in the verifier tail.

## Honest tag table

| claim | status |
|---|---|
| 222 Key 7.1 checks kept intact | COMPUTER-ASSISTED (referee run) |
| 66 new layer-7 checks pass | COMPUTER-ASSISTED |
| 4/4 planted faults caught | COMPUTER-ASSISTED |
| score strict 5/7, workshop 6/7 | unchanged; no 6/7 claim |
