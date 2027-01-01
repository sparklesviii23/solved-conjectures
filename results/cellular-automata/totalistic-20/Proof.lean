import Std

/- The finite computation supplies one row per period, recording the
   numbers of quotient and labelled cycles of that period. -/
namespace Totalistic20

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

def data24 : List Band := [
  ⟨1, 4, 41⟩,
  ⟨2, 16, 110⟩,
  ⟨4, 149, 2710⟩,
  ⟨5, 1, 12⟩,
  ⟨8, 3642, 66888⟩,
  ⟨16, 5, 120⟩,
  ⟨19, 1, 24⟩,
  ⟨24, 6, 50⟩,
  ⟨216, 2, 2⟩]

def data25 : List Band := [
  ⟨1, 3, 51⟩,
  ⟨2, 3, 75⟩,
  ⟨4, 3, 75⟩,
  ⟨25, 2, 2⟩,
  ⟨53, 1, 25⟩,
  ⟨225, 2, 2⟩]

def data26 : List Band := [
  ⟨1, 4, 66⟩,
  ⟨2, 7, 131⟩,
  ⟨4, 3, 78⟩,
  ⟨6, 1, 13⟩,
  ⟨8, 1, 26⟩,
  ⟨9, 1, 13⟩,
  ⟨18, 29, 741⟩,
  ⟨19, 1, 26⟩,
  ⟨26, 2, 2⟩,
  ⟨91, 2, 2⟩,
  ⟨143, 2, 2⟩,
  ⟨234, 2, 2⟩]

def data27 : List Band := [
  ⟨1, 4, 82⟩,
  ⟨2, 8, 192⟩,
  ⟨4, 3, 81⟩,
  ⟨7, 1, 9⟩,
  ⟨22, 1, 9⟩,
  ⟨27, 2, 2⟩,
  ⟨243, 2, 2⟩]

def data28 : List Band := [
  ⟨1, 6, 103⟩,
  ⟨2, 13, 257⟩,
  ⟨4, 3, 84⟩,
  ⟨14, 22, 56⟩,
  ⟨15, 1, 28⟩,
  ⟨28, 126, 594⟩,
  ⟨42, 2, 8⟩,
  ⟨168, 2, 2⟩,
  ⟨252, 2, 2⟩]

def data29 : List Band := [
  ⟨1, 5, 117⟩,
  ⟨2, 11, 319⟩,
  ⟨4, 3, 87⟩,
  ⟨6, 1, 29⟩,
  ⟨14, 1, 29⟩,
  ⟨29, 4, 4⟩,
  ⟨40, 1, 29⟩,
  ⟨48, 1, 29⟩,
  ⟨261, 2, 2⟩,
  ⟨290, 2, 2⟩]

def data30 : List Band := [
  ⟨1, 6, 136⟩,
  ⟨2, 22, 418⟩,
  ⟨4, 3, 90⟩,
  ⟨10, 1, 30⟩,
  ⟨15, 2, 2⟩,
  ⟨30, 18, 38⟩,
  ⟨50, 2, 6⟩,
  ⟨55, 2, 6⟩,
  ⟨60, 2, 2⟩,
  ⟨75, 2, 4⟩,
  ⟨270, 2, 2⟩,
  ⟨330, 2, 4⟩]

def data31 : List Band := [
  ⟨1, 6, 156⟩,
  ⟨2, 15, 465⟩,
  ⟨4, 3, 93⟩,
  ⟨6, 1, 31⟩,
  ⟨22, 1, 31⟩,
  ⟨30, 1, 31⟩,
  ⟨31, 6, 6⟩,
  ⟨62, 2, 2⟩,
  ⟨279, 2, 2⟩]

def data32 : List Band := [
  ⟨1, 8, 181⟩,
  ⟨2, 21, 549⟩,
  ⟨4, 9, 136⟩,
  ⟨8, 55, 752⟩,
  ⟨10, 1, 16⟩,
  ⟨16, 1152, 29378⟩,
  ⟨22, 1, 32⟩,
  ⟨26, 1, 8⟩,
  ⟨32, 6, 6⟩,
  ⟨36, 2, 16⟩,
  ⟨64, 2, 2⟩,
  ⟨288, 2, 2⟩]

theorem necklaceCounts :
    sumFixed 24 = 24 * 699252 ∧
    sumFixed 25 = 25 * 1342184 ∧
    sumFixed 26 = 26 * 2581428 ∧
    sumFixed 27 = 27 * 4971068 ∧
    sumFixed 28 = 28 * 9587580 ∧
    sumFixed 29 = 29 * 18512792 ∧
    sumFixed 30 = 30 * 35792568 ∧
    sumFixed 31 = 31 * 69273668 ∧
    sumFixed 32 = 32 * 134219796 := by
  decide +kernel

theorem cycleData :
    (ordered 24 0 data24 = true ∧ data24.length = 9 ∧
     totals data24 = (3826, 69957, 550273)) ∧
    (ordered 25 0 data25 = true ∧ data25.length = 6 ∧
     totals data25 = (14, 230, 2326)) ∧
    (ordered 26 0 data26 = true ∧ data26.length = 12 ∧
     totals data26 = (55, 1102, 15863)) ∧
    (ordered 27 0 data27 = true ∧ data27.length = 7 ∧
     totals data27 = (21, 377, 1591)) ∧
    (ordered 28 0 data28 = true ∧ data28.length = 9 ∧
     totals data28 = (177, 1134, 19965)) ∧
    (ordered 29 0 data29 = true ∧ data29.length = 10 ∧
     totals data29 = (31, 647, 5453)) ∧
    (ordered 30 0 data30 = true ∧ data30.length = 12 ∧
     totals data30 = (64, 738, 5712)) ∧
    (ordered 31 0 data31 = true ∧ data31.length = 9 ∧
     totals data31 = (37, 817, 4124)) ∧
    (ordered 32 0 data32 = true ∧ data32.length = 12 ∧
     totals data32 = (1260, 31078, 480431)) := by
  decide +kernel

theorem periodMaxima :
    reaches data24 216 = true ∧
    reaches data25 225 = true ∧
    reaches data26 234 = true ∧
    reaches data27 243 = true ∧
    reaches data28 252 = true ∧
    reaches data29 290 = true ∧
    reaches data30 330 = true ∧
    reaches data31 279 = true ∧
    reaches data32 288 = true := by
  decide +kernel

#print axioms necklaceCounts
#print axioms cycleData
#print axioms periodMaxima

end Totalistic20
