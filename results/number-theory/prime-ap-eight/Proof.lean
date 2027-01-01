import Std

namespace PrimeAP

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

/- Each nonzero step residue hits zero in the first p positions. -/
def hits (p a d : Nat) : Bool :=
  (List.range p).any fun i => (a+i*d)%p == 0

def test (p : Nat) : Bool :=
  (List.range p).all fun a =>
    (List.range' 1 (p-1)).all fun d => hits p a d

theorem localObstructions : [2,3,5,7].all test = true := by decide +kernel

def units := (List.range 210).filter fun r => Nat.gcd r 210 == 1
theorem wheel : units.length = 48 := by decide +kernel

def byClass : List Nat := [94364, 93488, 94283, 93552, 92829, 94287, 93936, 92934, 93779, 94105, 94001, 93482, 93683, 94091, 94889, 95064, 93695, 93234, 94174, 93637, 94399, 94058, 93994, 94694, 94914, 93796, 94811, 93545, 93370, 94469, 93502, 94351, 94226, 93689, 93512, 94765, 94670, 94261, 93643, 94828, 95419, 94775, 93020, 94611, 93059, 93801, 94082, 93382]

theorem total : byClass.length = 48 ∧ byClass.sum = 4513153 := by decide

end PrimeAP

#print axioms PrimeAP.localObstructions
#print axioms PrimeAP.wheel
#print axioms PrimeAP.total
