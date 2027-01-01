import Std

/- A strategy restricts first-player turns to the selected legal move
   and leaves every legal second-player move. Terminal wins are recorded
   separately. The independent program establishes these hypotheses on
   the finite board data. -/
namespace Quoridor

variable {State : Type} (next : State → State → Prop) (goal : State → Prop)

inductive WinsWithin : Nat → State → Prop where
  | finish {s : State} {n : Nat} : goal s → WinsWithin n s
  | advance {s : State} {n : Nat} :
      (∃ t, next s t) → (∀ t, next s t → WinsWithin n t) → WinsWithin (n+1) s

theorem rankedStrategy (keep : State → Prop) (bound : State → Nat)
    (live : ∀ s, keep s → ¬ goal s → ∃ t, next s t)
    (fall : ∀ s, keep s → ¬ goal s → ∀ t, next s t → keep t ∧ bound t < bound s)
    (n : Nat) (s : State) (hs : keep s) (h : bound s ≤ n) :
    WinsWithin next goal n s := by
  induction n generalizing s with
  | zero =>
    by_cases g : goal s
    · exact .finish g
    obtain ⟨t, ht⟩ := live s hs g
    have := (fall s hs g t ht).2
    omega
  | succ n ih =>
    by_cases g : goal s
    · exact .finish g
    refine .advance (live s hs g) ?_
    intro t ht
    obtain ⟨keep_t, lt⟩ := fall s hs g t ht
    exact ih t keep_t (by omega)

def rank (walls localRank : Nat) := (14-walls)*256 + localRank

theorem wallStep (w h h' : Nat) (hw : w < 14) (hb : h' < 256) :
    rank (w+1) h' < rank w h := by unfold rank; omega

theorem pawnStep (w h h' : Nat) (hh : h' < h) :
    rank w h' < rank w h := by unfold rank; omega

#print axioms rankedStrategy
#print axioms wallStep
#print axioms pawnStep

end Quoridor
