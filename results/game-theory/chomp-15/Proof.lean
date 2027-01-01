import Std

set_option maxHeartbeats 3000000
set_option maxRecDepth 8192

namespace Chomp

/- Values of the 224 legal first moves, computed independently
   from the two finite recurrences. The poisoned move is omitted. -/
def options : List Nat := [
  14, 22, 32, 34, 20, 57, 68, 76, 59, 69, 35, 111, 120, 127,
  14, 0, 20, 26, 42, 47, 56, 65, 29, 89, 81, 101, 92, 87, 124,
  22, 20, 1, 43, 27, 59, 64, 75, 71, 86, 95, 105, 107, 115, 128,
  32, 26, 43, 2, 25, 62, 48, 66, 49, 82, 96, 107, 78, 90, 125,
  34, 42, 27, 25, 3, 15, 46, 69, 40, 70, 63, 88, 104, 114, 118,
  20, 47, 59, 62, 15, 4, 12, 44, 79, 85, 84, 98, 30, 116, 112,
  57, 56, 64, 48, 46, 12, 5, 30, 89, 60, 98, 51, 87, 109, 53,
  68, 65, 75, 66, 69, 44, 30, 6, 50, 7, 35, 33, 90, 112, 61,
  76, 29, 71, 49, 40, 79, 89, 50, 7, 24, 67, 73, 13, 93, 106,
  59, 89, 86, 82, 70, 85, 60, 7, 24, 28, 58, 31, 99, 72, 103,
  69, 81, 95, 96, 63, 84, 98, 35, 67, 58, 11, 9, 41, 74, 91,
  35, 101, 105, 107, 88, 98, 51, 33, 73, 31, 9, 8, 36, 38, 17,
  111, 92, 107, 78, 104, 30, 87, 90, 13, 99, 41, 36, 17, 21, 37,
  120, 87, 115, 90, 114, 116, 109, 112, 93, 72, 74, 38, 21, 10, 19,
  127, 124, 128, 125, 118, 112, 53, 61, 106, 103, 91, 17, 37, 19, 16]

def IsMex (xs : List Nat) (k : Nat) : Prop :=
  k ∉ xs ∧ ∀ j, j < k → j ∈ xs

theorem firstMoveMex : options.length = 224 ∧ IsMex options 18 := by
  refine ⟨by decide +kernel, by decide +kernel, ?_⟩
  have check : (List.range 18).all (fun j => options.contains j) = true := by
    decide +kernel
  intro j hj
  exact List.contains_iff_mem.mp ((List.all_eq_true.mp check) j (List.mem_range.mpr hj))

theorem squareValue (g : Nat) (hg : IsMex options g) : g = 18 := by
  have h := firstMoveMex.2
  rcases Nat.lt_trichotomy g 18 with lt | eq | gt
  · exact False.elim (hg.1 (h.2 g lt))
  · exact eq
  · exact False.elim (h.1 (hg.2 18 gt))

#print axioms firstMoveMex
#print axioms squareValue

end Chomp
