import Std

/- The transfer supplies a disjoint count by the number of anchors.
   These checks reconstruct the final integer from the supplied parts. -/
namespace Staircase

def parts : List Nat := [
  0x00000000000004145a6d52bcdbd3f5365f67253bf853063e,
  0x0000000000001cb7cc4946321ca8aa700edcab3e04eab7d0,
  0x0000000000004f2736880115f552d04cb9af970dd61a898e,
  0x0000000000006c3e50c9fa57d4d427756d06dab54e32d6b0,
  0x0000000000004cd0d08a2867c89e6da666856d89fabada63,
  0x0000000000001afd1dd60fe0740d4a2c9a1df4a35d216269,
  0x000000000000040c13a9d0d5eed72ef431f83e7e8f41f10e,
  0x000000000000002e45c4f0139be92ec4987a1ee79c68d78a,
  0x0000000000000000294c566b7bd7d05ed4b6a9b6a86227fa]

theorem reconstruct : parts.length = 9 ∧
    parts.sum = 28592607555320950560020781182019447473589162 := by
  decide +kernel

theorem totalFromParts (f : Nat → Nat)
    (hparts : (List.range 9).map f = parts) :
    ((List.range 9).map f).sum = 28592607555320950560020781182019447473589162 := by
  rw [hparts]
  exact reconstruct.2

#print axioms reconstruct
#print axioms totalFromParts

end Staircase
