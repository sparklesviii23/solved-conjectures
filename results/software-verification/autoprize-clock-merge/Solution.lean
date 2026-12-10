import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro lp ll rp rl
  change lp ≤ max lp rp ∧ rp ≤ max lp rp ∧ ll < max ll rl + 1 ∧ rl < max ll rl + 1
  exact ⟨Nat.le_max_left .., Nat.le_max_right ..,
    Nat.lt_succ_of_le (Nat.le_max_left ..), Nat.lt_succ_of_le (Nat.le_max_right ..)⟩

#print axioms solution
