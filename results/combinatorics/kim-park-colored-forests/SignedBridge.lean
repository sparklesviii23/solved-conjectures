import Mathlib.Tactic.Ring

/-! The exact signed-case finite bridge for Question 1.1.
This file does not formalize the complex analysis or the counting bijections. -/
namespace KimPark

/-- Count coefficients by the two recurrences in the written proof. -/
def counts (N : Nat) : Array Nat × Array Nat × Bool := Id.run do
  let mut f := #[1]
  let mut t := #[0]
  let mut exact := true
  for j in [1:N+1] do
    let mut twiceT := if j % 2 == 1 then f[(j-1)/2]! else 0
    for i in [0:j] do
      twiceT := twiceT + f[i]! * f[j-1-i]!
    exact := exact && twiceT % 2 == 0
    t := t.push (twiceT / 2)
    let mut jF := 0
    for i in [1:j+1] do
      let mut s := 0
      for d in [1:i+1] do
        if i % d == 0 then s := s + d*t[d]!
      jF := jF + s*f[j-i]!
    exact := exact && jF % j == 0
    f := f.push (jF / j)
  return (f,t,exact)

def det (a : Array Nat) (i : Nat) : Int :=
  (Int.ofNat a[i-1]!) * (Int.ofNat a[i+1]!) - (Int.ofNat a[i]!)^2

def expectedTree (i : Nat) (z : Int) : Bool :=
  if i == 3 then z == -2
  else if i == 5 || i == 7 then z == -21
  else decide (0 < z)

def checkBridge : Bool := Id.run do
  let (f,t,ok) := counts 400
  let mut passed := ok
  for i in [2:400] do
    passed := passed && decide (0 < det f i) && expectedTree i (det t i)
  return passed

set_option maxHeartbeats 0 in
theorem finiteBridge : checkBridge = true := by native_decide

set_option exponentiation.threshold 1000 in
theorem integerTailBounds :
    54*10^6*400^5*13^399 < (15:Nat)^399 ∧
    13*401^5 < (15:Nat)*400^5 := by decide

/-- Ordered rational moments with the displayed pairwise integrand
produce the determinant at the center index. -/
theorem twoPointDet (a b x y : ℚ) :
    (a+b)*(a*x^2+b*y^2) - (a*x+b*y)^2 = a*b*(x-y)^2 := by ring

#print axioms finiteBridge
#print axioms integerTailBounds
end KimPark
