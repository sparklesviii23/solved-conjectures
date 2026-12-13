import Lean

/-! Arithmetic used in the proofs of Conjectures 7–9.
This file does not formalize graph reachability or the finite replays. -/

namespace Doppelgangers

theorem pebblingFormula (halfQ r : Nat) :
    max (4 * halfQ) (3 * halfQ + r) = 4 * halfQ + (r - halfQ) := by
  omega

theorem excessPositive (halfQ r oddParts : Nat) :
    0 < oddParts - 2 * (r - halfQ) ↔ 2 * (r - halfQ) < oddParts := by
  omega

theorem emptyTargetMass (mass support order pi : Nat)
    (rootEmpty : support + 1 ≤ order) (orderBound : order ≤ pi)
    (violates : 2 * pi < mass + support) : pi + 2 ≤ mass := by
  omega

theorem gateNet (part deliveries returns received sent gateIn : Int)
    (nonnegativeReturns : 0 ≤ returns) (nonnegativeSent : 0 ≤ sent)
    (gateBalance : 2 * deliveries + 2 * returns ≤ gateIn)
    (packetBalance : gateIn + sent ≤ received + returns)
    (massBalance : 2 * gateIn + 2 * sent ≤ part + received + returns) :
    2 * deliveries ≤ received - sent ∧
      4 * deliveries - part ≤ received - sent := by
  constructor <;> omega

theorem oddGateNet (halfPart deliveries net : Int)
    (packetBound : 2 * deliveries ≤ net)
    (massBound : 4 * deliveries - (2 * halfPart + 1) ≤ net) :
    3 * deliveries - halfPart ≤ net := by
  omega

theorem counterexampleCut
    (l1 l2 l3 l4 l5 l6 n1 n2 n3 n4 n5 n6 : Int)
    (delivery : 4 ≤ l1 + l2 + l3 + l4 + l5 + l6)
    (h1 : 2 * l1 ≤ n1 ∧ 4 * l1 - 3 ≤ n1)
    (h2 : 2 * l2 ≤ n2 ∧ 4 * l2 - 1 ≤ n2)
    (h3 : 2 * l3 ≤ n3 ∧ 4 * l3 - 1 ≤ n3)
    (h4 : 2 * l4 ≤ n4 ∧ 4 * l4 - 1 ≤ n4)
    (h5 : 2 * l5 ≤ n5 ∧ 4 * l5 - 1 ≤ n5)
    (h6 : 2 * l6 ≤ n6 ∧ 4 * l6 - 1 ≤ n6) :
    ¬ (n1 + n2 + n3 + n4 + n5 + n6 ≤ 10) := by
  have a1 := oddGateNet 1 l1 n1 h1.1 (by simpa using h1.2)
  have a2 := oddGateNet 0 l2 n2 h2.1 (by simpa using h2.2)
  have a3 := oddGateNet 0 l3 n3 h3.1 (by simpa using h3.2)
  have a4 := oddGateNet 0 l4 n4 h4.1 (by simpa using h4.2)
  have a5 := oddGateNet 0 l5 n5 h5.1 (by simpa using h5.2)
  have a6 := oddGateNet 0 l6 n6 h6.1 (by simpa using h6.2)
  omega

theorem counterexampleParameters :
    (3 + 1 + 1 + 1 + 1 + 1 : Nat) = 8 ∧
    8 / 2 + 1 < (6 : Nat) ∧
    max (2 * 8) (3 * 8 / 2 + 6) = 18 ∧
    (21 + 8) + (1 + 8) > 2 * 18 ∧
    21 / 2 = 10 := by decide

#print axioms pebblingFormula
#print axioms excessPositive
#print axioms emptyTargetMass
#print axioms gateNet
#print axioms counterexampleCut
#print axioms counterexampleParameters

end Doppelgangers
