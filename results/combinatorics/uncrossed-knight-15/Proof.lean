import Std

/- Quadrants A B D C, with A sharing an edge with each of B and D.
   A score counts half-moves less endpoints off both internal seams.
   The four small letters are the four seam endpoint counts, and z
   records an endpoint at the center. All variables are integers. -/
namespace Uncrossed

theorem twoHalves (a b d c ab ad bc dc z n : Int)
    (hz : 0 ≤ z)
    (h : a + b + d + c = 2 * n - 2 + ab + ad + bc + dc + z)
    (hab : 0 ≤ ab) (had : 0 ≤ ad) (hbc : 0 ≤ bc) (hdc : 0 ≤ dc) :
    (n - 1 ≤ a + b - ab ∧ n - 1 ≤ a + d - ad) ∨
    (n - 1 ≤ b + a - ab ∧ n - 1 ≤ b + c - bc) ∨
    (n - 1 ≤ d + c - dc ∧ n - 1 ≤ d + a - ad) ∨
    (n - 1 ≤ c + d - dc ∧ n - 1 ≤ c + b - bc) := by
  omega

/- Each bound includes the compatible quarter's internal endpoint cost
   and the shared seam cost. A legal pair survives the threshold. -/
theorem retain (a b seam bound n : Int)
    (heavy : n - 1 ≤ a + b - seam)
    (cap : b - seam ≤ bound) :
    n - 1 - bound ≤ a := by
  omega

/- The two independent bounds for the missing quadrant are both valid
   after restoring the total remaining endpoint budget. -/
theorem lastQuarter (weight e x y z budget left right : Int)
    (cost : e + x + y + z = budget)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (lx : weight - e - x ≤ left)
    (ry : weight - e - y ≤ right) :
    weight ≤ min left right + budget := by
  omega

end Uncrossed
#print axioms Uncrossed.twoHalves
#print axioms Uncrossed.retain
#print axioms Uncrossed.lastQuarter
