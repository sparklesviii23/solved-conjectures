import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! A sufficient certificate for the finite-representation question.
No assertion about the existence of certificates for unbounded levels.
-/
namespace Sync261

def weight (k : ℕ) : ℚ := (k : ℚ) / 2^k

def Ends (k r H : ℕ) : Prop :=
  ∃ S : Finset ℕ, H ∈ S ∧ (∀ j ∈ S, k < j ∧ j ≤ H) ∧
    ∑ j ∈ S, weight j = (r : ℚ) / 2^k

lemma skip {k r H : ℕ} (h : Ends (k+1) (2*r) H) : Ends k r H := by
  obtain ⟨S, hH, hS, he⟩ := h
  refine ⟨S, hH, fun j hj => ⟨Nat.lt_of_succ_lt (hS j hj).1, (hS j hj).2⟩, ?_⟩
  rw [he, pow_succ]
  push_cast
  ring

lemma take {k r a H : ℕ} (eq : 2*r = a+(k+1)) (h : Ends (k+1) a H) :
    Ends k r H := by
  obtain ⟨S, hH, hS, he⟩ := h
  have hn : k+1 ∉ S := fun u => (Nat.lt_irrefl _) (hS _ u).1
  refine ⟨insert (k+1) S, Finset.mem_insert_of_mem hH, ?_, ?_⟩
  · intro j hj
    rcases Finset.mem_insert.mp hj with rfl | hs
    · exact ⟨by omega, (hS _ hH).1.le⟩
    · exact ⟨Nat.lt_of_succ_lt (hS j hs).1, (hS j hs).2⟩
  · have eq' : (2:ℚ)*r = (a:ℚ)+(↑k+1) := by exact_mod_cast eq
    rw [Finset.sum_insert hn, he, weight, pow_succ]
    push_cast
    field_simp
    linarith

lemma last {k d : ℕ} (hd : 2*d=k+1) : Ends k d (k+1) := by
  refine ⟨{k+1}, by simp, by simp, ?_⟩
  have eq : (2:ℚ)*d = (k:ℚ)+1 := by exact_mod_cast hd
  rw [Finset.sum_singleton, weight, pow_succ]
  push_cast
  field_simp
  linarith

def folded (k d : ℕ) := min (2*d) (k+3-2*d)

def Test : ℕ → ℕ → ℕ → Bool → Bool
  | 0,k,d,seen => seen && decide (2*d=k+1)
  | t+1,k,d,seen =>
    Test t (k+1) (folded k d) (seen || decide (2*d=k+2))

def One (k d H : ℕ) := Ends k d H ∨ Ends k (k+2-d) H
def Both (k d H : ℕ) := Ends k d H ∧ Ends k (k+2-d) H

lemma fold_bounds {k d : ℕ} (dpos : 1 ≤ d) (dle : 2*d ≤ k+2) :
    1 ≤ folded k d ∧ 2 * folded k d ≤ (k+1)+2 := by
  unfold folded
  omega

lemma lift_one {k d H : ℕ} (dle : 2*d ≤ k+2)
    (h : One (k+1) (folded k d) H) : One k d H := by
  have he : Ends (k+1) (2*d) H ∨ Ends (k+1) (k+3-2*d) H := by
    unfold One folded at h
    rcases le_total (2*d) (k+3-2*d) with h' | h'
    · rw [min_eq_left h'] at h
      exact h
    · rw [min_eq_right h', show k+1+2-(k+3-2*d) = 2*d by omega] at h
      exact h.symm
  rcases he with hs | ht
  · exact Or.inl (skip hs)
  · exact Or.inr (take (by omega) ht)

lemma lift_both {k d H : ℕ} (dle : 2*d ≤ k+2)
    (h : Both (k+1) (folded k d) H) : Both k d H := by
  have he : Ends (k+1) (2*d) H ∧ Ends (k+1) (k+3-2*d) H := by
    unfold Both folded at h
    rcases le_total (2*d) (k+3-2*d) with h' | h'
    · rw [min_eq_left h'] at h
      exact h
    · rw [min_eq_right h', show k+1+2-(k+3-2*d) = 2*d by omega] at h
      exact h.symm
  exact ⟨skip he.1, take (by omega) he.2⟩

theorem test_sound (t k d : ℕ) (seen : Bool) (dpos : 1 ≤ d) (dle : 2*d ≤ k+2)
    (h : Test t k d seen = true) :
    One k d (k+t+1) ∧ (seen = false → Both k d (k+t+1)) := by
  induction t generalizing k d seen with
  | zero =>
    simp [Test] at h
    exact ⟨Or.inl (last h.2), fun hf => by simp [hf] at h⟩
  | succ t ih =>
    rw [show k+t.succ+1 = (k+1)+t+1 by omega]
    obtain ⟨a,b⟩ := fold_bounds dpos dle
    rw [Test] at h
    obtain ⟨ho,hb⟩ := ih _ _ _ a b h
    have one := lift_one dle ho
    refine ⟨one, fun hf => ?_⟩
    by_cases mid : 2*d = k+2
    · unfold One at one
      unfold Both
      rw [show k+2-d=d by omega] at one ⊢
      exact ⟨one.elim id id, one.elim id id⟩
    · exact lift_both dle (hb (by simp [hf,mid]))

def Covered (k H : ℕ) := ∀ r, 1 ≤ r → r ≤ k+1 → Ends k r H

lemma covered_prev {k H : ℕ} (h : Covered (k+1) H) : Covered k H := by
  intro r hr hr'
  by_cases small : 2*r ≤ k+1
  · exact skip (h _ (by omega) (by omega))
  · exact take (a := 2*r-(k+1)) (by omega) (h _ (by omega) (by omega))

theorem covered_earlier {n k H : ℕ} (hn : n ≤ k) (h : Covered k H) : Covered n H := by
  induction k with
  | zero =>
    obtain rfl : n = 0 := by omega
    exact h
  | succ k ih =>
    by_cases he : n = k+1
    · exact he.symm ▸ h
    · exact ih (by omega) (covered_prev h)

theorem covered_of_test {k t : ℕ}
    (h : ∀ d, 1 ≤ d → 2*d ≤ k+2 → Test t k d false = true) :
    Covered k (k+t+1) := by
  intro r hr hr'
  let d := min r (k+2-r)
  have dp : 1 ≤ d := by unfold d; omega
  have db : 2*d ≤ k+2 := by unfold d; omega
  have ht := (test_sound t k d false dp db (h d dp db)).2 rfl
  rcases (show d = r ∨ k+2-d = r by unfold d; omega) with he | he
  · rw [← he]; exact ht.1
  · rw [← he]; exact ht.2

lemma weight_step {k : ℕ} (h : 2 ≤ k) : weight (k+1) < weight k := by
  have hk : (2:ℚ) ≤ k := by exact_mod_cast h
  unfold weight
  rw [pow_succ]
  push_cast
  field_simp
  linarith

lemma weight_lt {n H : ℕ} (hn : 2 ≤ n) (h : n < H) : weight H < weight n := by
  induction H with
  | zero => omega
  | succ k ih =>
    have step := weight_step (k := k) (by omega)
    rcases (show n = k ∨ n < k by omega) with he | he
    · exact he.symm ▸ step
    · exact lt_trans step (ih he)

def Represents (n H : ℕ) : Prop :=
  ∃ S : Finset ℕ, H ∈ S ∧ 2 ≤ S.card ∧ (∀ j ∈ S, n < j ∧ j ≤ H) ∧
    ∑ j ∈ S, weight j = weight n

theorem certificate {k t n : ℕ}
    (h : ∀ d, 1 ≤ d → 2*d ≤ k+2 → Test t k d false = true)
    (level : 2 ≤ k) (hn : 1 ≤ n) (hnk : n ≤ k) : Represents n (k+t+1) := by
  let H := k+t+1
  have hH : n < H := by unfold H; omega
  have hw : weight H < weight n := by
    rcases (show n = 1 ∨ 2 ≤ n by omega) with hn' | hn'
    · rw [hn', show weight 1 = weight 2 by norm_num [weight]]
      exact weight_lt (by omega) (by unfold H; omega)
    · exact weight_lt hn' hH
  obtain ⟨S,hm,hs,he⟩ :=
    covered_earlier hnk (covered_of_test h) n hn (by omega)
  change ∑ j ∈ S, weight j = weight n at he
  refine ⟨S,hm,?_,hs,he⟩
  have hp := Finset.card_pos.mpr (show S.Nonempty from ⟨H,hm⟩)
  by_contra! hsmall
  have h1 : S.card = 1 := by omega
  obtain ⟨j,hj⟩ := Finset.card_eq_one.mp h1
  rw [hj, Finset.mem_singleton] at hm
  rw [hj, Finset.sum_singleton, ←hm] at he
  exact ne_of_lt hw he

theorem unbounded_certificates_suffice
    (h : ∀ B : ℕ, ∃ k t : ℕ, B ≤ k ∧
      ∀ d, 1 ≤ d → 2*d ≤ k+2 → Test t k d false = true) :
    ∀ n : ℕ, 1 ≤ n → ∃ H, Represents n H := by
  intro n hn
  obtain ⟨k,t,hk,ht⟩ := h (n+2)
  exact ⟨k+t+1, certificate ht (by omega) hn (by omega)⟩

-- A small closed example checked by kernel reduction.
set_option maxRecDepth 8192 in
set_option maxHeartbeats 3000000 in
theorem example_twenty (n : ℕ) (hn : 1 ≤ n) (hu : n ≤ 20) : Represents n 392 := by
  have check : ∀ i : Fin 11, Test 371 20 (i.val+1) false = true := by decide +kernel
  refine certificate (k := 20) (t := 371) ?_ (by decide) hn hu
  intro d hd hu'
  have eval := check ⟨d-1, by omega⟩
  change Test 371 20 (d-1+1) false = true at eval
  rwa [show d-1+1=d by omega] at eval

#print axioms Sync261.example_twenty
#print axioms Sync261.certificate
#print axioms Sync261.unbounded_certificates_suffice
end Sync261
