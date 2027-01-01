import Std

namespace MagicBorder

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

/- k high labels. hi k bounds the sum of their indices.
   lo k bounds it below. Complementation exchanges k and 14-k. -/
def hi (k : Nat) := k*(51-k)/2
def lo (k : Nat) := k*(k-1)/2

theorem obstruction : ∀ k : Fin 15, 7 < k.val →
    hi k.val < lo (14-k.val) + (k.val-7)*195 := by decide +kernel

theorem balance (k x y : Nat) (hk : k ≤ 14)
    (hx : lo k ≤ x ∧ x ≤ hi k)
    (hy : lo (14-k) ≤ y ∧ y ≤ hi (14-k))
    (hedge : k*195 + y = 7*195 + x) : k = 7 := by
  by_cases h : k > 7
  · have t := obstruction ⟨k,by omega⟩ h
    change hi k < lo (14-k) + (k-7)*195 at t
    omega
  by_cases l : k < 7
  · have t := obstruction ⟨14-k,by omega⟩ (by show 7 < 14-k; omega)
    change hi (14-k) < lo (14-(14-k)) + (14-k-7)*195 at t
    rw [show 14-(14-k) = k by omega] at t
    omega
  omega

theorem reduceCorners : 245011658328 = 2 * 122505829164 := by decide

end MagicBorder

#print axioms MagicBorder.obstruction
#print axioms MagicBorder.balance
#print axioms MagicBorder.reduceCorners
