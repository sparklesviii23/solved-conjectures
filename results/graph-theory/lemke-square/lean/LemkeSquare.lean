
import Std

/-! Fixed-square statement and a certified lower-bound witness. -/

namespace LemkeSquare

abbrev Vertex := Fin 8 × Fin 8
abbrev Stock := Vertex → Nat

def edges : List (Fin 8 × Fin 8) :=
  [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),
   (2,5),(2,7),(3,6),(4,6),(4,7),(6,7)]

def factorAdj (x y : Fin 8) : Prop :=
  (x,y) ∈ edges ∨ (y,x) ∈ edges

def squareAdj (x y : Vertex) : Prop :=
  (x.1 = y.1 ∧ factorAdj x.2 y.2) ∨ (x.2 = y.2 ∧ factorAdj x.1 y.1)

def move (a b : Stock) : Prop :=
  ∃ x y : Vertex, squareAdj x y ∧ a x ≥ 2 ∧
    b = fun z => if z = y then a z + 1 else if z = x then a z - 2 else a z

inductive Reach : Stock → Stock → Prop
  | start (a : Stock) : Reach a a
  | step {a b c : Stock} : Reach a b → move b c → Reach a c

def witness (t : Vertex) (x : Vertex) : Nat := if x = t then 0 else 1

def vertices : List Vertex :=
  (List.finRange 8).flatMap (fun x => (List.finRange 8).map (fun y => (x,y)))

def total (a : Stock) : Nat := (vertices.map a).sum

theorem witness_total (t : Vertex) : total (witness t) = 63 := by
  have h : ∀ x : Fin 8, ∀ y : Fin 8, total (witness (x, y)) = 63 := by decide
  exact h t.1 t.2

theorem no_move_from_witness (t : Vertex) (a : Stock) : ¬ move (witness t) a := by
  intro h
  obtain ⟨x,y,_,hx,_⟩ := h
  unfold witness at hx
  split at hx <;> omega

theorem reach_witness_eq {a b : Stock} (h : Reach a b) (t : Vertex)
    (e : a = witness t) : b = witness t := by
  induction h with
  | start => exact e
  | step _ m ih =>
      rw [ih] at m
      exact False.elim (no_move_from_witness t _ m)

theorem sixty_three_can_fail (t : Vertex) :
    ∃ a : Stock, total a = 63 ∧ ∀ b : Stock, Reach a b → b t = 0 := by
  refine ⟨witness t, witness_total t, ?_⟩
  intro b h
  rw [reach_witness_eq h t rfl]
  simp [witness]

def upperBound64 : Prop :=
  ∀ (a : Stock) (t : Vertex), total a = 64 →
    ∃ b : Stock, Reach a b ∧ 1 ≤ b t

end LemkeSquare
