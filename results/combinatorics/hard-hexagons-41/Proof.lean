import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace HardHexagons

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

def triangleResidues : Ledger := [
  (2147483647, 1356474129),
  (2147483629, 1406177420),
  (2147483587, 703198652),
  (2147483579, 961604002),
  (2147483563, 678981566),
  (2147483549, 869811902),
  (2147483543, 1739128213),
  (2147483497, 1205144882),
  (2147483489, 1039138973),
  (2147483477, 1212143553),
  (2147483423, 456483317),
  (2147483399, 1249340329),
  (2147483353, 457071903),
  (2147483323, 1003683867),
  (2147483269, 1690892834)]

def triangleCount : Nat :=
  43788234088423320815940886401168460548860380938324018372723506751259743332525060555645232617970560367137680787554968969822797554

theorem triangleUnique (x : Nat) (bound : x ≤ 43128734868728759732177228362983646007805350143316692609628166393492392639713173807759187796449840239360082182539803733482 * 433494437)
    (check : agrees x triangleResidues = true) : x = triangleCount :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

end HardHexagons

#print axioms HardHexagons.triangleUnique
