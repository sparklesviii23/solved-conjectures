import Spec
import Std

open Autoprize

private theorem creditStep (f : PQ1MsgMqCreditFlow4Flow) :
    (PQ1MsgMqCreditFlow4Dispatch f).inflight + (PQ1MsgMqCreditFlow4Dispatch f).credits =
      f.inflight + f.credits := by
  unfold PQ1MsgMqCreditFlow4Dispatch
  split
  · dsimp; omega
  · rfl

private def repeatDispatch : Nat → PQ1MsgMqCreditFlow4Flow → PQ1MsgMqCreditFlow4Flow
  | 0, f => f
  | k+1, f => repeatDispatch k (PQ1MsgMqCreditFlow4Dispatch f)

theorem conservedThroughDispatches (k : Nat) (f : PQ1MsgMqCreditFlow4Flow) :
    (repeatDispatch k f).inflight + (repeatDispatch k f).credits = f.inflight + f.credits := by
  induction k generalizing f with
  | zero => rfl
  | succ k ih => exact (ih (PQ1MsgMqCreditFlow4Dispatch f)).trans (creditStep f)

theorem solution : Autoprize.Statement := creditStep

#print axioms solution
