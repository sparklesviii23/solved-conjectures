import Std

namespace OpenSkolem

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

def chooseTwo (m : Nat) := m*(m-1)/2
def equalLengths (n : Nat) :=
  ((List.range' 1 (n-1)).map fun d => chooseTwo (n-d) - (n-2*d)).sum
def twoArcs (n : Nat) :=
  n*(n-1)*(n-2)*(n-3)/8 - equalLengths n

theorem twoArcProfile : (List.range' 15 5).map twoArcs =
    [3689,4956,6524,8436,10740] := by decide +kernel

/- Grow a sequence by adding an open arc or closing one with unused length.
   A semi-open label d becomes d+1 exactly when it remains open. -/
def descendants : Nat → List Nat → List Nat → Nat
 | 0, _, _ => 1
 | fuel+1, arcs, used =>
   let shift := fun (l : List Nat) => l.map Nat.succ
   descendants fuel (1 :: shift arcs) used +
   (arcs.map fun d => if used.contains d then 0
     else descendants fuel (shift (arcs.erase d)) (d :: used)).sum

theorem smallOrders : (List.range' 1 9).map (fun n => descendants n [] []) =
    [1,2,4,8,20,52,146,430,1306] := by decide +kernel

def byPairs : List Nat := [1, 171, 10740, 319410, 4845556, 37739938, 144841656, 248733038, 157351779, 23104359]

theorem orderNineteen : byPairs[2]? = some (twoArcs 19) ∧
    byPairs.sum = 616946648 := by decide +kernel

end OpenSkolem

#print axioms OpenSkolem.twoArcProfile
#print axioms OpenSkolem.smallOrders
#print axioms OpenSkolem.orderNineteen
