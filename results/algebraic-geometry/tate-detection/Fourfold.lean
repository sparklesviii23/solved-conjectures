import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Tactic.NormNum

/-!
Fourfold detection. This file checks the algebra of the argument in Fourfold.md.
Cycle classes, intersection numbers and the upper bound come from geometry outside Lean.
-/
namespace TateBridge.Fourfold
open Module LinearMap Submodule

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- On the fixed space, separation by algebraic surfaces requires both
    spanning and nondegeneracy of the pairing on fixed vectors. -/
theorem separates_iff [FiniteDimensional K V] (b : V →ₗ[K] Dual K V) (A : Submodule K V) :
    Function.Injective (A.dualRestrict.comp b) ↔ A = ⊤ ∧ Function.Injective b := by
  constructor
  · intro inj
    have le := LinearMap.finrank_le_finrank_of_injective inj
    rw [Subspace.dual_finrank_eq] at le
    exact ⟨eq_top_of_finrank_eq (le_antisymm A.finrank_le le),
      fun _ _ h => inj (congrArg A.dualRestrict h)⟩
  · rintro ⟨rfl, inj⟩ u v eq
    apply inj
    ext x
    exact DFunLike.congr_fun eq ⟨x, mem_top⟩

variable {ι : Type*} [Fintype ι]

/-- The kernel of b I - J vanishes away from the two exceptional scalars. -/
theorem gram_kernel (b : K) (hb : b ≠ 0) (hn : b ≠ (Fintype.card ι : K))
    (x : ι → K) (hx : ∀ i, b * x i - ∑ j, x j = 0) : x = 0 := by
  have eq : ∀ i, b * x i = ∑ j, x j := fun i => sub_eq_zero.mp (hx i)
  have he := Finset.sum_congr (s₁ := Finset.univ) rfl (fun i _ => eq i)
  rw [← Finset.mul_sum, Finset.sum_const, nsmul_eq_mul, Finset.card_univ] at he
  have hs : ∑ j, x j = 0 :=
    (mul_eq_zero.mp (show (b - (Fintype.card ι : K)) * ∑ j, x j = 0 by
      rw [sub_mul, he, sub_self])).resolve_left (sub_ne_zero.mpr hn)
  funext i
  exact (mul_eq_zero.mp ((eq i).trans hs)).resolve_left hb

/-- v i is d times the i-th plane class minus h². p i is evaluation
    on that plane. K is the coefficient field, including Q_ell. -/
theorem plane_detection [DecidableEq ι] [FiniteDimensional K V] (v : ι → V) (p : ι → Dual K V)
    (b : K) (hb : b ≠ 0) (hn : b ≠ (Fintype.card ι : K))
    (gram : ∀ i j, p i (v j) = (if i = j then b else 0) - 1)
    (upper : finrank K V ≤ Fintype.card ι) :
    finrank K V = Fintype.card ι ∧
    (∀ t : V, ∃ x : ι → K, t = ∑ j, x j • v j) ∧
    (∀ t : V, t ≠ 0 → ∃ i, p i t ≠ 0) := by
  let build : (ι → K) →ₗ[K] V :=
    { toFun := fun x => ∑ j, x j • v j
      map_add' := by intro x y; simp [add_smul, Finset.sum_add_distrib]
      map_smul' := by intro c x; simp [Finset.smul_sum, mul_smul] }
  have eval (i : ι) (x : ι → K) : p i (build x) = b * x i - ∑ j, x j := by
    change p i (∑ j, x j • v j) = _
    simp [map_sum, gram, mul_sub, mul_ite, Finset.sum_sub_distrib, mul_comm]
  have zero (x : ι → K) (h : ∀ i, p i (build x) = 0) : x = 0 :=
    gram_kernel b hb hn x (fun i => (eval i x).symm.trans (h i))
  have inj : Function.Injective build := by
    intro x y eq
    exact sub_eq_zero.mp (zero (x-y) (by intro i; rw [map_sub, eq, sub_self, map_zero]))
  have dim := LinearMap.finrank_le_finrank_of_injective inj
  rw [Module.finrank_pi] at dim
  have eq := le_antisymm upper dim
  have onto : Function.Surjective build :=
    (LinearMap.injective_iff_surjective_of_finrank_eq_finrank (by
      rw [Module.finrank_pi, eq])).mp inj
  refine ⟨eq, fun t => ?_, fun t ht => ?_⟩
  · obtain ⟨x, hx⟩ := onto t
    exact ⟨x, hx.symm⟩
  · obtain ⟨x, rfl⟩ := onto t
    by_contra! h
    exact ht (by rw [zero x h, map_zero])

/-- For a sextic with a second disjoint plane, the first detector alone
    misses a nonzero vector. The integer 15624 stays nonzero at every ell. -/
theorem sextic_jump [CharZero K] (v w : V) (p q : Dual K V)
    (pp : p v = 125) (pq : p w = -1) (qp : q v = -1) (qq : q w = 125) :
    let t := v + (125 : K) • w
    p t = 0 ∧ q t = 15624 ∧ t ≠ 0 := by
  let t := v + (125 : K) • w
  have h : q t = 15624 := by norm_num [t, qp, qq]
  refine ⟨by norm_num [pp, pq], h, ?_⟩
  intro e
  change t = 0 at e
  rw [e, map_zero] at h
  norm_num at h

#print axioms separates_iff
#print axioms gram_kernel
#print axioms plane_detection
#print axioms sextic_jump
end TateBridge.Fourfold
