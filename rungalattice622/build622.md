# Build 622: the m = 2 lattice floor breaks, from 0.9097 down to 0.737, and the bottleneck moves to the middle pieces

**Short version.** 600 found that unrolling deeper barely moved the Rung 3a decay rate κ(d) = 0.909677, because the m = 2 lattice piece pinned the maximum. It said a real gain needs a sharper bound on that piece itself. This build got one, by keeping two things the old bound threw away:

1. **Each shift gets its own push.** Along one unrolled path the shift s is fixed. So instead of taking the max over all shifts first and pushing that one function, each shift's bump R_m(· + s) is pushed through the window operator on its own. One shift's bump is lower than the max of all of them, so its push is too.
2. **The two branches carry different shifts.** Inside F the two copies sit at shifts s and s′ = s − u·3^(m−1). Those agree mod 3^(m−1) but never mod 3^m. So the two copies can't both be at their worst shift at once. The bound pairs them honestly instead of charging both the max.

With both fixes, in the same outward-rounded cell arithmetic as 545 and 600 (same eigenvector g, same certified λ = 3.188113720, same 98,304 fine cells):

| piece | 600's cap (d ≥ 10) | this build, d ≥ 10 | this build, d ≥ 21 |
|---|---|---|---|
| m = 2 | 0.909686 | **0.737042** | 0.736317 |
| m = 3 | 0.900864 | **0.674416** | 0.673624 |
| m = 4 | 0.898732 | **0.652106** | 0.651294 |
| m = 9 | 0.909455 (big-m) | **0.648618** | 0.647727 |
| m ≥ 10 | 0.909455 (big-m) | **0.750337** | 0.749427 |
| m = 5..8 | 0.898210 / 0.898078 / 0.898042 / 0.898028 | not redone (600's caps stand) | 0.898201 (m = 5) |

**Assembled (COMPUTER-ASSISTED):** κ(d) ≤ **0.898210** for every d ≥ 10, and ≤ 0.898201 for every d ≥ 21. That's under 600's 0.909686 and under the old big-m floor of 0.909455 the brief named. The maximum is now **600's own cap on the m = 5 piece**, which this build didn't redo. Every piece this build did touch sits at 0.7504 or below.

**The m = 2 cap is nearly exact.** The verifier samples the true sup of F/λ^(d+1) at d = 10 and finds it within 0.2% of the cap. So there's no more slack to squeeze out of m = 2; the new caps are close to the truth, not just a tighter bound.

Folder: `rungalattice622/`. Read-only deps:
- `rung3aclose545/` (the 529 envelope `env_k9_d9_Goff.npy`)
- `milestone600/` (`P.json`, 600's caps)
- `reposync411/` and `harness294/`

Python ran as `PYTHONDONTWRITEBYTECODE=1 python3 -I -B`, single-threaded. Scratch went to `/tmp/b622_w`, which was deleted. Nothing was committed.

| file | what it is |
|---|---|
| `scripts/lattice622.py` | The new bound. Its setup block is copied from 600's `lattice600.py` and reproduces λ, g and the 529 envelope. |
| `scripts/verify622.py` | Verifier. |
| `raw/E1_lattice622.txt`, `.json` | The run: 362 s, every piece at both push depths. |
| `raw/CTRL_all_s.txt`, `.json` | The lethal control, small m only. |

## Why it's honest

- **The push lemma.** L is positive and L g ≤ λ g on the window. So if L^(r0) h ≤ c λ^(r0) g, the same c holds at every deeper r. The caps are non-increasing from r0 = 8 to r0 = 11, which the verifier checks.
- **Periodicity.** R_m has period 3^m, so only (s mod 3^m, u) matters at small m. The verifier checks the period by float evaluation at 2,000 random points, and checks the branch-pair arithmetic exactly: s′ ≡ s mod 3^(m−1), s′ ≢ s mod 3^m, and s′ is never a multiple of 3.
- **Big m** uses 529's envelope shift by shift: 13,122 shifts, each pushed alone, in 347 s. For m ≥ 10 the two branch shifts agree mod 3^9, so the pairing gives nothing there. That's why m ≥ 10 is the top redone piece at 0.7503.
- **The pairing never loses** against per-shift pushing, and per-shift pushing never loses against 600's max-then-push. The verifier checks both.

## The lethal control

Let the multiples of 3 back in, s = 0 included. That's the window copy itself, which doesn't decay.
- The per-shift push then caps the m = 2, 3 and 4 pieces at **1.1169, 1.1169 and 1.1168**. All are at or above 1: **not closed**, as it must be.
- With branch pairing the control's m = 2 piece sits at 0.9689. That's correct, not a leak. A pair can never be (0, 0), because s′ always differs from s mod 3^m, so the bare window can't sit on both branches at once. The verifier checks that the worst control pair isn't (0, 0).

## Planted faults

- A cap shaved by 1% drops below the sampled true value and is caught.
- A λ lowered by 10⁻⁴ (relative) would undercut the certified window bound.
- The recorded worst m = 2 pair is a legal pair (s′ ≢ s mod 9).

## What's next on this rung

The bottleneck is now 600's m = 5..8 caps, all about 0.8980–0.8982. Redoing them with the same per-shift pairing needs 162 + 486 + 1,458 + 4,374 shifts. The interval path product costs 2^m branches per shift, so m = 7 and 8 are hours in numpy. A small C kernel for the path product would make it a 30-minute job. Given how m = 2..4 dropped (to 0.74, 0.67, 0.65), my guess is m = 5..8 land near 0.65 too. Then κ would be set by the m ≥ 10 piece at about 0.750. That's a HEURISTIC until it's run.

## Honest tag table

| claim | status |
|---|---|
| m = 2, 3, 4, 9, ≥ 10 lattice pieces capped at 0.737, 0.674, 0.652, 0.649, 0.750 (d ≥ 10) | COMPUTER-ASSISTED |
| κ(d) ≤ 0.898210 for every d ≥ 10 (m = 5 now the maximum, 600's cap) | COMPUTER-ASSISTED |
| the m = 2 cap is within 0.2% of the sampled truth | MEASURED |
| redoing m = 5..8 would bring κ to about 0.750 | HEURISTIC |
| κ below 0.75 | OPEN |
