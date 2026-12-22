# LOOTBOX 551: what Builds 544–551 dropped on the bench

Eight heavyweight builds, two pages. Every line is tagged, and every number is in its build's own report. The wall is still standing. But five doors that were OPEN at 543 are now shut, and two of them are shut for every j or every h, not just inside a box.

## BOX 1: NEW PROVED THEOREMS AND CLOSURES (544–550)

- **The zero-sum calendar holds for every j ≥ 2.** Move the cell and the phase together, Φ_β(u, h) = (u − c₀·2^β, h + 2^β). Sibling 0 stands still, and sibling 1 moves by 2^(β+2). At β = 3j − 1 that gives D^(2) + D^(2)∘Φ = 2D^(1); at β = 3j − 2 it gives D^(1) + D^(1)∘Φ = 0, pair by pair. j = 1 is the lone exception, because both shifts are too small to keep h ≡ 1 mod 8 (544, PROVED).
- **Rung 3a: 0.8927645 per trit, for 100% of primitive h.** Adding s·3^r to a window point just rides down the tree and surfaces as an integer shift at the bottom. That closes the last lattice sliver at 0.909686·λ₊^(d+1) (545, PROVED + C-A).
- **The dip at n = 70 is real.** Nine {2,3}-units can't make 2^69 − 1 (45.2 billion nodes). So w_min(2^69) = 11 > 10 = w_min(2^70). w_min = 10 exactly at n = 65–68, 70 and 72 (547, C-A).
- **Seven-bit weight 3, a = 0: exactly 18 values across ℕ⁹.** All 640 distinct states that slipped past the cheap locks were shadows of four exact small identities, and all of them died to the deep-2 primes (550, PROVED + C-A).
- **Seven-bit weight 3, stage A is empty.** 241 takes 536,887,296 cells down to one state, and 7 kills it (550, C-A).
- **Three-bit weight 4, stage A, is dead at K = 16.** All 64 chunks of the three-lens join leave 1,944 survivors, and every one dies to the 480 wheel (548, C-A).
- **The exact free-run ladder reaches K = 72**, with m₇₃ > 2^148 (544, C-A).

## BOX 2: KEY 7.0 → KEY 7.1 SEAM SCOREBOARD

| Key | strict | workshop | referee | what moved |
|---|---|---|---|---|
| 7.0 | 5/7 | 6/7 | 193 (197 full) | period, slack factor, over-delivery; τ\* to 86; ladder to 64 |
| **7.1** | **5/7** | **6/7** | **216 (222 full)** | calendar zero sum for every j ≥ 2; ladder to 72; the 544–550 records |

The score doesn't move. The calendar theorem is a full-j sentence, but it's a sentence *inside* Lock 5b: the zero sum is one of 5b's three costumes, and 5b also needs the shell law to hold uniformly in depth. Lock 5a still needs slope 2 for every K. The ladder to 72 (slope 1.988·K) is more evidence, not a proof.

## BOX 3: UPDATED #406 AND {2,3}-UNIT BENCHMARKS

| benchmark | at 543 | now | tag |
|---|---|---|---|
| weight 54 | 1,450 / 30,465 cells (522) | **2,550 / 30,465** (549) | C-A, partial |
| off-ray co-weight | D − 47 at one cell (522) | the 47 survives L = 108, 60, 90 (549) | OPEN |
| co-weight 12 hot leaves | priced (524) | root of (3, [3]) > 1.6 h (546) | OPEN |
| three-bit weight 4, K = 16 | 7 / 64 chunks (527) | **64 / 64, stage A dead** (548) | C-A |
| seven-bit weight 3 | census 57; stage A OPEN (528) | **stage A empty; a = 0 closed at 18** (550) | PROVED + C-A |
| w_min exact | n ≤ 64 (490) | **n ≤ 70, and n = 72** (547) | C-A |
| w_min(2^71) | — | ≤ 11; nine units OPEN, 56 first terms banked (547) | C-A / OPEN |
| Rung 3a rate | 0.897791 (339) | **0.8927645** (545) | PROVED + C-A |

## BOX 4: SURPRISES AND PLOT TWISTS

- **The re-checker caught a real bug.** 520's prefetch ring read the slot it had just written, so at K = 36 it returned 140 corners instead of 271 and the wrong minimum. It didn't touch any archived rung, but K = 63–64 are only certified now, by the fixed engine (544).
- **241 wasn't the only free tooth.** 7, 11, 13, 31 and 61 have both clocks dividing the stage-A clocks, and the sieve never used them. 7 alone killed the one state that got past 241 (550).
- **The ghosts are shadows of real identities.** Every a = 0 survivor reads, with its free bits at their residues, as an exact identity. Two families split a bit in two (2¹⁹ = 2¹⁸ + 2¹⁸). The other two are census solutions with their top bit lifted by 480. The locks can't see them because the trit agrees to 2¹⁷ (550).
- **The lone 47 is stubborn.** L = 108 leaves 14 residues at 47, and L = 60 and L = 90 don't move it. It might be structural (549, HEURISTIC).
- **One bit lower is at least 17× hotter.** The (3, [3]) root ran 1.6 hours without finishing, against 335 s for (4, [4]) (546, MEASURED).
- **The disk partitioner was aimed at the wrong cost.** In a K = 16 chunk the pair walks are a few percent of the work; the 2.95·10¹⁰ probes are the job (548, MEASURED).

## BOX 5: THE GATE, AND THE TOP 3 FRONTIER TARGETS

**Gate.** `clean_gate551.py` ran every verifier 416–550 plus Key 7.1 and the atlas checker on a scratch copy inside a private mount namespace: **3,509/3,509 live checks** across 146 suites, in 1,650 s. The real tree was hashed before and after: 0 bytes and 0 timestamps changed, 0 new .pyc, and all four fault injections were caught. The record is `milestone551/raw/gate551/`. Nothing was committed or pushed.

**Targets.**

1. **Seven-bit weight 3, stage B onward (a ≥ 1).** Weld 7, 11, 13, 31 and 61 into the sieve first. They're free, and one of them already did a stage's last kill.
2. **Weight 54 for every n.** 27,915 parent cells are left, at about 3 s each on a shared box. That's roughly a day of one quiet box, or a few hours with the early exit on four free cores.
3. **The third dip, w_min(2^71) = 11.** The nine-unit run is resumable from its 56 banked first terms. At n = 69 it took 137 first terms and 26 minutes.
