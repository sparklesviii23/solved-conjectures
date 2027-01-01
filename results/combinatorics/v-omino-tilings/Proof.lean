import Std

/- The transfer supplies a disjoint count by the number of tails.
   These checks reconstruct the final integer from the supplied parts. -/
namespace VOminoes

def parts : List Nat := [
  0x00000000000000020da4e64b126a8e45,
  0x000000000000000e11376eeb1205fb14,
  0x00000000000000264267de4730813215,
  0x0000000000000034c44673abdd72a2f4,
  0x00000000000000272d8938ae1ff06112,
  0x000000000000000f674471fd1d120f8f,
  0x0000000000000002f82f6a0970d03d80,
  0x00000000000000003dad3f8dfccb6d28,
  0x000000000000000001932de45f91e286,
  0x000000000000000000019c21a239bb31,
  0x000000000000000000000005b88139a5,
  0x00000000000000000000000000000001,
  0x00000000000000000000000000000000]

theorem reconstruct : parts.length = 13 ∧
    parts.sum = 3042688701839256277256 := by
  decide +kernel

theorem totalFromParts (f : Nat → Nat)
    (hparts : (List.range 13).map f = parts) :
    ((List.range 13).map f).sum = 3042688701839256277256 := by
  rw [hparts]
  exact reconstruct.2

#print axioms reconstruct
#print axioms totalFromParts

end VOminoes
