import Std

/- The counts and the residues are supplied by finite transfer calculations.
   These lemmas establish uniqueness of the integer satisfying the supplied
   bounds and checks, independently of the Python CRT reconstruction. -/
namespace ConnectedPartitions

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

def gridCount : Nat :=
  4369608833708093108806919582081093164331017658881782038990345887750961523349816

def forward : Ledger :=
  [(2^320, 0x0000000000000025bc96f4c4e1a93686878546b64ebbc9e4d9a2ff0fd0b5cae3ff0aa7d821205938)]

def reflected : Ledger := [
  (2^63-1,3827328473853381923),
  (2^62-1,263531723160152692),
  (2^61-1,1971969352709214822),
  (2^59-1,209368874315961936),
  (2^55-1,31330002703547973),
  (2^53-1,3270114128739703)]

theorem forwardUnique (x : Nat) (bound : x ≤ 2^312)
    (check : agrees x forward = true) : x = gridCount :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

theorem reflectedUnique (x : Nat) (bound : x ≤ 2^312)
    (check : agrees x reflected = true) : x = gridCount :=
  unique bound check (by decide +kernel) (by decide +kernel) (by decide +kernel)

#print axioms forwardUnique
#print axioms reflectedUnique

end ConnectedPartitions
