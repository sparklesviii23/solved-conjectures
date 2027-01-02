import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dual.Lemmas

/-!
Linear algebra for a rational Tate search. No geometric or analytic theorem
is assumed as an axiom. Geometric data would have to provide the hypotheses.
For the cyclic case D and E represent *twisted* Frobenius minus the identity.
-/

namespace TateBridge

open Module LinearMap Submodule

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

/-- Sources split into known classes B and differences R.
    The correspondence c sends these into A and D respectively. -/
theorem transfer (c : W →ₗ[K] V) (B R : Submodule K W) (A D : Submodule K V)
    (split : B ⊔ R = ⊤)
    (cycles : ∀ w ∈ B, c w ∈ A)
    (equiv : ∀ w ∈ R, c w ∈ D) :
    c.range ⊔ D ≤ A ⊔ D := by
  refine sup_le ?_ le_sup_right
  rintro _ ⟨w, rfl⟩
  have hw : w ∈ B ⊔ R := by rw [split]; exact mem_top
  obtain ⟨b, hb, r, hr, rfl⟩ := mem_sup.mp hw
  exact mem_sup.mpr ⟨c b, cycles b hb, c r, equiv r hr, (map_add c b r).symm⟩

/-- Dual detection is equivalent to spanning modulo differences. -/
theorem detect_iff (c : W →ₗ[K] V) (D : Submodule K V) :
    (∀ f : V →ₗ[K] K, (∀ v ∈ D, f v = 0) → (∀ w, f (c w) = 0) → f = 0) ↔
      c.range ⊔ D = ⊤ := by
  constructor
  · intro detect
    apply eq_top_iff'.mpr
    intro x
    by_contra hx
    obtain ⟨f, ne, hf⟩ := exists_dual_map_eq_bot_of_notMem hx inferInstance
    have kill : ∀ v ∈ c.range ⊔ D, f v = 0 := by
      intro v hv
      have hm : f v ∈ (c.range ⊔ D).map f := ⟨v, hv, rfl⟩
      rw [hf] at hm
      exact hm
    have zero := detect f (fun v hv => kill v (mem_sup_right hv))
      (fun w => kill _ (mem_sup_left ⟨w, rfl⟩))
    exact ne (by rw [zero]; rfl)
  · intro spanAll f hd hc
    apply LinearMap.ext
    intro x
    have hx : x ∈ c.range ⊔ D := by rw [spanAll]; exact mem_top
    obtain ⟨_, ⟨w, rfl⟩, d, hd', rfl⟩ := mem_sup.mp hx
    simp [hc w, hd d hd']

variable [FiniteDimensional K V]

/-- A lower bound from independent images modulo D, and an external
    upper bound m on the fixed space T. Neither assumes target semisimplicity. -/
theorem defect_bound (c : W →ₗ[K] V) (A T D : Submodule K V) (m : ℕ)
    (fixed : A ≤ T) (upper : finrank K T ≤ m)
    (transfer_le : c.range ⊔ D ≤ A ⊔ D) :
    (finrank K T - finrank K A) + (finrank K ↥(c.range ⊔ D) - finrank K D) ≤ m := by
  have := finrank_mono fixed
  have h := finrank_mono transfer_le
  have hr := finrank_sup_add_finrank_inf_eq A D
  omega

theorem saturation (c : W →ₗ[K] V) (A T D : Submodule K V) (m : ℕ)
    (fixed : A ≤ T) (upper : finrank K T ≤ m)
    (transfer_le : c.range ⊔ D ≤ A ⊔ D)
    (enough : m + finrank K D ≤ finrank K ↥(c.range ⊔ D)) :
    A = T := by
  have := defect_bound c A T D m fixed upper transfer_le
  apply eq_of_le_of_finrank_le fixed
  omega

/-- The induction step for any group, given equality of dimensions of invariants
    and coinvariants. No semisimplicity of the target is assumed.
    T denotes invariants, D differences, A the cycle subspace. -/
theorem step (c : W →ₗ[K] V) (B R : Submodule K W) (A T D : Submodule K V)
    (fixed : A ≤ T)
    (balance : finrank K D + finrank K T = finrank K V)
    (split : B ⊔ R = ⊤)
    (cycles : ∀ w ∈ B, c w ∈ A)
    (equiv : ∀ w ∈ R, c w ∈ D)
    (detect : ∀ f : V →ₗ[K] K, (∀ v ∈ D, f v = 0) → (∀ w, f (c w) = 0) → f = 0) :
    A = T ∧ A ⊔ D = ⊤ ∧ T ⊓ D = ⊥ := by
  have h := transfer c B R A D split cycles equiv
  have full := (detect_iff c D).mp detect
  have eq := saturation c A T D (finrank K T) fixed le_rfl h (by
    rw [full, finrank_top, add_comm, balance])
  rw [full] at h
  have spanAll := top_unique h
  refine ⟨eq, spanAll, ?_⟩
  rw [eq] at spanAll
  have rank := finrank_sup_add_finrank_inf_eq T D
  rw [spanAll, finrank_top] at rank
  apply finrank_eq_zero.mp
  omega

/-- Cyclic target: dual detection forces both spanning by algebraic
    classes and absence of nontrivial Jordan blocks at eigenvalue zero of D. -/
theorem cyclic (c : W →ₗ[K] V) (E : W →ₗ[K] W) (D : V →ₗ[K] V) (A : Submodule K V)
    (fixed : A ≤ D.ker)
    (split : E.ker ⊔ E.range = ⊤)
    (cycles : ∀ w ∈ E.ker, c w ∈ A)
    (equiv : ∀ w, c (E w) = D (c w))
    (detect : ∀ f : V →ₗ[K] K, (∀ v ∈ D.range, f v = 0) → (∀ w, f (c w) = 0) → f = 0) :
    A = D.ker ∧ D.ker ⊓ D.range = ⊥ := by
  have result := step c E.ker E.range A D.ker D.range fixed D.finrank_range_add_finrank_ker
    split cycles (by
      rintro _ ⟨w, rfl⟩
      exact ⟨c w, (equiv w).symm⟩) detect
  exact ⟨result.1, result.2.2⟩

/-- Many source varieties, each with its own cohomology. The primitive
    test is required only on the part left invisible by the smooth tests.
    "pair" is the restricted Lefschetz pairing with invariant functionals. -/
theorem primitive_step {ι : Type*} (U : ι → Type*)
    [∀ i, AddCommGroup (U i)] [∀ i, Module K (U i)]
    (c : ∀ i, U i →ₗ[K] V) (B R : ∀ i, Submodule K (U i))
    (A T D : Submodule K V) (fixed : A ≤ T)
    (pair : T ≃ₗ[K] D.dualAnnihilator)
    (split : ∀ i, B i ⊔ R i = ⊤)
    (cycles : ∀ i w, w ∈ B i → c i w ∈ A)
    (equiv : ∀ i w, w ∈ R i → c i w ∈ D)
    (P : Submodule K T)
    (smooth : ∀ t : T, (∀ i w, (pair t).val (c i w) = 0) → t ∈ P)
    (geometric : ∀ t : T, t ∈ P → t ≠ 0 → ∃ i w, (pair t).val (c i w) ≠ 0) :
    A = T ∧ A ⊔ D = ⊤ ∧ T ⊓ D = ⊥ := by
  have bal : finrank K D + finrank K T = finrank K V := by
    rw [pair.finrank_eq, Subspace.finrank_add_finrank_dualAnnihilator_eq D]
  have spanAll : A ⊔ D = ⊤ := by
    apply eq_top_iff'.mpr
    intro x
    by_contra hx
    obtain ⟨f, ne, hf⟩ := exists_dual_map_eq_bot_of_notMem hx inferInstance
    have kill : ∀ v ∈ A ⊔ D, f v = 0 := by
      intro v hv
      have hm : f v ∈ (A ⊔ D).map f := ⟨v, hv, rfl⟩
      rw [hf] at hm
      exact hm
    have hd : f ∈ D.dualAnnihilator :=
      (Submodule.mem_dualAnnihilator f).mpr fun v hv => kill v (mem_sup_right hv)
    obtain ⟨t, ht⟩ := pair.surjective ⟨f, hd⟩
    have invisible : ∀ i w, (pair t).val (c i w) = 0 := by
      intro i w
      rw [ht]
      exact kill _ (transfer (c i) (B i) (R i) A D (split i) (cycles i) (equiv i)
        (mem_sup_left (LinearMap.mem_range_self (c i) w)))
    have nt : t ≠ 0 := by
      intro he
      apply ne
      rw [he, map_zero] at ht
      exact congrArg (fun z : D.dualAnnihilator => z.val x) ht.symm
    obtain ⟨i, w, hn⟩ := geometric t (smooth t invisible) nt
    exact hn (invisible i w)
  have rank := finrank_sup_add_finrank_inf_eq A D
  rw [spanAll, finrank_top] at rank
  have le := finrank_mono fixed
  have eq := eq_of_le_of_finrank_le fixed (by omega)
  refine ⟨eq, spanAll, ?_⟩
  rw [← eq]
  apply finrank_eq_zero.mp
  omega

#print axioms primitive_step
#print axioms step
#print axioms transfer
#print axioms detect_iff
#print axioms defect_bound
#print axioms saturation
#print axioms cyclic
end TateBridge
