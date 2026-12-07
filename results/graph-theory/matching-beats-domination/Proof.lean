import Std
namespace MatchingBeatsDomination

def V : List Nat := List.range 10
def E : List (Nat × Nat) :=
  [(0,1),(1,5),(5,2),(2,4),(4,9),(9,8),(0,3),(1,6),(4,7)]
def adj (u v : Nat) : Bool := E.contains (u,v) || E.contains (v,u)
def M : List (Nat × Nat) := [(0,3),(1,6),(5,2),(4,7),(9,8)]
def S : List Nat := [0,1,4,9]
def ns (v : Nat) : List Nat := V.filter (adj v)
def same (a b : List Nat) : Bool :=
  a.length == b.length && b.all (fun v => (a.filter (· == v)).length == 1)

-- Every vertex except the root has an edge to an earlier vertex in this order.
def treeOrder : List Nat := [0,1,3,5,6,2,4,7,9,8]
theorem tree_certificate :
    same treeOrder V = true ∧ E.length = 9 ∧
    ((treeOrder.zipIdx).all fun (v,i) =>
      i == 0 || (treeOrder.take i).any (adj v)) = true ∧
    (V.all fun v => (ns v).length <= 3) = true := by decide

theorem matching_certificate :
    (M.all fun (u,v) => adj u v) = true ∧
    same (M.flatMap fun (u,v) => [u,v]) V = true ∧ M.length = 5 := by decide

theorem domination_certificate :
    (V.all fun v => S.any (adj v)) = true ∧ S.length = 4 ∧
    ns 3 = [0] ∧ ns 6 = [1] ∧ ns 7 = [4] ∧ ns 8 = [9] := by decide

end MatchingBeatsDomination
