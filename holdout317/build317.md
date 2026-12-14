# Build 317: The holdout cell [122224, 122225] is still alive at t = 460,050. Its survivors are pinned to a single point ξ\*\*\* known to 50 digits, and B₅ gets its own fresh-birth theorem and record ladder

Folder: `holdout317/`.
- `scripts/shardedtube317.c`: Build 295/307's exact tube engine plus checkpoint/resume and an OpenMP piece loop.
- `scripts/holdout317.py`: the sub-cell sharding driver. It splits one cell's pieces round-robin across worker processes and re-deals them every 20,000 steps.
- `scripts/freshB5.sh`: B₅ fresh cells.
- `scripts/anatomy317.py`: last-survivor interval and trajectory anatomy.
- `scripts/locate317.py`: where in the cell the survivors live.
- All output is in `raw/`.

Loaded from disk: `lockstep307/build307.md` and `raw/k13580_watch.txt`, `tightcone316/build316.md`, and Build 295's B₅ block results (`supermart295/build295.md`).

## The short version

1. **P0.1, disk state: Build 307's 3-million-step run never finished.** The environment restarts killed it. `k13580_watch.txt` ends at t = 300,000 (8,470 pieces, W ≈ 851). No extinction step was ever recorded.
2. **The sharded engine is exact (COMPUTER-ASSISTED).** On k = 463 ([4171, 4172]), the 4-process sharded driver reproduces Build 295/307 bit for bit: extinction at **t = 226,797**, peak 4,986 pieces, and the identical last-survivor endpoints. It ran in 37 s against 128 s serial.
   - **One honest note.** An OpenMP loop over pieces inside one process gave *no* speedup, because the threads fight over memory allocation. Separate processes, one per sub-shard (your idea), gave 3.5×.
3. **[122224, 122225] is alive at t = 460,050 (COMPUTER-ASSISTED, exact). I stopped it there, at the time budget.**
   - The piece count isn't shrinking. It swings between 17,000 and 22,500 (22,537 at the stop), so the cell is still as heavy as ever.
   - **A 10-million-step target is out of reach at this load.** At about 100 steps per second on 4 cores, it would take more than a day.
4. **But the survivors are already pinned (PROVED by monotonicity, plus the exact computation).** Every one of the 22,311 pieces alive at t = 320,050 sits in a window of width < 10⁻⁸⁵ around
   **ξ\*\*\* = 122224.97347769538395863611086105499694769683232892…**
   Survivor sets only shrink as t grows. So whenever this cell dies, its last survivor has exactly these 50 digits.
5. **Correction to the sharding picture.** At t = 50 the cell had fractured into only **2** pieces, not 15–40. By t = 100,050 one of those two had died. *All* of the surviving mass descends from one tiny sub-shard, which is why re-dealing pieces across processes matters more than splitting at t₀.
6. **The fresh-birth theorem works the same way for any critical tube (PROVED).** For B₅, only the unit cells **[5k + 2, 5k + 3]** can set records, a 5× cut. It reproduces Build 295's 5,476 exactly, at the single cell [77, 78] ∋ the B₅ record.
7. **B₅'s frontier, pushed far past 4,096 (COMPUTER-ASSISTED).**
   - (128, 4096] is fully extinct: all 793 cells, record **8,377** at [3692, 3693].
   - (4096, 108253] is swept through cell k = 21,649. Records climb **25,398 → 29,101 → 31,755 → 73,463 → 172,494** (at [68507, 68508]).
   - B₅ grows its own deep holdouts too: [23692, 23693], [30617, 30618] and [74012, 74013] each outlived a 15-minute cap.
8. **The anatomy shows the record survivors don't hug the ghosts (MEASURED).** ξ\*, ξ\*\* and the first 360,051 steps of ξ\*\*\* spread their frac(x_t) uniformly over the eight allowed ninths. Below-the-gap and above-the-gap steps balance within 0.3%. The longest stretch within 1/9 of an integer is 7, 8 and 10 steps, which is just what a fair 2/9 coin gives over that many steps. **Records are made by luck spread over the whole orbit, not by a near-ghost ride.**

---

## P0 (`raw/P0.txt`)

### P0.1 Engine cross-check

| run | extinction | peak | last-survivor endpoints | wall time |
|---|---|---|---|---|
| Build 295/307 engine, serial | 226,797 | 4,986 | — | 128 s (81 s alone) |
| `shardedtube317`, OpenMP 3 threads | 226,797 | 4,986 | **identical to serial (full diff equal)** | 75 s, but no faster than serial when the machine is quiet |
| `holdout317.py`, 4 processes, 20,000-step re-deal | 226,797 | — | **identical** | **37 s** |

The pieces never interact, because each cut acts on one point at a time. So a cell dies at the maximum of its sub-shards' death times, and re-dealing can't change the answer. The driver runs each sub-shard with the unchanged exact engine and merges the survivors' checkpoints.

### P0.2 Fresh-birth pruning for any critical tube (PROVED)

Take a tube frac((p/q)^t·ξ/q) ∉ (a/p, (a+1)/p), with critical ratio p/q. That is B₃,₂ with p = 9, q = 8, a = 4, and B₅ with p = 5, q = 4, a = 2. Suppose every ξ in [c, B] dies by step T, and take ξ ∈ (B, pB/q] with η = qξ/p ∈ (qB/p, B].
- **If η survives step 0**, then x_t(ξ) = (p/q)^t·ξ/q = x_(t+1)(η). This is the cascade, so ξ dies one step before η, by T − 1.
- **η fails step 0** exactly when η/q ∈ (k + a/p, k + (a+1)/p), i.e. **ξ ∈ (pk + a, pk + a + 1)**.

By induction over the blocks B → pB/q → …, a range is dead once every closed unit cell [pk + a, pk + a + 1] inside it is. That is 1/p of the length. ∎

| check | cells | result |
|---|---|---|
| B₅ on (64, 128] (base [4, 64] dead, Build 295) | k = 13…25 | max **5,476** at [77, 78]. This matches Build 295's full-block run exactly. The other cells die by t ≤ 1,060. |
| B₃,₂ | (Build 307) | reproduces 11,876 and 226,797 |

---

## E1. The holdout cell (`raw/E1_k13580_shard.txt`, `raw/E1_locate_t320k.txt`)

| t | pieces alive | notes |
|---|---|---|
| 50 | 2 | the sharding starts from just 2 sub-intervals |
| 100,050 | 6,260 | one of the 2 starting shards is already dead (307 had 6,145 at 100,000) |
| 200,050 | 3,380 | |
| 300,050 | 8,499 | matches 307's 8,470 at 300,000 |
| 320,050 | 22,311 | all survivors within 10⁻⁸⁵ of ξ\*\*\* |
| 360,050 | 20,916 | |
| 400,050 | 17,074 | |
| 440,050 | 17,110 | |
| **460,050** | **22,537** | **stopped here, alive** |

**Verdict on [122224, 122225] (COMPUTER-ASSISTED): it survives at least 460,050 steps.** That is 2.03× the ξ\*\* record. It is still OPEN whether and when it dies.

The frontier statement is unchanged from 307: **every ξ in [6, 262144] except this one cell goes extinct, by step 226,797.** I could not run the next octave (262144, 524288] here, because all four cores went to the holdout.

**Where the mass lives.** Every survivor maps back to the same point to 50 digits, ξ\*\*\* = 122224.97347769538395863611086105499694769683232892…. Its 8/9-preimage is 108644.42…, which sits in the step-0 gap of cell 13,580 (as 307 said), so it is a fresh birth.
- Continued fraction: [122224; 1, 36, 1, 2, 2, 1, 1, 1, 2, 1, 2, 2, 12, 3, 1, 1, 1, 1, 25, …].
- Base 9: .867587856687785087158316027653….

Neither expansion shows any visible structure, and there is no sign of a rational or (9/8)-power resonance in the digits I can see.

---

## E1.2 Anatomy of the record champions (`raw/E1_2_anatomy_xi*.txt`)

I worked from the exact last-survivor intervals. The trajectory uses ξ truncated to 3T + 96 bits, which keeps every frac(x_t) correct to 2⁻⁹⁰.

| | ξ\* | ξ\*\* | ξ\*\*\* (first 360,051 steps) |
|---|---|---|---|
| 40 digits | 670.8230306209713820195255334276623528468 | 4171.538312721420161872916201869507990457 | 122224.9734776953839586361108610549969477 |
| lifetime | 11,876 | 226,797 | ≥ 460,050 |
| interval width at t = 0 | 1.9·10⁻⁶⁰⁹ | 2.5·10⁻¹¹⁶⁰² | 2.2·10⁻¹⁸⁴¹⁸ (piece at 360,050) |
| ninths histogram (gap = bin 4) | 1433 1494 1444 1505 · 1521 1507 1482 1489 | 28451 28447 28078 28518 · 28369 28638 28128 28167 | 45144 45359 44873 44923 · 45015 44286 45323 45127 |
| frac < 0.05 / > 0.95 | 5.39% / 5.42% | 5.56% / 5.49% | 5.55% / 5.51% (uniform: 5.63%) |
| longest run within 1/9 of an integer | 7 | 8 | 10 |
| below : above the gap | 0.980 | 1.002 | 1.003 |
| continued fraction | [670; 1, 4, 1, 1, 1, 6, 3, 2, 4, …] | [4171; 1, 1, 6, 39, 1, 1, 1, 1, 4, …] | [122224; 1, 36, 1, 2, 2, 1, 1, 1, 2, …] |

**Reading.** You asked whether the record survivors spend abnormal stretches hugging 0⁺ or 1⁻, which would be pseudo-ghost rides like L²⁰. They don't.
- Each survivor visits the eight allowed ninths almost exactly uniformly.
- The longest near-integer stretch matches a fair coin with probability 2/9 per step: you'd expect about log(T)/log(4.5) steps, which is 6.2, 8.2 and 8.5 for these lifetimes.
- A record is a long lucky walk spread over the whole circle. That fits Build 314's critical-branching picture: a heavy tail, with no special mechanism behind the records.

---

## E2. B₅'s frontier (`raw/E2_B5_fresh_128_4096.txt`, `raw/E2_B5_fresh_4096_108253_partial.txt`)

| range | cells | status | record lifetime (cell) |
|---|---|---|---|
| [4, 128] | (Build 295) | extinct | 5,476 ([77, 78]) |
| (128, 4096] | 793 | **all extinct** | **8,377** ([3692, 3693]) |
| (4096, 108253] | 20,831 (k = 819…21,649) | extinct except 4 holdouts | 25,398 ([5027, 5028]) → 29,101 ([15677, 15678]) → 31,755 ([22162, 22163]) → 73,463 ([34797, 34798]) → **172,494** ([68507, 68508]) |
| holdouts | [23692, 23693], [30617, 30618], [74012, 74013] each outlived 15 min on a busy CPU; [106747, 106748] was still running when I stopped the sweep | **OPEN** | — |

**Comparison with B₃,₂.**

| map | record lifetimes |
|---|---|
| B₃,₂ | 11,876 (ξ ≈ 671), 226,797 (ξ ≈ 4,172), ≥ 460,050 (ξ ≈ 122,225) |
| B₅ | 5,476 (ξ ≈ 77), 8,377 (ξ ≈ 3,692), 172,494 (ξ ≈ 68,507), plus holdouts beyond |

Both ladders look like the same critical heavy tail. Records arrive rarely and jump by large factors. B₅ starts lower and climbs more slowly per unit of ξ, but it also develops cells that outlast a fixed cap. **Neither map shows a lifetime bound that grows like a fixed power of ξ that you could prove.**

---

## Controls (`raw/P0.txt`)

| control | result |
|---|---|
| Ghost point ξ = 0 (B₃,₂ and B₅) | The degenerate point is never cut. The engine stops loudly when the edge's age passes its exact fixed-point range, so it refuses to run rather than lose exactness. This is the expected infinite survivor. |
| Cell [5, 6] (below the floor of 6) | dies at t = 33 |
| B₅ deep cells | listed above: the engine handles B₅'s critical tube with identical code |
| B₅,₃, B₃, halving wire | No critical two-branch tube to run. B₅,₃'s relay has λρ = 1/109 (subcritical, Build 307), and B₃ and the wire have no expanding branch. |

---

## Verdict

1. **[122224, 122225]: alive at t = 460,050 (COMPUTER-ASSISTED).** Its survivors are pinned to ξ\*\*\* = 122224.97347769538395863611086105499694769683232892… (PROVED by monotonicity). The B₃,₂ real-tube frontier stays at [6, 262144] minus this one cell. Whether this cell dies is still OPEN.
2. **Generalized fresh-birth pruning (PROVED).** For a critical tube with ratio p/q and gap (a/p, (a+1)/p), only the cells [pk + a, pk + a + 1] can set records. For B₅ that means [5k + 2, 5k + 3], and B₅ is now extinct on [4, 4096] (record 8,377), with records to 172,494 below 108,253.
3. **Anatomy (MEASURED).** The record survivors wander uniformly and never ride a ghost. Records come from a heavy tail, not from any structure we can see.

### Audit 269 placement

| Finding | Tag | Bucket |
|---|---|---|
| Sharded engine = exact engine (k = 463 bit for bit) | COMPUTER-ASSISTED | D |
| [122224, 122225] alive ≥ 460,050 | COMPUTER-ASSISTED | D |
| ξ\*\*\* to 50 digits (survivor monotonicity) | PROVED + COMPUTER-ASSISTED | D |
| Generalized fresh-birth theorem [pk + a, pk + a + 1] | PROVED | A |
| B₅ extinct on [4, 4096], record 8,377 | COMPUTER-ASSISTED | D |
| B₅ records to 172,494 in (4096, 108253]; 3–4 holdouts | COMPUTER-ASSISTED / OPEN | D |
| Uniform anatomy of ξ\*, ξ\*\*, ξ\*\*\* | MEASURED | C |
| Infinite relay / an immortal ξ in the tube | OPEN | empty cell |

### Standing benchmarks after Build 317

- B₃,₂ tube: empty on [6, 262144] except [122224, 122225], which is alive at 460,050 with ξ\*\*\* pinned to 50 digits.
- B₃,₂ record ladder: 11,876 → 226,797 → ≥ 460,050.
- B₅ tube: empty on [4, 4096] (8,377); records to 172,494 in (4096, 108253]; holdouts at 23692, 30617 and 74012.
- To resume the holdout, run `holdout317.py SHARD 122224 122225 50 20000 TMAX <dir> 4`. From the start it reaches 460k in about 50 minutes on 4 cores.
