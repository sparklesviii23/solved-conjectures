import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace SquareGrid

abbrev Ledger := List (Nat × Nat)

def agrees (x : Nat) : Ledger → Bool
  | [] => true
  | (p,v) :: ps => (x % p == v) && agrees x ps

def span : Ledger → Nat
  | [] => 1
  | (p,_) :: ps => Nat.lcm p (span ps)

theorem span_divides {x y : Nat} {ps : Ledger}
    (hx : agrees x ps = true) (hy : agrees y ps = true) :
    span ps ∣ x - y := by
  induction ps with
  | nil => exact Nat.one_dvd _
  | cons pair ps ih =>
    rcases pair with ⟨p,v⟩
    simp only [agrees, Bool.and_eq_true, beq_iff_eq] at hx hy
    exact Nat.lcm_dvd
      (Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq (hx.1.trans hy.1.symm)))
      (ih hx.2 hy.2)

theorem unique {x y top : Nat} {ps : Ledger} (hx : x ≤ top)
    (rx : agrees x ps = true) (hy : y ≤ top) (ry : agrees y ps = true)
    (large : top < span ps) : x = y := by
  have a := Nat.eq_zero_of_dvd_of_lt (span_divides rx ry) (by omega)
  have b := Nat.eq_zero_of_dvd_of_lt (span_divides ry rx) (by omega)
  omega

set_option maxHeartbeats 2000000
set_option maxRecDepth 8192

def hardResidues : Ledger := [
  (2147483647, 1739718477),
  (2147483629, 1767294037),
  (2147483587, 591030182),
  (2147483579, 797317237),
  (2147483563, 402559084),
  (2147483549, 1485414544),
  (2147483543, 1435240752),
  (2147483497, 1045885411),
  (2147483489, 1772512575),
  (2147483477, 687053866),
  (2147483423, 1817215759),
  (2147483399, 371406191),
  (2147483353, 1689558539),
  (2147483323, 340867166),
  (2147483269, 1368102395),
  (2147483249, 1617231503),
  (2147483237, 1599885490),
  (2147483179, 1008251662),
  (2147483171, 580659364),
  (2147483137, 1626433286),
  (2147483123, 1632683013),
  (2147483077, 150296310),
  (2147483069, 1796521741),
  (2147483059, 571893305),
  (2147483053, 1322432867),
  (2147483033, 1976637855),
  (2147483029, 1976641238),
  (2147482951, 1130820171),
  (2147482949, 38601145),
  (2147482943, 776363315),
  (2147482937, 1662008295)]

def hardCount : Nat :=
  3266829399239105497973045961584412496703153805898024408588073766781485334542834396449882872084604840304325580926779409525443681962945544157178109524780040883579049292487939716703821349623638847355363826306433268940959970760948760656750577257317096255605511205158536448562517148471040922

theorem hardUnique (x : Nat) (bound : x ≤ 1875094376927236030219469005663921788960929224570002297220917118542198928 ^ 4)
    (check : agrees x hardResidues = true) : x = hardCount :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

#print axioms hardUnique

end SquareGrid
