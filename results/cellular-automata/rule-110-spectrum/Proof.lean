import Std

/- The finite computation supplies one row per period, recording the
   numbers of quotient and labelled cycles of that period. -/
namespace Rule110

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

def data35 : List Band := [
  ⟨1, 1, 1⟩,
  ⟨5, 2, 70⟩,
  ⟨7, 15, 525⟩,
  ⟨14, 1, 1⟩,
  ⟨105, 1, 1⟩,
  ⟨350, 21, 21⟩,
  ⟨525, 1, 1⟩,
  ⟨595, 1, 1⟩,
  ⟨1050, 1, 1⟩,
  ⟨2065, 1, 1⟩,
  ⟨2205, 1, 1⟩,
  ⟨3920, 1, 1⟩]

def data36 : List Band := [
  ⟨1, 1, 1⟩,
  ⟨2, 1, 2⟩,
  ⟨3, 1, 3⟩,
  ⟨7, 7, 225⟩,
  ⟨9, 3, 8⟩,
  ⟨18, 1, 2⟩,
  ⟨27, 4, 8⟩,
  ⟨54, 225, 450⟩,
  ⟨60, 3, 18⟩,
  ⟨72, 2, 8⟩,
  ⟨81, 1, 2⟩,
  ⟨162, 1, 2⟩,
  ⟨180, 7, 13⟩,
  ⟨1584, 1, 1⟩]

def data37 : List Band := [
  ⟨1, 1, 1⟩,
  ⟨7, 50, 1850⟩,
  ⟨37, 1, 1⟩,
  ⟨555, 6, 6⟩,
  ⟨1369, 1, 1⟩,
  ⟨4403, 1, 1⟩]

def data38 : List Band := [
  ⟨1, 1, 1⟩,
  ⟨7, 10, 380⟩,
  ⟨19, 1, 2⟩,
  ⟨57, 367, 734⟩,
  ⟨76, 12, 24⟩,
  ⟨95, 4, 8⟩,
  ⟨190, 9, 17⟩,
  ⟨228, 8, 14⟩,
  ⟨285, 10, 19⟩,
  ⟨342, 1, 1⟩,
  ⟨798, 1, 2⟩,
  ⟨1064, 1, 1⟩,
  ⟨2166, 1, 2⟩,
  ⟨6270, 1, 1⟩,
  ⟨10260, 1, 1⟩]

theorem necklaceCounts :
    sumFixed 35 = 35 * 981706832 ∧
    sumFixed 36 = 36 * 1908881900 ∧
    sumFixed 37 = 37 * 3714566312 ∧
    sumFixed 38 = 38 * 7233642930 := by
  decide +kernel

theorem cycleData :
    (ordered 35 0 data35 = true ∧ data35.length = 12 ∧
     totals data35 = (47, 625, 21855)) ∧
    (ordered 36 0 data36 = true ∧ data36.length = 14 ∧
     totals data36 = (258, 743, 32279)) ∧
    (ordered 37 0 data37 = true ∧ data37.length = 6 ∧
     totals data37 = (60, 1860, 22090)) ∧
    (ordered 38 0 data38 = true ∧ data38.length = 15 ∧
     totals data38 = (428, 1207, 82822)) := by
  decide +kernel

theorem periodMaxima :
    reaches data35 3920 = true ∧
    reaches data36 1584 = true ∧
    reaches data37 4403 = true ∧
    reaches data38 10260 = true := by
  decide +kernel

#print axioms necklaceCounts
#print axioms cycleData
#print axioms periodMaxima

end Rule110
