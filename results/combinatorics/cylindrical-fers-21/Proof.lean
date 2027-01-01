import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace CylindricalFers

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

def fers21mod31 : Ledger := [
  (2147483647, 1407377996),
  (2147483645, 301054420),
  (2147483643, 985916186),
  (2147483641, 1284685309),
  (2147483639, 1041509769),
  (2147483633, 2107323569),
  (2147483629, 1317318320),
  (2147483627, 1054730413),
  (2147483623, 1559711024),
  (2147483621, 410253491),
  (2147483617, 790354785),
  (2147483609, 860737278),
  (2147483603, 1207350104),
  (2147483599, 1112472040),
  (2147483593, 2098066596)]

theorem fers21mod31_unique (x : Nat)
    (bound : x ≤ 5678427533559428832416592249125035424637823130369672345949142181098744438385921275985867583701277855943457200048954515105739075223552)
    (check : agrees x fers21mod31 = true) :
    x = 85822903755968656625316551669096537942984302359943673991405853052840024151216800 := by
  exact unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

def fers21mod63 : Ledger := [
  (9223372036854775807, 7177958008811433115),
  (9223372036854775805, 2737675488584823250),
  (9223372036854775803, 2611127931733425377),
  (9223372036854775801, 7316412257553827325),
  (9223372036854775799, 8148253348492394940),
  (9223372036854775789, 9318566380770292),
  (9223372036854775787, 6927279627316871844),
  (9223372036854775783, 2094260195878087753)]

theorem fers21mod63_unique (x : Nat)
    (bound : x ≤ 5678427533559428832416592249125035424637823130369672345949142181098744438385921275985867583701277855943457200048954515105739075223552)
    (check : agrees x fers21mod63 = true) :
    x = 85822903755968656625316551669096537942984302359943673991405853052840024151216800 := by
  exact unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

#print axioms fers21mod31_unique
#print axioms fers21mod63_unique

end CylindricalFers
