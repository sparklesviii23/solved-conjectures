import Spec
import Std

theorem solution : Autoprize.Statement := by
  have gen (n active : Nat) : Autoprize.PShutdownInflight6Drain n active = active - n := by
    induction n generalizing active with
    | zero => simp [Autoprize.PShutdownInflight6Drain]
    | succ n ih =>
      rw [Autoprize.PShutdownInflight6Drain, ih]
      omega
  intro n
  rw [gen, Nat.sub_self]

#print axioms solution
