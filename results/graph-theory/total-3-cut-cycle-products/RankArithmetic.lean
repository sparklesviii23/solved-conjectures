import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Exact rank arithmetic from the written proof. This file does not
formalize the complexes, their homology, or the homotopy equivalences. -/
namespace TotalThreeCut

def pairs (v : ℚ) : ℚ := v * (v - 1) / 2

def rankFormula (q e v h4 h5 : ℚ) : ℚ :=
  q^2 * pairs e - q*e*(v-2) + pairs (v-1) - q*(h4+h5)

/-- The relative generator term J cancels from the rank computation. -/
theorem rankCancellation (q e v h4 h5 J : ℚ) :
    (q^2*pairs e-q*J-q*h4) - (q*e*(v-2)-q*J) + pairs (v-1)-q*h5
      = rankFormula q e v h4 h5 := by
  unfold rankFormula
  ring

theorem oneColor (e v h4 h5 : ℚ) :
    rankFormula 1 e v h4 h5 = pairs (e-v+2) - (h4+h5) := by
  unfold rankFormula pairs
  ring

theorem pathProduct (n m s4 s5 : ℚ) :
    rankFormula 1 (n*(2*m-1)) (n*m) (n*(m-1)+m*s4) (m*s5)
      = pairs (n*(m-1)+2) - n*(m-1) - m*(s4+s5) := by
  rw [oneColor]
  unfold pairs
  ring

theorem cycleThree (n : ℚ) : rankFormula 3 n n 0 0 = 2*n^2+1 := by
  unfold rankFormula pairs
  ring

theorem trianglePath (m : ℚ) : rankFormula 3 (m-1) m 0 0 = 4*pairs (m-1) := by
  unfold rankFormula pairs
  ring

example : rankFormula 3 6 6 0 0 = 73 := by norm_num [rankFormula, pairs]

#print axioms rankCancellation
#print axioms pathProduct
end TotalThreeCut
