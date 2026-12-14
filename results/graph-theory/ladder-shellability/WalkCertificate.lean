import Mathlib.Data.Int.Basic

/-! Generic soundness theorem for a finite-state longest-weight check.
This file does not certify the particular Python state tables or the shelling. -/
namespace LadderCertificates

variable {State : Type}

inductive Walk (edge : State → State → ℤ → Prop) :
    State → State → ℤ → Prop
  | nil (s : State) : Walk edge s s 0
  | step {a b c : State} {u v : ℤ} :
      edge a b u → Walk edge b c v → Walk edge a c (u+v)

theorem weightBound {edge : State → State → ℤ → Prop}
    (pot : State → ℤ)
    (localBound : ∀ a b w, edge a b w → w ≤ pot b - pot a)
    {a b w} (path : Walk edge a b w) :
    w ≤ pot b - pot a := by
  induction path with
  | nil s => simp
  | step e _ ih =>
    have h := localBound _ _ _ e
    omega

/-- If every accepting path has certificate bound minus one or lower,
a witness that needs nonnegative weight cannot reach an accepting state. -/
theorem noNonnegativeWitness {edge : State → State → ℤ → Prop}
    (pot : State → ℤ)
    (localBound : ∀ a b w, edge a b w → w ≤ pot b - pot a)
    {a b w} (acceptBound : pot b - pot a ≤ -1)
    (path : Walk edge a b w) : ¬ 0 ≤ w := by
  have h := weightBound pot localBound path
  omega

#print axioms weightBound
#print axioms noNonnegativeWitness
end LadderCertificates
