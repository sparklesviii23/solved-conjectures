import Spec
import Std

theorem solution : Autoprize.Statement := by
  intro now due h
  simp only [Autoprize.PQ1MsgKafkaOffsetMono8Due, decide_eq_false_iff_not]
  omega

#print axioms solution
