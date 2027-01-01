import Std

namespace ZeroEntropy

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

/- A walk lists the destinations traversed after the initial point. -/
variable (E : Nat → Nat → Prop)
def walk : Nat → List Nat → Nat → Prop
  | i, [], j => i = j
  | i, v :: vs, j => E i v ∧ walk v vs j

theorem join {i j k : Nat} {xs ys : List Nat}
    (h : walk E i xs j) (g : walk E j ys k) : walk E i (xs ++ ys) k := by
  induction xs generalizing i with
  | nil =>
    change i = j at h
    subst i
    exact g
  | cons a xs ih =>
    change E i a ∧ walk E a xs j at h
    exact ⟨h.1, ih h.2⟩

theorem branch {i x y : Nat} {p q : List Nat}
    (hx : walk E i (x :: p) i) (hy : walk E i (y :: q) i) (ne : x ≠ y) :
    ∃ a b : List Nat, walk E i a i ∧ walk E i b i ∧
        a.length = b.length ∧ a ≠ b := by
  refine ⟨_, _, join E hx hy, join E hy hx, ?_, ?_⟩
  · simp only [List.length_append, Nat.add_comm]
  · intro h
    exact ne (List.cons.inj h).1

def byFirst : List Nat := [1898940, 619266, 325478, 277240, 182156, 172398, 148934, 154188, 174362, 166104, 159492, 182972, 197818, 275836, 395757, 713027]

theorem orderSixteen : byFirst.sum = 6043968 ∧ byFirst.head? = some 1898940 := by decide

end ZeroEntropy

#print axioms ZeroEntropy.join
#print axioms ZeroEntropy.branch
#print axioms ZeroEntropy.orderSixteen
