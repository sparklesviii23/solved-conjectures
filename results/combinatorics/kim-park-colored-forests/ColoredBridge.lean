import Mathlib.Tactic.NormNum

/-! Exact finite recurrence bridge and arithmetic for Conjecture 4.2.
The contour proof and the interpretation of the recurrences are written proofs. -/
namespace KimPark

def addMultiples (N n value : Nat) (a : Array Nat) : Array Nat := Id.run do
  let mut out := a
  for i in [1:N/n+1] do
    let j := i*n
    out := out.set! j (out[j]! + value)
  return out

def convolution (n : Nat) (a b : Array Nat) : Nat := Id.run do
  let mut acc := 0
  for i in [1:n+1] do
    acc := acc + a[i]! * b[n-i]!
  return acc

/-- Palette size zero represents unrestricted occupancy. -/
def coloredCounts (m N : Nat) : Array Nat × Array Nat × Bool := Id.run do
  let seed := #[1] ++ Array.replicate N 0
  let mut f := seed
  let mut a := seed
  let mut S := Array.replicate (m+1) seed
  let mut sigma := Array.replicate (N+1) 0
  let mut tau := sigma
  let mut exact := true
  for n in [1:N+1] do
    sigma := addMultiples N n (n*a[n-1]!) sigma
    let nf := convolution n sigma f
    exact := exact && nf % n == 0
    f := f.set! n (nf/n)
    if m == 0 then
      tau := addMultiples N n (n*f[n]!) tau
      let na := convolution n tau a
      exact := exact && na % n == 0
      a := a.set! n (na/n)
    else
      S := S.set! 1 f
      for j in [2:m+1] do
        let mut acc := 0
        for i in [1:j+1] do
          let row := S[j-i]!
          for d in [0:n/i+1] do
            acc := acc + f[d]! * row[n-i*d]!
        exact := exact && acc % j == 0
        let row := S[j]!
        S := S.set! j (row.set! n (acc/j))
      a := S[m]!
  return (f,a,exact)

def checkColoredBridge : Bool := Id.run do
  let (fu,au,ok) := coloredCounts 0 639
  let mut passed := ok
  for m in [3:8] do
    let (f,a,exact) := coloredCounts m 639
    let lo := if m == 7 then fu else f
    let hi := if m == 7 then au else a
    passed := passed && exact
    for k in [0:640] do
      passed := passed && decide (hi[k]! < 3*f[k]!)
      if 11 ≤ k then
        passed := passed && decide (2*lo[k]! < a[k]!)
  return passed

set_option maxHeartbeats 0 in
theorem coloredBridge : checkColoredBridge = true := by native_decide

set_option exponentiation.threshold 1500 in
theorem squaredTailBase : 4500^2 * 640^3 * 243^1280 < (250:Nat)^1280 := by decide

#print axioms coloredBridge
#print axioms squaredTailBase
end KimPark
