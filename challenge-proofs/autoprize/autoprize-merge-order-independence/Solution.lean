import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro a b c
  unfold Autoprize.PRaftCommitMono7Join
  exact ⟨Nat.max_assoc a b c, Nat.max_self a⟩

#print axioms solution
