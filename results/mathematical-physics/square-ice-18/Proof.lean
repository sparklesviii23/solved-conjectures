import Std
namespace Ice

/-- All solutions of the local conservation equation, for the four binary edges. -/
theorem vertex : ∀ s h t k : Fin 2, s.val + h.val = t.val + k.val ↔
    (s = t ∧ h = k) ∨ (s = k ∧ h = t) := by decide +kernel

/-- Complementing the horizontal arrows exchanges the two vertical profiles. -/
theorem reverse : ∀ s h t k : Fin 2,
    s.val + h.val = t.val + k.val ↔
    t.val + (1 - h.val) = s.val + (1 - k.val) := by decide +kernel

structure Sector where
  orbits : Nat
  profiles : Nat
  count : Nat

def ledger : List Sector := [
  ⟨1, 2, 524288⟩,
  ⟨1, 36, 208254700595822483065716⟩,
  ⟨9, 306, 43426952027768855196196344511814088⟩,
  ⟨27, 1632, 6853359773830596083077332846788249760681456⟩,
  ⟨104, 6120, 10079321345490604761786207922453466765237959687656⟩,
  ⟨252, 17136, 452362371947844476155363165649986745846944060444195572⟩,
  ⟨561, 37128, 1184256131149017881305115310177887313076885426671100138368⟩,
  ⟨912, 63648, 264091534530434506165227330821838134852392968077159276118852⟩,
  ⟨1282, 87516, 6264201796371400983815102823211347426751614173438686791812124⟩,
  ⟨765, 48620, 8889123344796974347835403901414418744020472960443571794848400⟩]

theorem coverage :
    (ledger.map Sector.orbits).sum = 3914 ∧
    (ledger.map Sector.profiles).sum = 2^18 := by decide +kernel

theorem total : (ledger.map Sector.count).sum =
  15418601384202410131740365748140282161901199044675804122886520 := by
  decide +kernel

theorem capacity : 13530^9 < 2^128 ∧ 6765*5778^9 < 2^128 ∧
    4 * 2^36 * 2^64 < 2^128 ∧ 2^18*5778^18 < 10^76 := by decide +kernel

end Ice
#print axioms Ice.vertex
#print axioms Ice.reverse
#print axioms Ice.coverage
#print axioms Ice.total
#print axioms Ice.capacity
