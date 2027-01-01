import Std

namespace Quet

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

/- Images of the eight even positions, put in increasing order. -/
theorem slack (a b c d e f g h : Nat)
    (ha : 1 ≤ a) (hb : a+2 ≤ b) (hc : b+2 ≤ c) (hd : c+2 ≤ d)
    (he : d+2 ≤ e) (hf : e+2 ≤ f) (hg : f+2 ≤ g) (hh : g+2 ≤ h)
    (ht : h ≤ 16) :
    (a-1)+(b-a-2)+(c-b-2)+(d-c-2)+(e-d-2)+(f-e-2)+(g-f-2)+(h-g-2)+(16-h) = 1 := by
  omega

def allowed (xs : List Nat) : Bool :=
  (List.range 16).all fun i => !(xs.contains i && xs.contains (i+1))

def evenRows (cut : Nat) : List Nat :=
  (List.range 8).map fun i => 2*i+1+(if i < cut then 0 else 1)

theorem ninePatterns :
    let rows := (List.range 9).map evenRows
    rows.Nodup ∧ rows.all allowed = true := by decide +kernel

def byFirst : List Nat := [678228, 941207, 1149458, 829517, 855316, 1207262, 847606, 835158, 1080458, 1016252, 749164, 1287593, 777894, 861143, 1360800, 557786]
theorem orderSixteen : byFirst.sum = 15034842 := by decide

end Quet

#print axioms Quet.slack
#print axioms Quet.ninePatterns
#print axioms Quet.orderSixteen
