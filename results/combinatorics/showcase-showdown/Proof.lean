import Std
/- Lean 4.19.0, core/Std only. A second, integer-interval implementation;
the real-analysis bridge (Taylor tail, probability model, intermediate value)
is in README.md, not formalized here. No native_decide or sorry. -/

namespace Showcase
def scale : Int := 1000000000000
structure Box where
  l : Int
  h : Int
  deriving Repr
def pp (x : Int) : Box := ⟨x, x⟩
def hundredthsOfPercent (x : Int) : Box := pp (x * (scale / 10000))
def hull (a b : Box) : Box := ⟨a.l, b.h⟩
instance : OfNat Box n where ofNat := pp (n * scale)
instance : Add Box where add x y := ⟨x.l + y.l, x.h + y.h⟩
instance : Sub Box where sub x y := ⟨x.l - y.h, x.h - y.l⟩
def ceilDiv (n k : Int) : Int := -((-n) / k)
instance : Mul Box where mul x y := Id.run do
  let a := x.l*y.l; let b := x.l*y.h
  let c := x.h*y.l; let d := x.h*y.h
  return ⟨min (min a b) (min c d) / scale, ceilDiv (max (max a b) (max c d)) scale⟩
def divPos (x : Box) (k : Int) : Box := ⟨x.l / k, ceilDiv x.h k⟩

/- Tail from index 21 bounded by twice that term, since x <= 1.
The pair is (last term, partial sum including that term). -/
def taylor (x : Box) : Nat → Box × Box
  | 0 => (1, 1)
  | n+1 =>
    let (t,s) := taylor x n
    let u := divPos (t*x) (Int.ofNat (n+1))
    (u,s+u)
def expBox (x : Box) : Box := Id.run do
  let (t,s) := taylor x 20
  let t21 := divPos (t*x) 21
  return ⟨s.l, s.h + 2*t21.h⟩

structure Val where
  f : Box
  g : Box
  w : Box
def val (x y : Box) : Val := Id.run do
  let a := expBox x; let b := expBox y; let d := 1 - y
  let p := 1-a*(1-x); let q := 1-b*d
  let j := (y-x)*(1-a*(1-divPos (x+y) 2))
  let t := d-a*d*d+divPos (a*a*d*d*d) 3
  let k := d-divPos ((a+b)*d*d) 2+divPos (a*b*d*d*d) 3
  return ⟨p*q-q*j-k, (1-a*d)*(1-a*d)-y*p*p-t, q*p*p+b*t⟩

def xl := hundredthsOfPercent 6685
def xr := hundredthsOfPercent 6689
def yl := hundredthsOfPercent 7399
def yr := hundredthsOfPercent 7403
def X := hull xl xr
def Y := hull yl yr

set_option maxRecDepth 100000
set_option maxHeartbeats 0

theorem monotonicity_inputs :
    (expBox X).h < 2*scale ∧ (1 - expBox X * (1-X)).l > 33*scale/100 ∧
    (Y-X).h < 8*scale/100 ∧ (1-Y).h < 27*scale/100 := by decide
theorem four_corners :
    (val xl yr).f.h < -60*scale/1000000 ∧
    (val xr yl).f.l >  46*scale/1000000 ∧
    (val xl yl).g.h < -173*scale/1000000 ∧
    (val xr yr).g.l >  204*scale/1000000 := by decide
theorem payoff_enclosures :
    (val X Y).w.l > 37070*scale/100000 ∧
    (val (hundredthsOfPercent 5000) Y).w.h < 35968*scale/100000 := by decide
theorem each_gain_margin :
    (37070:Nat) - 35968 = 2*551 := by decide
end Showcase
