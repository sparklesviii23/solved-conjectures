import Spec
import Std

open Autoprize

private theorem seenFixed (n : Nat) : PQ1MsgEosIdempDedup3Deliver true n = (true,n) := rfl

theorem deliveryIdempotent (s : Bool × Nat) :
    let t := PQ1MsgEosIdempDedup3Deliver s.1 s.2
    PQ1MsgEosIdempDedup3Deliver t.1 t.2 = t := by
  obtain ⟨b,n⟩ := s
  cases b <;> rfl

theorem solution : Autoprize.Statement := by
  intro n
  exact ⟨rfl,rfl⟩

#print axioms solution
