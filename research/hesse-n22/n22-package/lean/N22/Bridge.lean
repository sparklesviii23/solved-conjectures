/-
N22 · Bridge between the contact-system API (`N22/ReductionDefs`) and the matrix-level
tests (`N22/Tests`, `N22/TraceOne`).

* `N22.surplus_eq_surplusOf` — the two surplus definitions agree.
* `N22.ContactSystem.binary_cap` — Lemma `lem:binary-cap` for a contact system in strict failure.
* `N22.ContactSystem.sampling_ternary` — Lemma `lem:sampling` (d = 3) for a contact system.
-/
import N22.Reduction
import N22.Tests

namespace N22

open Matrix
open scoped BigOperators ComplexOrder

variable {d n : ℕ}

theorem surplus_eq_surplusOf (v : ℝ) (C : ContactSystem d n) (U : Mat d) (ℓ : Fin d → Fin n) :
    surplus v C U ℓ = surplusOf (offset d v) C.A U ℓ := rfl

/-- Lemma `lem:binary-cap` for a contact system in strict failure. -/
theorem ContactSystem.binary_cap {v : ℝ} (C : ContactSystem d n) (hC : StrictFailure v C)
    (i j : Fin n) :
    0 < (1 - ((d : ℝ) - 1) * offset d v) * C.s i - offset d v * C.s j
      - (star (C.ψ j) ⬝ᵥ (C.A i *ᵥ C.ψ j)).re :=
  N22.binary_cap (offset d v) C.A C.ψ C.unit C.A_mul_P
    (fun U hU ℓ => by rw [← surplus_eq_surplusOf]; exact hC U hU ℓ) i j

/-- Lemma `lem:sampling` (`d = 3`) for a contact system in strict failure: every ternary strategy
with trace-one effects has negative surplus. -/
theorem ContactSystem.sampling_ternary {v : ℝ} (C : ContactSystem 3 n) (hC : StrictFailure v C)
    (G : Fin 3 → Mat 3) (hpsd : ∀ k, (G k).PosSemidef) (htr : ∀ k, (G k).trace = 1)
    (hsum : ∑ k, G k = 1) (ℓ : Fin 3 → Fin n) :
    ternarySurplus (offset 3 v) C.A G ℓ < 0 :=
  N22.sampling_ternary (offset 3 v) C.A
    (fun U hU ℓ => by rw [← surplus_eq_surplusOf]; exact hC U hU ℓ) G hpsd htr hsum ℓ

end N22
