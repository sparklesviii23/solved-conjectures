import Mathlib.Algebra.CharP.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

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

/-! No common projective zero of the six explicit partial derivatives
    over ANY field of characteristic 31, including its algebraic closure. -/
namespace TateBridge.Sextic
variable {K : Type*} [Field K] [CharP K 31]

private theorem root_list {u : K} (hu : u * (6*u^5 - 1) = 0) :
    u = 0 ∨ u = 3 ∨ u = 6 ∨ u = 12 ∨ u = 17 ∨ u = 24 := by
  have hp : (31 : K) = 0 := by exact_mod_cast CharP.cast_eq_zero K 31
  have h : (6:K)*(u*((u-3)*((u-6)*((u-12)*((u-17)*(u-24)))))) = 0 := by
    linear_combination hu + (-17057*u+11664*u^2-2700*u^3+270*u^4-12*u^5)*hp
  have h6 : (6:K) ≠ 0 := (CharP.cast_eq_zero_iff K 31 _).not.mpr (by decide)
  simpa only [mul_eq_zero, sub_eq_zero, h6, false_or] using h

set_option maxHeartbeats 1500000 in
private theorem impossible {u v s : K} (hu : u * (6*u^5 - 1) = 0)
    (hv : v * (6*v^5 - 1) = 0) (hs : 5*s^4+1 = 0) (h : 25*(u+v) = 24*s) : False := by
  have he : 5*(25*(u+v))^4 + 24^4 = 0 := by
    rw [h]
    linear_combination 24^4 * hs
  rcases root_list hu with rfl|rfl|rfl|rfl|rfl|rfl <;>
    rcases root_list hv with rfl|rfl|rfl|rfl|rfl|rfl <;>
    norm_num at he <;> revert he <;>
    exact (CharP.cast_eq_zero_iff K 31 _).not.mpr (by decide)

private theorem side {a c u : K} (ha : 5*u*a^4 = 0) (hu : a^5-c^5+6*u^5 = 0) :
    u * (6*u^5-c^5) = 0 := by
  have h5 : (5:K) ≠ 0 := (CharP.cast_eq_zero_iff K 31 _).not.mpr (by decide)
  have h := (mul_eq_zero.mp (show 5*(u*a^4) = 0 by rw [← mul_assoc]; exact ha)).resolve_left h5
  linear_combination u*hu - a*h

theorem gradient_zero (a b c u v s : K)
    (ha : 5*u*a^4 = 0) (hb : 5*v*b^4 = 0)
    (hc : -5*(u+v)*c^4 + s^5 + 5*s*c^4 = 0)
    (hu : a^5-c^5+6*u^5 = 0) (hv : b^5-c^5+6*v^5 = 0)
    (hs : 5*s^4*c+c^5 = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ u = 0 ∧ v = 0 ∧ s = 0 := by
  have h6 : (6:K) ≠ 0 := (CharP.cast_eq_zero_iff K 31 _).not.mpr (by decide)
  have h1 := side ha hu
  have h2 := side hb hv
  by_cases z : c = 0
  · subst c
    simp [h6] at h1 h2
    subst u
    subst v
    simp at hu hv hc
    exact ⟨hu, hv, rfl, rfl, rfl, hc⟩
  have divide (x : K) (hx : x*(6*x^5-c^5) = 0) : x/c * (6*(x/c)^5-1) = 0 := by
    rw [div_pow, ← mul_div_assoc, div_sub_one (pow_ne_zero 5 z), div_mul_div_comm, hx, zero_div]
  have h3 : 5*s^4+c^4 = 0 := by
    apply (mul_eq_zero.mp (show c*(5*s^4+c^4) = 0 by linear_combination hs)).resolve_left z
  have h4 : 25*(u+v) = 24*s := by
    apply sub_eq_zero.mp
    apply (mul_eq_zero.mp (show c^5*(25*(u+v)-24*s) = 0 by
      linear_combination -5*c*hc + s*hs)).resolve_left (pow_ne_zero 5 z)
  exfalso
  apply impossible (s := s/c) (divide u h1) (divide v h2)
  · rw [div_pow, ← mul_div_assoc, div_add_one (pow_ne_zero 4 z), h3, zero_div]
  · rw [← add_div, ← mul_div_assoc, ← mul_div_assoc, h4]

#print axioms gradient_zero
end TateBridge.Sextic

/-! A class invisible to the original two plane tests. The inputs are the
    intersection numbers on the sextic, justified in Specialization.md. -/
namespace TateBridge.Specialization
open Module
variable {K V : Type*} [Field K] [CharZero K] [AddCommGroup V] [Module K V]

theorem third_plane (x y z : V) (p q r : Dual K V)
    (px : p x = 125) (py : p y = -1) (pz : p z = -25)
    (qx : q x = -1) (qy : q y = 125) (qz : q z = 5)
    (rx : r x = -25) (ry : r y = 5) (rz : r z = 125) :
    let t := (651 : K) • z + (130 : K) • x - (25 : K) • y
    p t = 0 ∧ q t = 0 ∧ r t = 78000 ∧ t ≠ 0 := by
  let t := (651 : K) • z + (130 : K) • x - (25 : K) • y
  have hr : r t = 78000 := by norm_num [t, rx, ry, rz]
  refine ⟨by norm_num [px, py, pz], by norm_num [qx, qy, qz], hr, ?_⟩
  intro h
  change t = 0 at h
  rw [h, map_zero] at hr
  norm_num at hr

#print axioms third_plane
end TateBridge.Specialization

/-!
Numerical part of Uniform.md. The geometry supplies the divisibility and
intersection bounds. No claim about cohomology is encoded as an axiom.
-/
namespace TateBridge.Uniform

theorem cost_second {a b d q : ℤ}
    (divB : q^5 ∣ b) (hb : b ≠ 0)
    (hA : 18 * |4*a-2*b| ≤ d) (hB : 18 * |4*b-2*a| ≤ d) :
    36*q^5 ≤ d := by
  have bound : q^5 ≤ |b| := Int.le_of_dvd (abs_pos.mpr hb) (by
      rcases le_total 0 b with u | u
      · rw [abs_of_nonneg u]; exact divB
      · rw [abs_of_nonpos u]; exact dvd_neg.mpr divB)
  have h₁ := le_abs_self (4*a-2*b)
  have h₂ := le_abs_self (4*b-2*a)
  have h₃ := neg_le_abs (4*a-2*b)
  have h₄ := neg_le_abs (4*b-2*a)
  rcases le_total 0 b with h | h
  · rw [abs_of_nonneg h] at bound
    linarith
  · rw [abs_of_nonpos h] at bound
    linarith

theorem cost_first {a b d q : ℤ} (hq : 5 ≤ q)
    (divA : q^3 ∣ a) (divB : q^5 ∣ b) (hit : 4*a-2*b ≠ 0)
    (hA : 18 * |4*a-2*b| ≤ d) (hB : 18 * |4*b-2*a| ≤ d) :
    72*q^3 ≤ d := by
  by_cases hb : b = 0
  · subst b
    have ha : a ≠ 0 := by intro h; apply hit; rw [h]; norm_num
    have bound : q^3 ≤ |a| := Int.le_of_dvd (abs_pos.mpr ha) (by
      rcases le_total 0 a with u | u
      · rw [abs_of_nonneg u]; exact divA
      · rw [abs_of_nonpos u]; exact dvd_neg.mpr divA)
    rw [mul_zero, sub_zero, abs_mul, abs_of_nonneg (by decide : (0:ℤ) ≤ 4)] at hA
    linarith
  · have h2 : 2 ≤ q^2 := by nlinarith
    have h3 : 0 ≤ q^3 := by positivity
    have h5 := mul_le_mul_of_nonneg_left h2 h3
    linarith [cost_second divB hb hA hB]

theorem midpoint_degree (q : ℤ) :
    18 * (2*q^2) * (2*q) = 72*q^3 := by ring

theorem slow_direction (a b : ℤ) :
    (4*a-2*b) + 2*(4*b-2*a) = 6*b := by ring

/-- The lower bound exceeds any proposed integer ceiling. -/
theorem escapes (ceiling : ℕ) :
    ∃ n : ℕ, 1 ≤ n ∧ ceiling < 72*((5:ℕ)^n)^3 := by
  refine ⟨ceiling + 1, by omega, ?_⟩
  have e : ceiling+1 < (5:ℕ)^(ceiling+1) := Nat.lt_pow_self (by decide)
  set q := (5:ℕ)^(ceiling+1)
  have h : q ≤ q^3 := by simpa using Nat.pow_le_pow_right (by omega : 0 < q) (by decide : 1 ≤ 3)
  omega

/-- A base-Q digit below Q can be recovered uniquely. -/
private theorem unpack {q a b x y : ℕ} (ha : a < q) (hb : b < q)
    (he : a + q*x = b + q*y) : a = b ∧ x = y := by
  have h := congrArg (· % q) he
  simp only [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at h
  subst b
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left (by omega : 0 < q) (Nat.add_left_cancel he)⟩

/-- Different bounded monomials stay different after the spaced
    Frobenius substitution with exponents (1,Q²,Q³,Q⁴). -/
theorem separated {q a b c d e f g h : ℕ}
    (ha : a < q) (hb : b < q) (hc : c < q)
    (he : e < q) (hf : f < q) (hg : g < q)
    (same : a+b*q^2+c*q^3+d*q^4 = e+f*q^2+g*q^3+h*q^4) :
    a = e ∧ b = f ∧ c = g ∧ d = h := by
  have eq : a+q*(q*(b+q*(c+q*d))) = e+q*(q*(f+q*(g+q*h))) := by
    calc
      _ = a+b*q^2+c*q^3+d*q^4 := by ring
      _ = _ := same
      _ = _ := by ring
  obtain ⟨h1,h2⟩ := unpack ha he eq
  obtain ⟨h3,h4⟩ := unpack hb hf (Nat.eq_of_mul_eq_mul_left (by omega : 0 < q) h2)
  exact ⟨h1,h3,unpack hc hg h4⟩

#print axioms cost_second
#print axioms cost_first
#print axioms midpoint_degree
#print axioms slow_direction
#print axioms escapes
#print axioms separated
end TateBridge.Uniform
