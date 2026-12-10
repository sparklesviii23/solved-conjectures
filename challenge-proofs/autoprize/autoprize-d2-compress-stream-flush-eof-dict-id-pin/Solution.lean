import Spec
import Std

open Autoprize

theorem solution : Autoprize.Statement := by
  intro a b h
  simp [PD2CompressStreamFlushEof8DictOk, h]

#print axioms solution
