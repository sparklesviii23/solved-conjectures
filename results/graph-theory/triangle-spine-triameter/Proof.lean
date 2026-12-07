import Std
namespace TriangleSpineTriameter

set_option maxRecDepth 4096

def V : List Nat := List.range 13
def E : List (Nat × Nat) :=
  [(0,8),(0,9),(1,11),(2,5),(2,6),(3,7),(3,10),(4,12),
   (5,6),(5,12),(6,8),(7,10),(7,11),(8,9),(9,10)]
def adj (u v : Nat) : Bool := E.contains (u,v) || E.contains (v,u)
def ns (v : Nat) : List Nat := V.filter (adj v)
def same (a b : List Nat) : Bool :=
  a.length == b.length && b.all (fun v => (a.filter (· == v)).length == 1)
def peo : List Nat := [0,1,2,3,4,11,7,10,9,8,6,5,12]
def outside : List Nat := [5,6,7,8,9,10,11,12]
def S : List Nat := [0,1,2,3,4]

def laterClique (p : List Nat) : Bool :=
  (p.zipIdx).all fun (v,i) =>
    let ns := (p.drop (i+1)).filter (adj v)
    ns.all fun x => ns.all fun y => x == y || adj x y

theorem class_certificate :
    same peo V = true ∧ laterClique peo = true ∧
    (V.all fun v => (ns v).all fun x => (ns v).all fun y => (ns v).all fun z =>
      x == y || x == z || y == z || adj x y || adj x z || adj y z) = true := by decide

def outOrder : List Nat := [5,6,12,8,9,10,7,11]
theorem outer_certificate :
    same outOrder outside = true ∧ (S ++ outside) = V ∧ S.length = 5 ∧
    ((outOrder.zipIdx).all fun (v,i) =>
      i == 0 || (outOrder.take i).any (adj v)) = true ∧
    (outside.all fun v => S.any (adj v)) = true := by decide

def p : Nat → Nat := fun v => [5,0,7,3,9,7,6,2,5,4,3,1,8][v]!
def q : Nat → Nat := fun v => [3,3,5,0,7,5,4,1,3,2,1,2,6][v]!
def lipschitz (f : Nat → Nat) : Bool :=
  E.all fun (u,v) => f u <= f v + 1 && f v <= f u + 1

theorem distance_lower_certificate :
    lipschitz p = true ∧ lipschitz q = true ∧
    p 1 = 0 ∧ p 3 = 3 ∧ p 4 = 9 ∧ q 3 = 0 ∧ q 4 = 7 ∧
    2 * S.length + 7 < p 3 + p 4 + q 4 := by decide

end TriangleSpineTriameter
