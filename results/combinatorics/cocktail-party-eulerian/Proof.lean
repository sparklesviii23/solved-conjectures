import Std

namespace BalancedParty
set_option maxHeartbeats 2000000

def matching : Nat → Nat
  | 0 => 1
  | n+1 => (2*n+1)*matching n

/- Reversal pairs the orientations. The identities assume the weighted
   counts computed by the all-matchings recurrence. -/
theorem fixed8 (y : Nat) (sum : y * matching 8 = 1345961889710886562356120278400) :
    y = 664008529599233636662656 :=
  Nat.eq_of_mul_eq_mul_right (show 0 < matching 8 by decide +kernel)
    (sum.trans (by decide +kernel))

theorem fixed9 (y : Nat) (sum : y * matching 9 = 1521548671864952012090015186891242531200) :
    y = 44154789926557161417812838922624 :=
  Nat.eq_of_mul_eq_mul_right (show 0 < matching 9 by decide +kernel)
    (sum.trans (by decide +kernel))

#print axioms fixed8
#print axioms fixed9

end BalancedParty
