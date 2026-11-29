import Mathlib

/-!
# Thermal one-port response identities

This file proves rational identities (over `ℝ`, for any nonnegative transform
variable), including an exact topology alias with pairwise-distinct capacities.
It does not formalize the measure-zero genericity argument, reconstruction
theorem, or real-time finite-sample theorem in the manuscript.
-/

namespace ThermalTree

/-- Admittance of an edge of conductance `g` followed by admittance `y`. -/
def branch (g y : ℝ) : ℝ := g * y / (g + y)

theorem branch_nonneg {g y : ℝ} (hg : 0 < g) (hy : 0 ≤ y) :
    0 ≤ branch g y := by
  unfold branch
  positivity

theorem branch_deficit {g y : ℝ} (hg : 0 < g) (hy : 0 ≤ y) :
    g - branch g y = g ^ 2 / (g + y) := by
  have h : g + y ≠ 0 := ne_of_gt (by positivity)
  unfold branch
  field_simp [h] <;> ring

/-- Exact removal of the series edge for a nonnegative subtree admittance. -/
theorem strip_branch {g y : ℝ} (hg : 0 < g) (hy : 0 ≤ y) :
    g * branch g y / (g - branch g y) = y := by
  have h : g + y ≠ 0 := ne_of_gt (by positivity)
  rw [branch_deficit hg hy]
  unfold branch
  field_simp [h, ne_of_gt hg] <;> ring

/-- Root of capacity 2 with children of capacities 1 and 3. -/
def forkResponse (x : ℝ) : ℝ :=
  2 * x + branch 1 x + branch 1 (3 * x)

/-- Root of capacity 2; chain to capacity 3 and then capacity 1. -/
def chainResponse (x : ℝ) : ℝ :=
  2 * x + branch 2 (3 * x + branch (1 / 2) x)

/-- Every nonnegative transform point gives identical admittance. -/
theorem exact_alias {x : ℝ} (hx : 0 ≤ x) :
    forkResponse x = chainResponse x := by
  have h1 : 1 + x ≠ 0 := ne_of_gt (by positivity)
  have h2 : 1 + 3 * x ≠ 0 := ne_of_gt (by positivity)
  have h3 : 1 / 2 + x ≠ 0 := ne_of_gt (by positivity)
  have h4 : (2 : ℝ) + (3 * x + branch (1 / 2) x) ≠ 0 := by
    have hi : 0 ≤ branch (1 / 2) x := branch_nonneg (by norm_num) hx
    positivity
  unfold forkResponse chainResponse
  simp only [branch] at h4 ⊢
  field_simp [h1, h2, h3, h4] <;> ring

/-- Adding a shared capacity-4 leaf with conductance 8 preserves the alias.
    This gives distinct unrooted topologies (a star and a path). -/
theorem exact_four_vertex_alias {x : ℝ} (hx : 0 ≤ x) :
    forkResponse x + branch 8 (4 * x) =
      chainResponse x + branch 8 (4 * x) := by
  rw [exact_alias hx]

end ThermalTree
