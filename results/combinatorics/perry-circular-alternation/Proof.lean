import Std

namespace Perry

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

def fact : Nat → Nat | 0 => 1 | n+1 => (n+1)*fact n
def binom (n k : Nat) := if k ≤ n then fact n / (fact k * fact (n-k)) else 0
def cycles (q e : Nat) :=
  if q = 0 then 2*fact (e-1)
  else fact q * fact (q-1) * fact (2*q+e-1) / fact (2*q-1)
def splits (n q e s : Nat) :=
  if e+s = 0 then (if q = n then 1 else 0)
  else binom (n-q-1) (e+s-1)

def term (n q e : Nat) : Int :=
  let v := ((List.range (min (2*q) (n-q-e)+1)).map fun s =>
    binom (2*q) s * 2^s * splits n q e s).sum
  let t : Int := (binom (2*q+e) e * cycles q e * v : Nat)
  if e % 2 = 0 then t else -t

def signedCount (n : Nat) : Int :=
  n * ((List.range (n+1)).map fun q =>
    ((List.range (n-q+1)).map fun e => term n q e).sum).sum

theorem circularNine : signedCount 9 = 1823469948 := by decide +kernel
theorem circularTen : signedCount 10 = 188617746780 := by decide +kernel

end Perry

#print axioms Perry.circularNine
#print axioms Perry.circularTen
