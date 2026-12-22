"""Build 551: the text of MASTER_BRIEF_278_551.md's new note and section 13.  Verifier tallies and the 548 outcome are read live."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.abspath(os.path.join(HERE, '..')); ARCH = os.path.abspath(os.path.join(B, '..'))
def A(*a):
    p = os.path.join(ARCH, *a)
    return p if os.path.exists(p) else os.path.join('/mnt/project-files', *a)
FOLD = {544: 'calendarzero544', 545: 'rung3aclose545', 546: 'coweight12close_546', 547: 'dip70_72_547', 548: 'threebitw4_close548',
        549: 'floors54_c_549', 550: 'sevenbit_241_550', 551: 'milestone551'}
def tally(n):
    p = A(FOLD[n], 'raw', 'verify.txt')
    if not os.path.exists(p): return '?/?'
    m = re.search(r'(\d+) PASS, (\d+) FAIL', open(p).read().strip().split('\n')[-1])
    return f'{m.group(1)}/{int(m.group(1)) + int(m.group(2))}' if m else '?/?'
def r548():
    c = open(A(FOLD[548], 'raw', 'E1_K16_chunks_all.txt')).read()
    ch = sorted(set(int(x) for x in re.findall(r'^CHUNK (\d+)/64 ', c, re.M)))
    sv = sum(int(x) for x in re.findall(r'^CHUNK \d+/64 .*? after6700417 (\d+) ', c, re.M))
    rf = A(FOLD[548], 'raw', 'E2_refine_K16_all.txt'); r = open(rf).read() if os.path.exists(rf) else ''
    m = re.search(r'alive after the 480-wheel lenses: (\d+)', r)
    return len(ch), sv, (int(m.group(1)) if m else None)
NEWTITLE = '# Campaign document: Builds 278–551 (Volumes 5 to 8, through Key 7.1, the atlas to 550 and the heavyweight run 544–550)'
def note():
    return ('**Build 551 note.** This file extends `MASTER_BRIEF_278_543.md` through Build 551. That file and every earlier brief are kept on disk '
            'unchanged. Everything from the next line down to the end of section 12 is the 278–543 brief, carried forward verbatim (its own title '
            'line excepted). Builds 544–551 are section 13, at the end.\n')
def S13():
    nch, sv, alive = r548()
    import json
    gi = os.path.join(B, 'raw', 'gate551', 'gate', 'inner.json'); ge = os.path.join(B, 'raw', 'gate551', 'E2_clean_gate.txt')
    if os.path.exists(gi):
        info = json.load(open(gi)); gt = open(ge).read()
        mt = re.search(r'\((\d+) s\)\s*$', gt.strip().split('\n')[-1])
        gate = (f"{info['tot']:,}/{info['exp']:,} live checks across {len(info['suites'])} suites"
                + (f" in {int(mt.group(1)):,} s" if mt else '') + ('; archive untouched (0 bytes, 0 timestamps), four fault injections caught.' if 'UNTOUCHED' in gt and 'caught x4' in gt else '; SEE THE GATE RECORD.'))
        k71 = next((f'{x[1]}/{x[2]}' for x in info['suites'] if 'key71_arena' in x[0]), '?/?'); atl = next((f'{x[1]}/{x[2]}' for x in info['suites'] if 'atlas_verify551' in x[0]), '?/?')
    else:
        gate = 'GATE_NOT_RUN.'; k71 = atl = '?/?'
    closed548 = nch == 64 and alive == 0
    t = {n: tally(n) for n in FOLD}
    l548 = (f'- **548, three-bit weight 4 stage A at K = 16 closed.** All 64 chunks (32,768 buckets) are joined through the three lenses, '
            f'leaving {sv:,} survivors, and every one dies to the 480-wheel lenses 97 · 414721 · 23041 (COMPUTER-ASSISTED). {t[548]}.'
            if closed548 else
            f'- **548, three-bit weight 4 stage A at K = 16, {nch} of 64 chunks.** The faster join (both pair walks threaded, the 641 lens as a bit mask on a stored residue) '
            f'reproduces 527 exactly at K = 12, 14 and on chunks 0..6; {nch} chunks are joined with {sv:,} three-lens survivors'
            + (f', all dead to the 480-wheel lenses' if alive == 0 else '') + f' (COMPUTER-ASSISTED, partial). The other {64 - nch} chunks are OPEN. {t[548]}.')
    return f'''## 13. Addendum: Builds 544–551 (the eight-build heavyweight run and Key 7.1, written at Build 551)

This section is new at Build 551. Sections 0–12 above are carried forward verbatim from `MASTER_BRIEF_278_543.md`, which is kept on disk unchanged. Every line below was read off the build's own report, and every number carries its status tag. **The headline is unchanged: no build broke the wall.** The empty cell holds the same two aperiodic statements: no unbounded family of 2ⁿ ∈ 𝒞₃ (#406), and "every B₃,₂ relay from a positive integer is finite". What changed:

- the age-j zero-sum calendar is a theorem for every j ≥ 2;
- the global Rung 3a rate is 0.8927645 for every primitive h;
- the second {{2,3}}-unit dip (n = 70) is certified;
- seven-bit weight 3 lost its a = 0 branch and its stage A;
- the atlas has {54 + closed548} entries and the clean gate reaches build 550.

### 13.1 Catalog entries, one per build

- **544, the calendar, for every j ≥ 2.** The paired map Φ_β(u, h) = (u − c₀·2^β, h + 2^β) gives D^(2) + D^(2)∘Φ = 2D^(1) at β = 3j − 1 and D^(1) + D^(1)∘Φ = 0 at β = 3j − 2, pair by pair. So the zero sum holds for b = 1..5 on B₃,₂, B₅,₂ and B32P (PROVED; 51,130,368 exhaustive pairs, COMPUTER-ASSISTED). j = 1 (±800) is the lone exception. The 256-bit join carries the ladder to K = 72, and it found and fixed a prefetch-ring bug in 520's engine. m₆₃ and m₆₄ are unchanged (COMPUTER-ASSISTED). {t[544]}.
- **545, Rung 3a on the whole line.** The unrolling identity R_d(y + s·3^r) = Σ_σ W_σ(y)·R_(d−r)(y_σ + s) holds (PROVED). The lattice sliver caps at 0.909686·λ₊^(d+1), and the chain gives M_s(h) ≤ 2.5705·(λ₊/4)^⌊s/2⌋: 0.8927645 per trit for 100% of primitive h (PROVED + COMPUTER-ASSISTED). {t[545]}.
- **546, co-weight 12 hot leaves.** The checkpointed split-tree driver is regressed against 524 and resumes exactly. The root of (3, [3]) didn't return in about 1.6 hours of one shared core, so (3, [3]), (2, [2]) and (1, [1]) stay OPEN (MEASURED lower bound). {t[546]}.
- **547, the dip at n = 70.** Nine units are REFUTED at n = 69 (45.2 billion nodes), so w_min(2^69) = 11 and w_min(2^70) = 10. Eight units are refuted at n = 65–68, 70 and 72, so w_min = 10 at each. The n = 71 nine-unit run was capped with 56 first terms banked; w_min(2^71) ≤ 11 (COMPUTER-ASSISTED; n = 71 OPEN). {t[547]}.
{l548}
- **549, weight 54 to 2,550 cells, and the 47 holds.** The early-exit digit sum is exact (survivors identical to 522 on parents 0..269). The push clears parents 1,300..2,399, which makes 2,550 of 30,465 cells (COMPUTER-ASSISTED; the rest OPEN). The off-ray cell (531440, 62157) keeps joint bound 47 through L = 108, 60 and 90 (924 residues). L = 120 or 144 is priced at over 10¹⁵ lifts per residue (COMPUTER-ASSISTED; off-ray below D − 47 OPEN). {t[549]}.
- **550, seven-bit weight 3.** Prime 241 needs no lift (orders 24 | 480 and 120), and it's welded into the sieve. **All 16 stripes of stage A (536,887,296 cells) run to completion: 241 leaves one state, and 7, a second free tooth (orders 3 and 6), kills it.** So every a ≥ 1 solution has f ≤ 17. **The a = 0 branch is closed at exactly the 18 census values across ℕ⁹.** All 640 surviving states are shadows of four exact small identities, and every one dies to the deep-2 primes while 8/8 plants live (PROVED pins + COMPUTER-ASSISTED). Stages B onward of a ≥ 1 are OPEN. {t[550]}.
- **551, Key 7.1, the atlas to 550, the gate.** `key71_arena.py` adds the calendar, the ladder and the 544–550 records to Key 7.0, and the score stays strict 5/7, workshop 6/7. `ATLAS_1_550.md` carries the 50 version-2 entries word for word and adds {4 + closed548} new ones and 3 open sentences. `clean_gate551.py` reaches build 550. This brief, `LOOTBOX_551.md` and `WRITEUPS_544_551.md`. `verify551.py` has 17 checks.

### 13.2 Benchmark upgrades, 544–551

| Benchmark | Before | After (build) | Tag |
|---|---|---|---|
| zero-sum calendar | j = 2, 3, 4 checked; OPEN (517) | **every j ≥ 2** (544) | PROVED |
| free-run ladder | K = 64 (520) | **K = 72**, m₇₃ > 2^148 (544) | C-A |
| Rung 3a global rate | 0.897791 (339) | **0.8927645, 100% of primitive h** (545) | PROVED + C-A |
| w_min exact | n ≤ 64 (490) | **n ≤ 70 and n = 72**; dip at 70 (547) | C-A |
| three-bit weight 4, K = 16 | 7 / 64 chunks (527) | **{nch} / 64 chunks**{' and closed' if closed548 else ''} (548) | C-A |
| weight 54 | 1,450 / 30,465 cells (522) | **2,550 / 30,465** (549) | C-A (partial) |
| seven-bit weight 3 | census 57, stage A OPEN (528) | **stage A empty; a = 0 closed at 18** (550) | PROVED + C-A |

### 13.3 Audit 269 placement, 544–551

| Bucket | What landed |
|---|---|
| **A** (local / meta) | the paired calendar bijection (544); the unrolling identity (545); the free teeth 241 and 7 (550) |
| **B** (heights) | Rung 3a at 0.8927645 (545) |
| **C** (statistics) | the hot-leaf cost law, one bit lower is 17× slower (546); weight-54 rate on a shared box (549) |
| **D** (finite window) | ladder to 72 (544); dip at 70 and w_min at 65–72 (547); K = 16 chunks (548); 2,550 weight-54 cells and the 47 cell (549); seven-bit stage A and a = 0 (550) |
| **Executable** | Key 7.1, atlas to 550, gate to 550, this brief (551) |
| **Empty cell** | Untouched |

### 13.4 Executable state at Build 551

- `milestone551/scripts/key71_arena.py --verify --full`: {k71}, Key 7.0's layers plus the 544–550 checks, under 1.5 s of CPU.
- `milestone551/scripts/atlas_verify551.py`: {atl}, `ATLAS_1_550.md` against every origin report.
- `milestone551/scripts/clean_gate551.py OUTDIR 550`: {gate} The record is `milestone551/raw/gate551/`.
- Every folder 544–551 carries `raw/harness.txt` (SELFTEST PASSED) and `raw/namescan.txt` (NAME SCAN CLEAN).

### 13.5 Where 544–551 live

| Build | Folder | Main artefact |
|---|---|---|
| 544 | `calendarzero544/` | `cal544.c`, `mitm544.c` (4 limbs, ring fix), the K = 72 ladder |
| 545 | `rung3aclose545/` | unrolling identity, sliver cells, `chain545.py` |
| 546 | `coweight12close_546/` | `tree546.py` checkpointed split-tree driver |
| 547 | `dip70_72_547/` | `wmin547.c`, the n = 69 refutation ledger |
| 548 | `threebitw4_close548/` | `streamjoin548.c`, the K = 16 chunk log |
| 549 | `floors54_c_549/` | `fastlift549.c` (early exit), `coweight549.c` (class mode) |
| 550 | `sevenbit_241_550/` | `sieve550.c` (241 welded), `ghost550.c`, the 16 stripes |
| 551 | `milestone551/` | `key71_arena.py`, `ATLAS_1_550.md`, `clean_gate551.py`, `LOOTBOX_551.md`, `WRITEUPS_544_551.md`, this brief |
'''
