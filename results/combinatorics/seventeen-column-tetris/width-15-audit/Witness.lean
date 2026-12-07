import Std
namespace TetrisWitness

def offsets : Nat → List (Int × Int)
  | 1 => [(0,0),(1,0),(2,0),(1,1)]
  | 2 => [(0,0),(1,-1),(1,0),(2,0)]
  | 3 => [(0,0),(0,1),(0,2),(1,1)]
  | 4 => [(0,0),(1,-1),(1,0),(1,1)]
  | 5 => [(0,0)]
  | _ => []

def check (h : Nat) (words : List String) : Option (Nat × Nat) := do
  let w := words.length
  let mut seen := Array.replicate (h*w) false
  let mut tiles := 0
  let mut holes := 0
  for (word, x) in words.zipIdx do
    for ch in word.toList do
      let d := ch.toNat - '0'.toNat
      if d < 1 || d > 5 then return ← none
      let y ← (List.range h).find? fun y => !seen[x*h+y]!
      for (a,b) in offsets d do
        let cx : Int := Int.ofNat x + a
        let cy : Int := Int.ofNat y + b
        if cx < 0 || cy < 0 || cx ≥ Int.ofNat w || cy ≥ Int.ofNat h then return ← none
        let i := cx.toNat*h+cy.toNat
        if seen[i]! then return ← none
        seen := seen.set! i true
      if d == 5 then holes := holes + 1 else tiles := tiles + 1
    if !(List.range h).all (fun y => seen[x*h+y]!) then return ← none
  return (tiles, holes)

def board15 : List String :=
 ["131313155","2222","444","55","3434343","12","34343","2121","343","121212",
 "3","21215421","","1214342","","2143434","","1434343","2","434343","21",
 "34343","1212","343","212121","3","12154212","","2143421","","1434342","","4343434",""]
def board13 : List String :=
 ["1343432","","2134321","","1213212","","2121521","4","1212","434","21",
 "43432","1","434321","","1343212","","2132121","","1215212","4","2121","434","12","43434",""]

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem board15_check : board15.length = 34 ∧ check 15 board15 = some (126,6) := by native_decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem board13_check : board13.length = 26 ∧ check 13 board13 = some (84,2) := by native_decide

#print axioms board15_check
#print axioms board13_check
end TetrisWitness
