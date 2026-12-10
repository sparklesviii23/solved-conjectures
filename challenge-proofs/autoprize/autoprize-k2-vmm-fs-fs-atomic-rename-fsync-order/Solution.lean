import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  unfold Autoprize.Statement PK2VmmFsFsAtomicRename4CanPublish
  intro p f g h le
  simp only [decide_eq_true_eq] at h ⊢
  exact Nat.le_trans h le

#print axioms solution
