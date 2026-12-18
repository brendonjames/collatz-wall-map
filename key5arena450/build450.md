# Build 450: Key 5.0. Seven locks, a 55-check referee that runs in under a second of CPU, and the first lock that's fully proved since the four base controls: the sign-quadrant law. Strict score 5/7, workshop 6/7

Folder: `key5arena450/` (`scripts/`, `raw/`, `KEY5_SPEC.md`, this file).

**Read-only deps used:** `key4synthesis419/` (its referee is imported read-only and its 31 lock checks run live inside the new one), `masssplit445/`, `ballcov446/`, `freecarry447/`, `signalign448/`, `carrydebt449/`, `digitsupply417/`, `reposync411/`, `harness294/`. Nothing outside `key5arena450/` was written. The Key 4.0 referee writes nothing when imported. I checked the timestamps of its raw folder before and after.

| file | what it does |
|---|---|
| `KEY5_SPEC.md` | The spec sheet: machines, the seven locks, one paragraph per open lock, scoreboard, the two open sentences. |
| `scripts/key5_arena.py --verify [--full]` | The referee. Writes nothing (stdout only). |
| `scripts/verify450.py` | Runs `--full` and writes `raw/verify.txt`. |

---

## The short version

1. **55/55 checks pass** (58/58 with `--full`, which adds the harness and the name scans of the two reports). There are 31 live Key 4.0 lock checks, 6 for Lock 5a, 10 for 5b, 6 for Lock 6, plus the scoreboard and the timing bar. That beats the queue's target of ≥ 42.
2. **Live where it's cheap, stored where it isn't.** Live examples: the 2-adic limit of every periodic word p ≤ 6, m₄₄ and m₄₃ re-run in big integers, the 445 telescoping identity on a horizon-6 tree in exact Fractions, the m = 78 witness of 449 relayed 78 steps, the hull law on 30 relays, and the sandwich and the shift conjugacy. Stored: the 445 block floors, the 446 calendar and fluctuation bars, the 448 sweep, and the 449 certification log.
3. **Timing.** 0.74 s of CPU, 1.4 s wall. The gap is network-mount reads. One honest note: Key 4.0's own bar A37 is a *wall-clock* "< 2 s" check, and on this mount it reads 2.78 s and fails. The math is untouched, but I replaced it with a CPU-time bar (L-TIME) in Key 5.0 and say so in the output.
4. **The scoreboard.**

   | Key | 1–4 | 5a | 5b | 6 | strict | workshop |
   |---|---|---|---|---|---|---|
   | 4.0 | 4/4 | ½ | ½ | ½ | 4/7 | 5.5/7 |
   | **5.0** | 4/4 | ½ | ½ | **1** | **5/7** | **6/7** |

   Lock 6 is a full point because the periodic separation is a theorem on both sides of the sign line: no positive periodic orbit on (++), and a forced positive ghost otherwise. The 30/30 sweep is extra evidence, not the proof.

5. **Where 5a and 5b now stand.** 5a moved more than the score shows. The only escape left is an aperiodic, infinitely-switching free run. Periodic, eventually periodic and bounded-switch runs are all dead by proof. 5b got a usable certificate (N_eff(28) ≥ 21,199) and a cleaner wall (ancestor-pair cancellation, stated in balls, not cells), but no all-depth statement.

## Verifier (`raw/verify.txt`)

The full arena output. The last line reads `KEY 5.0 ARENA: 58/58 passed`.

## Status ledger

| Statement | Tag |
|---|---|
| Key 5.0 Locks 1–4 cleared (live) | PROVED |
| Lock 5a: periodic and bounded-switch eternal free runs impossible; ladder to K = 44 | PROVED + COMPUTER-ASSISTED |
| Lock 5b: block floor 21,199; calendar period 8^j with zero sum; τ_m\* certified to 78 | COMPUTER-ASSISTED |
| Lock 6: sign-quadrant periodic separation | **PROVED** |
| Key 5.0 strict 5/7, workshop 6/7 | scoring convention (as in 419) |
| The two open sentences | OPEN |

## What I'd weld next

The cleanest next move on 5a is a counting proof of the geometric(½) run law. Each switch refunds about one bit, so a K-step free run costs about 2K bits, which would make m_K ≥ 2^((2 − ε)K) a theorem and close 5a outright.
