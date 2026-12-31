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

def monomerResidues : Ledger := [
  (2147483647, 1047582141),
  (2147483629, 141373670),
  (2147483587, 867502279),
  (2147483579, 1161206911),
  (2147483563, 364627564),
  (2147483549, 1014551387),
  (2147483543, 685899544),
  (2147483497, 406017995),
  (2147483489, 1250395213),
  (2147483477, 71387603),
  (2147483423, 1606739945),
  (2147483399, 1491494599),
  (2147483353, 1395460321),
  (2147483323, 935050661),
  (2147483269, 276711471),
  (2147483249, 240977776),
  (2147483237, 357760316),
  (2147483179, 423149866),
  (2147483171, 3097334),
  (2147483137, 1626859151),
  (2147483123, 1307538057),
  (2147483077, 1012572214),
  (2147483069, 1171330090),
  (2147483059, 302926379),
  (2147483053, 119164284),
  (2147483033, 317330746),
  (2147483029, 524907350),
  (2147482951, 1979310061),
  (2147482949, 1762785664),
  (2147482943, 1635010761),
  (2147482937, 713329276),
  (2147482921, 169061606),
  (2147482877, 1626063334)]

def monomerCount : Nat :=
  9317531262573264386906327675180903744254955132020287717172779927359345403014051112753639628317974316866599018495466558510230109070193360879259068337150061130251390448666666043904313136805928545871543410161508484294047601543747251870400480

theorem monomerUnique (x : Nat) (bound : x ≤ 5 ^ 421)
    (check : agrees x monomerResidues = true) : x = monomerCount :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

#print axioms monomerUnique

end SquareGrid
