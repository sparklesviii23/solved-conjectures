import Std

namespace Qubit

/- A one-slot basis mode of degree 2k has weight w-2k for 0 ≤ w ≤ 4k.
   Sorted lists of pairs (k,w) encode multisets, with repetition permitted.
   The target is shifted by twice the remaining half-degree. For a suffix
   of cost n the remaining length cannot exceed n. -/
def multiplicity : Nat → Nat → Nat → Nat → Nat → Nat
  | _, 0, _, _, t => if t = 0 then 1 else 0
  | 0, _ + 1, _, _, _ => 0
  | fuel + 1, n + 1, first, low, t =>
    if 4 * (n + 1) < t then 0 else
    ((List.range' first (n + 2 - first)).map fun k =>
      let a := if k = first then low else 0
      ((List.range' a (min (4*k) t + 1 - a)).map fun w =>
        multiplicity fuel (n + 1 - k) k w (t - w)).sum).sum

def weight (n j : Nat) := multiplicity n n 1 0 (2*n + j)
def counts (n : Nat) := (weight n 0, weight n 1)

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

theorem traceCounts :
    (List.range 8).map counts = [(1,0),(1,1),(4,3),(11,10),
      (34,31),(94,91),(263,252),(692,679)] := by
  decide +kernel

theorem fixedDimension :
    (((List.range 8).map counts).map fun t => (t.1 : Int) - t.2).sum = 33 := by
  rw [traceCounts]
  decide

/- A three-bit block gives magnitude three exactly when all bits agree.
   The input is uniform on the 512 nine-bit words. -/
def sq (b : Nat) := if b % 8 = 0 ∨ b % 8 = 7 then 9 else 1
def normSq (bits : Nat) : Nat := sq bits + sq (bits / 8) + sq (bits / 64)

theorem tripleDistribution :
    [3,11,19,27].map (fun x => ((List.range 512).map normSq).count x) =
      [216,216,72,8] := by
  decide +kernel

end Qubit

#print axioms Qubit.traceCounts
#print axioms Qubit.fixedDimension
#print axioms Qubit.tripleDistribution
