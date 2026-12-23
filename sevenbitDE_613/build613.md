# Build 613: the census by stage, and the first 15 stage-D slices

**Short version.**

- **Census by stage (COMPUTER-ASSISTED, bounded).** I enumerated every right side 3^a + 3^b + 3^c with a ≤ b ≤ c ≤ 1000, which is 167,668,501 triples, and kept the ones with binary weight exactly 7. There are **exactly 57**, the same 57 that 528 found from the bit side up to k ≤ 220, and none of them has c > 14. Then I sorted the 39 with a ≥ 1 by how many of their six non-unit bits sit at 18 or above:

  | stage | free bits ≥ 18 | a ≥ 1 solutions |
  |---|---|---|
  | A | 6 | 0 |
  | B | 5 | 0 |
  | C | 4 | 0 |
  | D | 3 | 0 |
  | E | 2 | **3** |
  | F | 1 | **11** |
  | box (all bits ≤ 17) | 0 | 25 |

  So the brief's warning is right. Stages E and F are **not** empty. Any sieve for E and F has to find those 14 and must not kill them. The biggest one is 4,785,165 = 3² + 3⁷ + 3¹⁴, whose bits are {0, 2, 3, 10, 16, 19, 22}: two bits at 18 or above, so it lives in stage E.
- **Stage D: 15 of 680 slices dead** (COMPUTER-ASSISTED): (f, g, h) = (1, 2, 3) … (1, 2, 17). I used the same sieve with three free bits. Nothing gets past 241 in any of them.
- **The dedicated low-dimension sieve the brief asked for is NOT built.** Running the general engine with fewer free bits is cheaper (about 1.6 minutes per stage-D slice versus 5 for stage C). That still puts stage D at about 18 hours on two threads (MEASURED rate, extrapolated). Stage E (2,380 slices) and F (6,188) only make sense with a purpose-built engine. **Stages D (665 slices), E and F stay OPEN.**

No 6/7 claim. Verifier: `raw/verify.txt` (0 FAIL).

Folder: `sevenbitDE_613/`. Read-only deps:
- `sevenbitC1_611/` (driver it adapts)
- `sevenbitw3_581/` (sieve)
- `sevenbitw3_528/` (bit-side census)
- `reposync411/`, `harness294/`

C ran only in `/tmp/b613_w` and `/tmp/b613_verify`, both deleted before the gate. Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`. Nothing was committed.

| file | what it does |
|---|---|
| `scripts/trits613.py` | Trit-side census: every a ≤ b ≤ c ≤ CMAX, weight-7 test, stage label. |
| `scripts/stageD613.py` | 611's stage-C driver with three fixed bits (680 slices) and three free bits. |
| `scripts/sieve613.c` | Byte copy of 581's sieve. |
| `scripts/verify613.py` | Verifier. |
| `raw/E1_trits_c1000.json`, `.txt` | The census: all 57 with N, bits and stage. |
| `raw/stageD.jsonl`, `raw/E2_stageD_log.txt` | The 15 stage-D slices. The run was stopped during slice 15, and that slice isn't counted. |
| `raw/A.json` | Summary. |

## Why the two censuses fit together

528's census bounds the **bits**: every septuple with k ≤ 220. This one bounds the **trits**: c ≤ 1000, which reaches bit length about 1,585. They're different slices of the infinite box, and they agree on the same 57. Neither one proves there's nothing bigger. That's the job of stages A to F, which handle unbounded exponents with clocks and locks. What the trit census does give is the answer key for E and F: whatever engine closes them has to return these 14 genuine solutions with a ≥ 1, and only these.

## Stage D pins (PROVED; rebuilt by brute force mod 24 on all 680 slices in the verifier)

These are the same two pins as stage C, with one more fixed bit:
- **mod 8:** o₃ ≡ (E − 3)/2 mod 4, with E = 1 + 2^f + 2^g + 2^h;
- **mod 3:** the odd count among all six non-unit bits is 2 or 5.

In the f = 1, g = 2 row, E ≡ 7 mod 8. So o₃ = 2: two odd trits, and the cells are odd pairs (CP = 1). The MASK alternates between 9 (free odd count 0 or 3) and 2 (exactly 1) with the parity of h.

## Honest tag table

| claim | status |
|---|---|
| 57 solutions with c ≤ 1000, by stage as above | COMPUTER-ASSISTED (bounded census) |
| stage D slices 0 to 14 have no a ≥ 1 solution | COMPUTER-ASSISTED |
| stage D slices 15 to 679, stages E and F | OPEN |
| dedicated low-dimension sieve | not built (OPEN) |
| seven-bit weight 3 closed across all exponents | OPEN |
