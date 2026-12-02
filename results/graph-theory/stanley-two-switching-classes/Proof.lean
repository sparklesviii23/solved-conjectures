import Std

set_option maxRecDepth 1048576
set_option maxHeartbeats 0

namespace StanleyTwoClasses

def vertices : List Nat := List.range 16
def masks : List Nat := List.range 65536
def m (x : Nat) : Nat := #[0, 2, 3, 1][x]!
def mp (k x : Nat) : Nat := (List.range k).foldl (fun y _ => m y) x
def group : List (Nat × Nat) :=
  (List.range 3).flatMap (fun k => (List.range 4).map (fun s => (k,s)))
def perm (k s v : Nat) : Nat :=
  4 * (if v / 4 < 3 then (v / 4 + k) % 3 else 3) +
    Nat.xor (mp k (v % 4)) s

def seed (b : Bool) (u v : Nat) : Int := Id.run do
  let i := u / 4
  let j := v / 4
  let z := Nat.xor (u % 4) (v % 4)
  if i == j then
    if i == 3 then return if z == 0 then 0 else -1
    let a : Array Int := if b then #[0,1,1,-1] else #[0,1,-1,-1]
    return a[mp (3-i) z]!
  else if i == 3 || j == 3 then
    let c : Array Int := #[1,-1,-1,-1]
    return c[mp (3-min i j) z]!
  else
    let a : Array Int := if b then #[-1,1,-1,-1] else #[-1,-1,1,-1]
    let src := if (i+1)%3 == j then i else j
    return a[mp (3-src) z]!

def preserve (b : Bool) : Bool :=
  group.all (fun (k,s) => vertices.all (fun u => vertices.all (fun v =>
    seed b u v == seed b (perm k s u) (perm k s v))))

theorem both_seeds_preserved : preserve false = true ∧ preserve true = true := by
  decide

def transport (k s x : Nat) : Nat :=
  vertices.foldl (fun y v =>
    if x.testBit v then y + 2^(perm k s v) else y) 0

def representatives : Array Nat × List Nat := Id.run do
  let mut ids := Array.replicate 65536 65536
  let mut reps := []
  for x in masks do
    if ids[x]! == 65536 then
      reps := x :: reps
      for (k,s) in group do
        let y := transport k s x
        ids := ids.set! y x
        ids := ids.set! (Nat.xor y 65535) x
  return (ids,reps)

def deck (ids : Array Nat) (x : Nat) : List Nat :=
  (vertices.map (fun v => ids[Nat.xor x (2^v)]!)).mergeSort (· ≤ ·)

def verifyDecks : Bool := Id.run do
  let (ids,reps) := representatives
  if reps.length != 2816 || ids.any (fun r => r == 65536) then return false
  let mut decks : Std.HashSet (List Nat) := {}
  for x in reps do
    let d := deck ids x
    if decks.contains d then return false
    decks := decks.insert d
  return decks.size == 2816


#print axioms both_seeds_preserved

#eval verifyDecks

end StanleyTwoClasses
