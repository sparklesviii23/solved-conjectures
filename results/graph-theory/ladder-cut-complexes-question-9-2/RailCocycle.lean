import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Abel

/-! Supporting lemmas for Question 9.2. The finite complex and the
homotopy classification itself are treated in PROOF.md. -/
namespace LadderQuestion92

def rail {n : ℕ} (twist : Bool) (x y : Fin (n+1) × Bool) : Prop :=
  (y.1.val = x.1.val + 1 ∧ y.2 = x.2) ∨
    (x.1.val = n ∧ y.1.val = 0 ∧ y.2 = (if twist then !x.2 else x.2))

abbrev Reach {n : ℕ} (twist : Bool) :=
  Relation.EqvGen (@rail n twist)

def site {n : ℕ} (i : ℕ) (hi : i < n+1) (r : Bool) : Fin (n+1) × Bool :=
  (⟨i,hi⟩,r)

theorem same_row {n : ℕ} (twist r : Bool) (i : ℕ) (hi : i < n+1) :
    Reach twist (site 0 (by omega) r) (site i hi r) := by
  induction i with
  | zero => exact Relation.EqvGen.refl _
  | succ i ih =>
    exact Relation.EqvGen.trans _ _ _ (ih (by omega))
      (Relation.EqvGen.rel _ _ (Or.inl ⟨rfl,rfl⟩))

theorem untwisted_iff {n : ℕ} (x y : Fin (n+1) × Bool) :
    Reach false x y ↔ x.2 = y.2 := by
  constructor
  · intro h
    induction h with
    | rel _ _ h =>
      rcases h with h | h
      · exact h.2.symm
      · exact h.2.2.symm
    | refl => rfl
    | symm _ _ _ h => exact h.symm
    | trans _ _ _ _ _ h k => exact h.trans k
  · rintro h
    rcases x with ⟨⟨i,hi⟩,r⟩
    rcases y with ⟨⟨j,hj⟩,s⟩
    change r = s at h
    subst s
    exact Relation.EqvGen.trans _ _ _ (Relation.EqvGen.symm _ _ (same_row false r i hi))
      (same_row false r j hj)

theorem twisted_connected {n : ℕ} (x y : Fin (n+1) × Bool) :
    Reach true x y := by
  have flip (r : Bool) : @Reach n true (site 0 (by omega) r) (site 0 (by omega) (!r)) :=
    Relation.EqvGen.trans _ _ _ (same_row true r n (by omega))
      (Relation.EqvGen.rel _ _ (Or.inr ⟨rfl,rfl,rfl⟩))
  rcases x with ⟨⟨i,hi⟩,r⟩
  rcases y with ⟨⟨j,hj⟩,s⟩
  have base : @Reach n true (site 0 (by omega) r) (site 0 (by omega) s) := by
    cases r <;> cases s
    · exact Relation.EqvGen.refl _
    · exact flip false
    · exact flip true
    · exact Relation.EqvGen.refl _
  exact Relation.EqvGen.trans _ _ _ (Relation.EqvGen.symm _ _ (same_row true r i hi))
    (Relation.EqvGen.trans _ _ _ base (same_row true s j hj))

section Cocycle

variable {V A : Type*} [AddCommGroup A]

def along (f : V → V → A) (u : V) : List V → A
  | [] => 0
  | v :: vs => f u v + along f v vs

theorem along_diff (g : V → A) (u : V) (vs : List V) :
    along (fun a b => g b - g a) u vs = g (vs.getLastD u) - g u := by
  induction vs generalizing u with
  | nil => simp [along]
  | cons v vs ih =>
    rw [along, ih]
    cases vs <;> simp [List.getLastD]

theorem along_sub (f g : V → V → A) (u : V) (vs : List V) :
    along (fun a b => f a b - g a b) u vs = along f u vs - along g u vs := by
  induction vs generalizing u with
  | nil => simp [along]
  | cons v vs ih => simp only [along, ih]; abel

def T (c : V → V → V → A) (u v x y : V) : A :=
  c u v y - c u v x + (c x y v - c x y u)

theorem closed_pair (c : V → V → V → A) (u x : V) (vs ys : List V)
    (hu : vs.getLastD u = u) (hx : ys.getLastD x = x) :
    along (fun a b => along (T c a b) x ys) u vs = 0 := by
  have inner (a b : V) :
      along (T c a b) x ys = along (fun i j => c i j b - c i j a) x ys := by
    have split (z : V) (zs : List V) :
        along (T c a b) z zs =
          along (fun i j => c a b j - c a b i) z zs +
            along (fun i j => c i j b - c i j a) z zs := by
      induction zs generalizing z with
      | nil => simp [along]
      | cons d ds ih => simp only [along, ih, T]; abel
    rw [split, along_diff, hx, sub_self, zero_add]
  have separated (a b : V) : along (T c a b) x ys =
      along (fun i j => c i j b) x ys - along (fun i j => c i j a) x ys :=
    (inner a b).trans (along_sub (fun i j => c i j b) (fun i j => c i j a) x ys)
  simp_rw [separated]
  rw [along_diff, hu, sub_self]

end Cocycle
end LadderQuestion92

#print axioms LadderQuestion92.untwisted_iff
#print axioms LadderQuestion92.twisted_connected
#print axioms LadderQuestion92.closed_pair
