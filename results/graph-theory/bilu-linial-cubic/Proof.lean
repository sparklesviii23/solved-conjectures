import Lean

namespace BiluLinialReplay

def treeResponse : Nat → Rat
  | 0 => 1 / 4
  | h + 1 => 1 / (4 - 4 * treeResponse h)

abbrev Matrix4 := Fin 4 → Fin 4 → Rat

def diagonal (i : Fin 4) : Rat :=
  if i = 1 then 2 else 2 - treeResponse 62

def adjacency (positive : Bool) (i j : Fin 4) : Rat :=
  if i = j then 0
  else if i = 1 ∨ j = 1 then 1
  else if i.val ≥ 2 ∧ j.val ≥ 2 then if positive then 1 else -1
  else 0

def indices : List (Fin 4) := [0, 1, 2, 3]

def seedMatrix (positive : Bool) : Matrix4 := fun i j =>
  (if i = j then 2 * diagonal i else 0) -
    (indices.map fun k => adjacency positive i k * adjacency positive k j / diagonal k).sum

def eliminate (m : Matrix4) (k : Fin 4) : Matrix4 := fun i j =>
  m i j - m i k * m k j / m k k

def pivots (m : Matrix4) : List Rat :=
  let m1 := eliminate m 0
  let m2 := eliminate m1 1
  let m3 := eliminate m2 2
  [m 0 0, m1 1 1, m2 2 2, m3 3 3]

def rootInverse (m : Matrix4) : Rat :=
  let m1 := eliminate m 3
  let m2 := eliminate m1 2
  let m3 := eliminate m2 1
  1 / m3 0 0

def threshold : Nat → Rat
  | 0 => 65 / 64
  | n + 1 => 1 / (2 - threshold n)

theorem treeCertificate :
    treeResponse 62 = 63 / 128 ∧
    (List.range 63).all (fun h => decide (0 < 4 - 4 * treeResponse h)) = true := by
  decide +kernel

def seedCheck (positive : Bool) : Prop :=
  (pivots (seedMatrix positive)).all (fun p => decide (0 < p)) = true ∧
  2 * rootInverse (seedMatrix positive) = 140300416 / 138131009

theorem seedCertificate : seedCheck false ∧ seedCheck true := by
  unfold seedCheck
  decide +kernel

theorem amplificationCertificate :
    (65 : Rat) / 64 < 140300416 / 138131009 ∧
    (List.range 61).all (fun j => decide (threshold j < 2)) = true ∧
    3 * threshold 61 = 4 := by
  decide +kernel

#print axioms treeCertificate
#print axioms seedCertificate
#print axioms amplificationCertificate

end BiluLinialReplay
