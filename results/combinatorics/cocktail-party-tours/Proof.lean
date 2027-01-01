import Std

namespace PartyTours
set_option maxHeartbeats 2000000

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

def residues0 : Ledger := [(2147482681, 1985980529), (2147480791, 1976953532), (2147480161, 646739373), (2147479531, 509280634)]

theorem reconstruct0 (x : Nat) (bound : x ≤ 14 * 2^84 * 6^13)
    (checked : agrees x residues0 = true) : x = 7352380526301003554304357120 :=
  unique bound checked (by decide +kernel) (by decide +kernel) (by decide +kernel)

def residues1 : Ledger := [(2147478481, 229317053), (2147477851, 127946510), (2147476381, 862450333), (2147475541, 1832845515)]

theorem reconstruct1 (x : Nat) (bound : x ≤ 14 * 2^84 * 6^13)
    (checked : agrees x residues1 = true) : x = 7352380526301003554304357120 :=
  unique bound checked (by decide +kernel) (by decide +kernel) (by decide +kernel)

theorem tourCount : 7352380526301003554304357120 * 120^14 =
    28 * 33713775414669118108173802845884179808256000000000000000 := by decide +kernel

#print axioms span_divides
#print axioms unique
#print axioms reconstruct0
#print axioms reconstruct1
#print axioms tourCount

end PartyTours
