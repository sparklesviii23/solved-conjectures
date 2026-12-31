import Std

/- Michel Gaillard's dissection, MondrianPuzzle 13.2, order 67.
   Rectangles are half-open in Cartesian coordinates. -/
namespace Mondrian

structure Tile where
  x : Nat
  y : Nat
  w : Nat
  h : Nat

def witness : List Tile := [
  ⟨0, 0, 4, 55⟩,
  ⟨0, 55, 45, 5⟩,
  ⟨0, 60, 32, 7⟩,
  ⟨4, 0, 5, 44⟩,
  ⟨4, 44, 21, 11⟩,
  ⟨9, 0, 58, 4⟩,
  ⟨9, 4, 10, 23⟩,
  ⟨9, 27, 38, 6⟩,
  ⟨9, 33, 46, 5⟩,
  ⟨9, 38, 36, 6⟩,
  ⟨19, 4, 15, 15⟩,
  ⟨19, 19, 28, 8⟩,
  ⟨25, 44, 20, 11⟩,
  ⟨32, 60, 31, 7⟩,
  ⟨34, 4, 33, 7⟩,
  ⟨34, 11, 29, 8⟩,
  ⟨45, 38, 10, 22⟩,
  ⟨47, 19, 16, 14⟩,
  ⟨55, 33, 8, 27⟩,
  ⟨63, 11, 4, 56⟩]

def area (p : Tile) := p.w * p.h

def legal (p : Tile) : Bool :=
  decide (0 < p.w ∧ 0 < p.h ∧ p.x + p.w ≤ 67 ∧ p.y + p.h ≤ 67 ∧
          216 ≤ area p ∧ area p ≤ 232)

def separate (a b : Tile) : Bool :=
  decide ((a.x + a.w ≤ b.x ∨ b.x + b.w ≤ a.x ∨
           a.y + a.h ≤ b.y ∨ b.y + b.h ≤ a.y) ∧
          (a.w ≠ b.w ∨ a.h ≠ b.h) ∧ (a.w ≠ b.h ∨ a.h ≠ b.w))

def distinctTiles : List Tile → Bool
  | [] => true
  | p :: ps => ps.all (separate p) && distinctTiles ps

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem dissection :
    witness.length = 20 ∧ witness.all legal = true ∧
    distinctTiles witness = true ∧ (witness.map area).sum = 67 * 67 ∧
    216 ∈ witness.map area ∧ 232 ∈ witness.map area := by
  decide +kernel

/-- If a line contains any other tile, it has at least b units to spare. -/
theorem lineGap (length side rest b : Nat)
    (total : length = side + rest) (other : rest = 0 ∨ b ≤ rest) :
    side = length ∨ side + b ≤ length := by
  omega

/-- Two consecutive corner tiles, the upper one extending past the step.
    Their interiors cannot intersect, so the lower tile ends below the step. -/
theorem stepHeight (x y u v w h a b : Nat)
    (right : x < u) (below : v < y) (overhang : u < x + w)
    (disjoint : x + w ≤ u ∨ u + a ≤ x ∨ y + h ≤ v ∨ v + b ≤ y) :
    b ≤ y - v := by
  omega

end Mondrian
#print axioms Mondrian.dissection
#print axioms Mondrian.lineGap
#print axioms Mondrian.stepHeight
