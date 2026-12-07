import Std
namespace CompassRoseSinks

abbrev Cell := Fin 3 × Fin 3
def arrows (B : Bool) (x : Cell) : Int × Int :=
  if x = (0,0) then (1,1)
  else if x = (0,2) then (-1,0)
  else if x = (0,1) then (if B then (-1,0) else (0,1))
  else if x = (1,0) ∨ x = (1,1) then (0,-1)
  else if x = (1,2) then (if B then (-1,0) else (0,1))
  else (1,0)
def edge (B : Bool) (x y : Cell) : Bool :=
  [1,2].any fun (k : Int) =>
    let (a,b) := arrows B x
    decide ((y.1.val : Int) = x.1.val + k*a ∧ (y.2.val : Int) = x.2.val + k*b)
def swap (x : Cell) : Cell :=
  if x = (0,1) then (1,2) else if x = (1,2) then (0,1) else x
def cells : List Cell := (List.finRange 3).flatMap fun i => (List.finRange 3).map fun j => (i,j)
def degree (B : Bool) (x : Cell) : Nat := (cells.filter (edge B x)).length
def edges (B : Bool) : Nat := (cells.map (degree B)).sum

theorem swap_is_iso : ∀ i j k l : Fin 3, edge false (i,j) (k,l) =
    edge true (swap (i,j)) (swap (k,l)) := by decide
theorem swap_involution : ∀ i j : Fin 3, swap (swap (i,j)) = (i,j) := by decide
theorem root_data : swap (0,0) = (0,0) ∧ swap (1,1) = (1,1) ∧
    edge false (0,0) (1,1) = true ∧ edge true (0,0) (1,1) = true := by decide
theorem degrees_obstruct : degree true (1,2) = 1 ∧ degree false (1,2) = 0 ∧
    degree false (2,1) = 0 ∧ edges true = 4 ∧ edges false = 4 := by decide

#print axioms swap_is_iso
#print axioms swap_involution
#print axioms root_data
#print axioms degrees_obstruct
end CompassRoseSinks
