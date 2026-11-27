import Std

namespace ChordalMaximum

abbrev Rel (n : Nat) := Fin n → Fin n → Prop

def Walk {n : Nat} (r : Rel n) (u v : Fin n) (k : Nat) : Prop :=
  ∃ f : Fin (k + 1) → Fin n, f 0 = u ∧ f (Fin.last k) = v ∧
    ∀ i : Fin k, r (f i.castSucc) (f i.succ)

def Reach {n : Nat} (r : Rel n) (u v : Fin n) := ∃ k, Walk r u v k

noncomputable def distance {n : Nat} (r : Rel n) (u v : Fin n) : Nat := by
  classical
  exact ((List.range n).find? (fun k => decide (Walk r u v k))).getD 0

noncomputable def wiener {n : Nat} (r : Rel n) : Nat :=
  ((List.finRange n).map fun u =>
    ((List.finRange n).map fun v => distance r u v).sum).sum

def Orients {n : Nat} (g d : Rel n) :=
  (∀ u v, g u v ↔ d u v ∨ d v u) ∧ ∀ u v, d u v → ¬ d v u

def TwoConnected {n : Nat} (g : Rel n) :=
  3 ≤ n ∧ ∀ z u v, u ≠ z → v ≠ z →
    Reach (fun a b => a ≠ z ∧ b ≠ z ∧ g a b) u v

-- A rank gives a perfect elimination ordering.
def Chordal {n : Nat} (g : Rel n) :=
  ∃ rank : Fin n → Fin n, (∀ u v, rank u = rank v → u = v) ∧
    ∀ u v w, v ≠ w → rank u < rank v → rank u < rank w →
      g u v → g u w → g v w

def Conjecture18 : Prop :=
  ∀ n (g : Rel n), (∀ u, ¬ g u u) → (∀ u v, g u v → g v u) →
    TwoConnected g → Chordal g → ∃ d, Orients g d ∧
      (∀ u v, Reach d u v) ∧ ∀ e, Orients g e → wiener e ≤ wiener d

end ChordalMaximum
