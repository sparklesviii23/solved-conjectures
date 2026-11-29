import Mathlib

/-!
# Ghost fringe support identities
This file records algebraic ingredients: the shift operator lowers a polynomial
factor at its own phase; finite sums freeze at a common clock stride; and each
coordinate grid annihilates the hypercube difference. It does not formalize
the full analytic identification, stability or sample optimality theorems.
-/

namespace GhostFringe

/-- Shift minus multiplication by a phase, on sequences indexed by teeth. -/
def shiftMinus (z : ℂ) (u : ℕ → ℂ) (n : ℕ) : ℂ :=
  u (n + 1) - z * u n

theorem phase_difference (z : ℂ) (f : ℕ → ℂ) (n : ℕ) :
    shiftMinus z (fun j => z ^ j * f j) n =
      z ^ (n + 1) * (f (n + 1) - f n) := by
  unfold shiftMinus
  rw [pow_succ]
  ring

theorem pure_phase_annihilated (z a : ℂ) (n : ℕ) :
    shiftMinus z (fun j => z ^ j * a) n = 0 := by
  rw [phase_difference]
  simp

theorem linear_phase_difference (z a b : ℂ) (n : ℕ) :
    shiftMinus z (fun j => z ^ j * (a + (j : ℂ) * b)) n =
      z ^ (n + 1) * b := by
  rw [phase_difference, Nat.cast_add, Nat.cast_one]
  ring

/-- Clock-commensurate phase factors equal one on a period stride. -/
theorem phase_on_stride {z : ℂ} {P : ℕ} (h : z ^ P = 1) (j : ℕ) :
    z ^ (P * j) = 1 := by
  rw [pow_mul, h, one_pow]

open scoped BigOperators

theorem sum_echoes_on_stride {ι : Type*} (s : Finset ι)
    (a z : ι → ℂ) (P j : ℕ) (h : ∀ i ∈ s, z i ^ P = 1) :
    (∑ i ∈ s, a i * z i ^ (P * j)) = ∑ i ∈ s, a i := by
  apply Finset.sum_congr rfl
  intro i hi
  rw [phase_on_stride (h i hi) j, mul_one]

/-- The multigrid alias product vanishes when one grid factor is one. -/
theorem hypercube_alias_on_grid {ι : Type*} (s : Finset ι) (z : ι → ℂ)
    {i : ι} (hi : i ∈ s) (hz : z i = 1) :
    (∏ j ∈ s, (1 - z j)) = 0 := by
  classical
  exact Finset.prod_eq_zero hi (by simp [hz])

end GhostFringe
