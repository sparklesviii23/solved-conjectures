import Std

/- The finite computation supplies one row per period, recording the
   numbers of quotient and labelled cycles of that period. -/
namespace Rule54

structure Band where
  period : Nat
  quotient : Nat
  labelled : Nat

def ordered (n : Nat) (prev : Nat) : List Band → Bool
  | [] => true
  | b :: rest => (prev < b.period) && (0 < b.quotient) &&
      (b.quotient ≤ b.labelled) && (b.labelled ≤ n * b.quotient) &&
      ordered n b.period rest

def totals (bs : List Band) : Nat × Nat × Nat :=
  ((bs.map Band.quotient).sum, (bs.map Band.labelled).sum,
   (bs.map (fun b => b.period * b.labelled)).sum)

def sumFixed (n : Nat) : Nat :=
  ((List.range n).map (fun i => 2 ^ Nat.gcd n i)).sum

def reaches (bs : List Band) (p : Nat) : Bool :=
  (bs.map Band.period).contains p && bs.all (fun b => b.period ≤ p)

set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

def data37 : List Band := [
  ⟨1, 1, 1⟩,
  ⟨4, 2039, 75443⟩,
  ⟨14, 1, 37⟩,
  ⟨111, 132, 132⟩,
  ⟨259, 2, 2⟩,
  ⟨333, 2, 2⟩,
  ⟨1147, 2, 2⟩,
  ⟨1221, 10, 10⟩,
  ⟨1517, 56, 56⟩,
  ⟨1591, 28, 28⟩,
  ⟨2072, 8, 8⟩,
  ⟨2146, 14, 14⟩,
  ⟨2590, 2, 2⟩,
  ⟨7363, 2, 2⟩]

theorem necklaceCounts :
    sumFixed 37 = 37 * 3714566312 := by
  decide +kernel

theorem cycleData :
    (ordered 37 0 data37 = true ∧ data37.length = 14 ∧
     totals data37 = (2299, 75739, 528657)) := by
  decide +kernel

theorem periodMaxima :
    reaches data37 7363 = true := by
  decide +kernel

#print axioms necklaceCounts
#print axioms cycleData
#print axioms periodMaxima

end Rule54
