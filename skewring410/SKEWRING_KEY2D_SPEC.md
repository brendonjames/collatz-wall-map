# Key 2D: the twisted operator ring of partial injections (spec, Build 410)

*Every statement carries its tag. Check ids refer to `scripts/skewring_key2d.py --verify` (A01–A24, standard library only, under 1 s).*

## 1. Objects

- **State space.** Finite rational combinations of basis states |n⟩, n ≥ 1. The *vacuum projector* sends |m⟩ to 0 unless m is above the floor of the chart. On the pinned relay the floor that matters is **y ≥ 1** (equivalently z = y + 7 ≥ 8). The literal floor n ≥ 1 in the z-chart is not enough: it keeps the ghost −5 alive as |z = 2⟩ (A12, PROVED by direct substitution).
- **Letters.** A letter is a *partial injection*: n in one residue class ↦ (a·n + b)/c, then the vacuum. For a machine z ↦ (pz + d)/q this is L_d = Δ_q ∘ τ_d ∘ M_p restricted to the class where pz + d ≡ 0 (mod q).
- **Systems built (P0).** B₃,₂ pinned relay in the y-chart (letters 3 mod 8 ↦ (9y+5)/8 and 7 mod 8 ↦ (9y+9)/8) and the z-chart; 3x+1; the 3/2 ceiling ring; C1 (n ↦ 2n); C2 TWIN98 (8 letters) and the full (3u ± 1)/2 relay on odd u; C3 (relay with the vacuum off); C4 B32P, B₅ full, 5x+1.
- **Gradings and shifts.** S₂op|n⟩ = S₂(n)|n⟩. B₂|n⟩ = |2n⟩. B₍b,r₎|n⟩ = |b·n + r⟩.

## 2. Structure (all PROVED unless tagged)

| # | statement | checks |
|---|---|---|
| S1 | **Twisted exchange.** L_e ∘ B₍₈,r₎ = [r = r_e]·τ_{c_e} ∘ M₉. In the z-chart: (r, c) = (2, 2) and (6, 7). In the y-chart: (3, 4) and (7, 9). Each letter keeps one base-8 digit out of 8 and turns the rest into base 9 plus a fixed carry. | A03 |
| S2 | **Lift law.** Every word W of length k: W ∘ B₍₈ᵏ,r₎ = [r = r_W]·τ_{R_W} ∘ M₉ᵏ. | A04 |
| S3 | **TWIN98 keeps every digit.** Σ_e L_e ∘ B₍₈,r₎ = τ_{c(r)} ∘ M₉ with c(r) = ⌊(9r + 4)/8⌋. The brief's ⌈9r/8⌉ is wrong at r = 1, 2, 3. | A05 |
| S4 | **C1 never changes base.** L = M₂ = B₂, so [L, B₂] = 0 and the carry derivation is identically 0. | A06 |
| S5 | **Orthogonal partial injections.** For the relay letters (B₃,₂ in both charts, B32P, TWIN98, the 3/2 relay) domains *and* ranges are pairwise disjoint, so L_a L_b* = 0 and L_a* L_b = 0 for a ≠ b. The halving machines (3x+1, 5x+1, B₅ full) break range-disjointness. | A07, A08 |
| S6 | **Cross-commutator.** L₋L₊ and L₊L₋ live on one class mod 64 each and are never both nonzero, so [L₋, L₊] is a signed partial isometry of support density 1/32 that never cancels. | A09 |
| S7 | **Word freeness.** Distinct words of one length have disjoint domains, and every live step increases y, so the set of all words is linearly independent: the relay generates a free semigroup with no linear relations. | A10 |
| S8 | **Adjoint defect.** [L*, L] = P_dom − P_ran, with densities 1/4 and 2/9 on the target *and on B32P*. TWIN98: 1 and 8/9. | A11 |
| S9 | **One-sided weighted norm is infinite.** ‖L^m‖_{ρ→ρ} = sup ρ^{S₂(L^m n) − S₂(n)} = ∞ for every m ≥ 1: every word ending in L₋ has its range class prime to 3, 2 generates every such class mod 9^m, and S₂(n) ≥ (K − bitlen R)/S₂(9^m) for the preimage of 2^K. | A14, A15 |
| S10 | **Eigenstates.** Vacuum off: |−5⟩ and |−9⟩ (the only integer periodic points over all 8,190 words of length ≤ 12). Vacuum on: none, and no finite-support vector solves L^m v = v (the top of the support moves up). | A12 |
| S11 | **Local nilpotency ⇔ the target.** L_pin is locally nilpotent on finite-support vectors (every v has L^m v = 0 for some m) **if and only if** the pinned relay has no eternal positive orbit. | — |

## 3. The two-time carry cost

Δ_m = min{S₂(n) + S₂(L^m n) : n ≥ 1, L^m n ≠ 0}, and ‖L^m‖_sym = ρ^{Δ_m}.

- **Exact decomposition (PROVED).** On a depth-m branch, n = r + 8^m t and L^m n = R + 9^m t, with r < 8^m. So Δ_m = min over branches of S₂(r) + μ, where μ = min_t S₂(t) + S₂(R + 9^m t) ≥ 1.
- **μ ∈ {1, 2} is decidable (PROVED).** μ = 1 iff R is a power of 2. μ = 2 iff S₂(R) = 2 or oddpart(R) + 9^m is a power of 2.
- **Bracket (COMPUTER-ASSISTED, m ≤ 30).** τ_m* + 3 ≤ Δ_m ≤ (t = 0 value) for m ≥ 6. Exact: Δ₁, Δ₂, Δ₃, Δ₅ = 3, 6, 6, 9; Δ₄ ∈ {9, 10}.
- **Controls.** C1: Δ = 2 forever. C3: ≥ 3m. C4: 6 (B32P), 10 (B₅), 4 (5x+1), forever. **C2: climbs** (3/2 relay: 12 at m = 40, about 52 at m = 200, upper bounds; TWIN98 more slowly) although every orbit is eternal. **3x+1 with halving:** Δ = 2 forever via 2^(m+3).

## 4. Verdicts

| key | C1 | C2 | C3 | C4 | score |
|---|---|---|---|---|---|
| Key 1 (skew-adic completion, 356) | — | — | — | — | 0/4 (400) |
| Key 2D, orthogonality / adjoint defect / freeness (S5–S8) | | | | | 0/4: same structure on target, C2 and C4 |
| Key 2D, two-time norm "bounded ⇒ eternal, → 0 ⇒ none" | ✓ | **✗** | ✓ | ✓ | **3/4** |
| Key 2D, local nilpotency (S11) | ✓ | ✓ | ✓ | ✓ | 4/4, but it *is* the target statement |
| Key 2.0 carry tax τ_m* (400) | ✓ | ✓ | ✓ | ✓ | 4/4 |

## 5. Open

- τ_m* → ∞ on the pinned relay (equivalently: L_pin locally nilpotent). OPEN.
- Δ_m → ∞ on TWIN98 and on the 3/2 relay. Measured upper bounds climb; the reason is a counting argument (HEURISTIC). A proof would be an exponential-Diophantine finiteness statement.
- The exact Δ_m for m ≥ 6: needs μ = 3 decided, i.e. R + 9^m·2^a = 2^b + 2^c and R + 9^m(2^a + 2^b) = 2^c. OPEN.
