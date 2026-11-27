import Expanded

namespace ColoringGap

variable {k M : Nat}

def forward : Vertex k M → Vertex k M → Prop
  | .path i, .path j => i.val+1 = j.val
  | .anchor i _, .path j => i.val < j.val
  | .anchor _ _, .hub _ => True
  | _, _ => False

instance (x y : Vertex k M) : Decidable (forward x y) := by
  cases x <;> cases y <;> unfold forward <;> infer_instance

private def trace : Vertex k M → Vertex k M → Nat → Prop
  | .path i, .path j, n => i.val+n = j.val
  | .anchor i _, .path j, _ => i.val < j.val
  | .anchor _ _, .hub _, _ => True
  | .anchor i s, .anchor j t, n => i = j ∧ s = t ∧ n = 0
  | .hub s, .hub t, n => s = t ∧ n = 0
  | _, _, _ => False

private theorem walkTrace {x y : Vertex k M} {n} (h : Walk forward x y n) :
    trace x y n := by
  induction h with
  | nil x => cases x <;> simp [trace]
  | @step x y z n step _ tail =>
    cases x <;> cases y <;> cases z <;> simp_all [trace,forward] <;> omega

def corePair : Vertex k M → Vertex k M → Bool
  | .path _, .path _ => true
  | _, _ => false

theorem forwardDistanceBound (x y : Vertex k M) :
    distance forward x y ≤ (if forward x y then 1 else 0) +
      (if corePair x y then k else 0) := by
  classical
  by_cases arc : forward x y
  · have walk : Walk forward x y 1 := .step arc (.nil y)
    have := (distanceSpec forward walk).2
    simp [arc]
    omega
  · simp only [arc, ↓reduceIte, Nat.zero_add]
    by_cases reach : ∃ n, Walk forward x y n
    · have h := walkTrace ((distanceSpec forward reach.choose_spec).1)
      cases x <;> cases y <;> simp_all [trace,forward,corePair] <;> first | omega | exact Nat.eq_zero_of_le_zero (distanceSpec forward (.nil _)).2
    · simp [distance, reach]

end ColoringGap
