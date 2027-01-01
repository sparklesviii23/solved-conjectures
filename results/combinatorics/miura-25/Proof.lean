import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace Miura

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

def count : Nat := 14652458200758939228055239744737982156944258184223353430620768390307883806150651143561258668136526396204767241575041907380

def foldResidues : Ledger := [
  (2147483647, 1614435724),
  (2147483645, 25624130),
  (2147483643, 590198462),
  (2147483641, 1827190996),
  (2147483639, 257291454),
  (2147483633, 723323712),
  (2147483629, 998917261),
  (2147483627, 1852234967),
  (2147483623, 945444425),
  (2147483621, 606323474),
  (2147483617, 1566487271),
  (2147483609, 1707222566),
  (2147483603, 605149187),
  (2147483599, 1158792187),
  (2147483593, 2016978439),
  (2147483591, 1781907736),
  (2147483587, 455945699),
  (2147483581, 156352188),
  (2147483579, 542690024),
  (2147483573, 1995619626),
  (2147483567, 1196382357)]

theorem foldUnique (x : Nat) (bound : x ≤ 2 ^ 624)
    (check : agrees x foldResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)


def directResidues : Ledger := [
  (9223372036854775801, 3360559830454452771),
  (9223372036854775787, 778372328515528761),
  (9223372036854775783, 7325543410034339584),
  (9223372036854775781, 5546385073588707768),
  (9223372036854775777, 1062476672687210579),
  (9223372036854775769, 3389535148288522384),
  (9223372036854775763, 4984147076376363315),
  (9223372036854775757, 3237144245930179559),
  (9223372036854775753, 6827321739591202147),
  (9223372036854775747, 104689265015707374)]

theorem directUnique (x : Nat) (bound : x ≤ 2 ^ 624)
    (check : agrees x directResidues = true) : x = count :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)


end Miura

#print axioms Miura.foldUnique
#print axioms Miura.directUnique
