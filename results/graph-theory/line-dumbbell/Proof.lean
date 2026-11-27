import Std

namespace LineDumbbell

abbrev Edge := Nat × Nat

def clique (start size : Nat) : List Edge := Id.run do
  let mut edges := []
  for i in List.range size do
    for j in List.range i do
      edges := (start + j, start + i) :: edges
  return edges

-- Consecutive labels run from the last left vertex to the first right vertex.
def dumbbell (a b c : Nat) : List Edge :=
  clique 0 a ++ (List.range (c + 1)).map (fun i => (a - 1 + i, a + i)) ++
  clique (a + c) b

def incident (e f : Edge) : Bool :=
  e.1 == f.1 || e.1 == f.2 || e.2 == f.1 || e.2 == f.2

-- Each expansion adds exactly those edges at distance one from the current ball.
def distance (edges : List Edge) (e f : Edge) : Nat := Id.run do
  let mut ball := [e]
  for d in List.range edges.length do
    if ball.contains f then return d
    ball := edges.filter fun g => ball.any (incident g)
  return edges.length -- unreachable on a connected nonempty line graph

def score (edges : List Edge) : Nat := Id.run do
  let mut total := 0
  for (e, i) in edges.zipIdx do
    for f in edges.take i do
      total := total + distance edges e f
  return total

example : score (clique 0 3) = 3 := by decide

theorem orderThree (a b c : Nat) (ha : 0 < a) (hb : 0 < b)
    (hn : a + b + c = 3) :
    score (dumbbell a b c) < score (clique 0 3) := by
  have h : (a = 1 ∧ b = 1 ∧ c = 1) ∨
      (a = 1 ∧ b = 2 ∧ c = 0) ∨ (a = 2 ∧ b = 1 ∧ c = 0) := by omega
  rcases h with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ <;> decide

-- Secondary finite check where two triangular ends and an internal vertex fit.
#eval Id.run do
  let mut best := 0
  for a in List.range 8 do
    for b in List.range 8 do
      if 0 < a && 0 < b && a + b ≤ 7 then
        best := max best (score (dumbbell a b (7 - (a + b))))
  return (best, score (clique 0 7))

end LineDumbbell

#print axioms LineDumbbell.orderThree
