import Std

namespace ColoringGap

-- The remaining graph argument must supply these three forbidden triples.
def Between (u v w : Nat) : Prop :=
  (u < v ∧ v < w) ∨ (w < v ∧ v < u)

theorem suffixContradiction (k z : Nat) (hk : 0 < k)
    (a c : Nat → Nat) (palette : ∀ j, j ≤ k → c j < k)
    (az : ∀ i, i < k → a i ≠ z)
    (ax : ∀ i, i < k → a i ≠ c (i+1))
    (xx : ∀ i, i < k → c i ≠ c (i+1))
    (sameSide : ∀ i, i < k → ¬ Between (a 0) z (a i))
    (pure : ∀ i, i < k → ¬ Between z (a i) (c (i+1)))
    (boundary : ∀ i, i < k → ¬ Between (a i) (c (i+1)) (c i)) :
    False := by
  have step (i : Nat) (hi : i < k) :
      (z < a 0 → c (i+1) < c i) ∧ (a 0 < z → c i < c (i+1)) := by
    have h₁ := sameSide i hi
    have h₂ := pure i hi
    have h₃ := boundary i hi
    unfold Between at h₁ h₂ h₃
    have := az i hi
    have := ax i hi
    have := xx i hi
    omega
  have bound (j : Nat) (hj : j ≤ k) :
      (z < a 0 → c j + j ≤ c 0) ∧ (a 0 < z → j ≤ c j) := by
    induction j with
    | zero => simp
    | succ i ih =>
      have := ih (by omega)
      have := step i (by omega)
      omega
  have := bound k (by omega)
  have := palette 0 (by omega)
  have := palette k (by omega)
  have := az 0 hk
  omega

-- One copy of the suffix construction. Anchor 0 starts at path vertex 1.
inductive Site where
  | path (j : Nat)
  | anchor (i : Nat)
  | hub
  deriving DecidableEq

def adjacent : Site → Site → Prop
  | .path i, .path j => i+1 = j ∨ j+1 = i
  | .anchor i, .path j | .path j, .anchor i => i < j
  | .anchor _, .hub | .hub, .anchor _ => True
  | _, _ => False

def valid (k : Nat) : Site → Prop
  | .path j => j ≤ k
  | .anchor i => i < k
  | .hub => True

def privateSite : Site → Prop
  | .path _ => False
  | _ => True

theorem copyObstruction (k : Nat) (hk : 0 < k) (c : Site → Fin k)
    (proper : ∀ u v, valid k u → valid k v → adjacent u v → c u ≠ c v) :
    ∃ u v w, valid k u ∧ valid k v ∧ valid k w ∧
      adjacent u v ∧ adjacent v w ∧ ¬adjacent u w ∧ u ≠ w ∧
      (privateSite u ∨ privateSite w) ∧ Between (c u).val (c v).val (c w).val := by
  apply Classical.byContradiction
  intro avoid
  apply suffixContradiction k (c .hub).val hk
    (fun i => (c (.anchor i)).val) (fun j => (c (.path j)).val)
  · exact fun j _ => (c (.path j)).isLt
  · intro i hi he
    exact proper (.anchor i) .hub hi (show valid k .hub from trivial)
      (show adjacent (.anchor i) .hub from trivial) (Fin.ext he)
  · intro i hi he
    exact proper (.anchor i) (.path (i+1)) hi (by exact hi)
      (by exact Nat.lt_succ_self i) (Fin.ext he)
  · intro i hi he
    exact proper (.path i) (.path (i+1)) (by exact Nat.le_of_lt hi) (by exact hi)
      (Or.inl rfl) (Fin.ext he)
  · intro i hi h
    have diff : (0 : Nat) ≠ i := by
      intro e
      subst i
      unfold Between at h
      omega
    exact avoid ⟨.anchor 0, .hub, .anchor i, hk, trivial, hi, trivial, trivial,
      id, (by simpa using diff), Or.inl trivial, h⟩
  · intro i hi h
    exact avoid ⟨.hub, .anchor i, .path (i+1), trivial, hi, hi, trivial,
      Nat.lt_succ_self _, id, (by simp), Or.inl trivial, h⟩
  · intro i hi h
    exact avoid ⟨.anchor i, .path (i+1), .path i, hi, hi, Nat.le_of_lt hi,
      Nat.lt_succ_self _, Or.inr rfl, Nat.lt_irrefl _, (by simp), Or.inl trivial, h⟩

end ColoringGap
