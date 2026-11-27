import ConvexAdjacency

namespace PairedPaths
open ExactScore ConvexAdjacency

-- Complete paths join distinct equal-state leaves. A pending path occupies the
-- root and joins it to a leaf of the specified state. All paths are disjoint.
inductive Packing {σ : Type} : Tree σ → Option σ → Int → Prop where
  | leaf (x : σ) : Packing (.leaf x) none 0
  | endpoint (x : σ) : Packing (.leaf x) (some x) 0
  | skip : Packing l none a → Packing r none b → Packing (.fork l r) none (a+b)
  | left : Packing l (some x) a → Packing r none b → Packing (.fork l r) (some x) (a+b)
  | right : Packing l none a → Packing r (some x) b → Packing (.fork l r) (some x) (a+b)
  | join : Packing l (some x) a → Packing r (some x) b → Packing (.fork l r) none (a+b+1)

private noncomputable def savings (t : Tree σ) : Int :=
  (leaves t).length - 1 - (fitch t).score

private theorem support {t : Tree σ} (h : (fitch t).active x) : x ∈ leaves t := by
  induction t with
  | leaf => simpa [leaves,fitch,eq_comm] using h
  | fork l r il ir =>
    classical
    simp only [fitch,combine] at h
    split at h
    · exact List.mem_append_left _ (il h.1)
    · exact List.mem_append.mpr (h.imp il ir)

private theorem attain [DecidableEq σ] (t : Tree σ) (cap : ∀ x, (leaves t).count x ≤ 2) :
    Packing t none (savings t) ∧ ∀ x, (fitch t).active x → (leaves t).count x = 1 →
      Packing t (some x) (savings t) := by
  induction t with
  | leaf x =>
    constructor
    · simpa [savings, leaves, fitch] using Packing.leaf x
    · intro z hz _
      obtain rfl : x = z := hz
      simpa [savings, leaves, fitch] using Packing.endpoint x
  | fork l r il ir =>
    classical
    simp only [leaves, List.count_append] at cap ⊢
    obtain ⟨lc,lo⟩ := il (fun x => by specialize cap x; omega)
    obtain ⟨rc,ro⟩ := ir (fun x => by specialize cap x; omega)
    by_cases h : ∃ x, (fitch l).active x ∧ (fitch r).active x
    · have eqn : savings (.fork l r) = savings l + savings r + 1 := by
        simp [savings, leaves, fitch, combine, bit, h]; omega
      obtain ⟨x,hl,hr⟩ := h
      have posL := List.count_pos_iff.mpr (support hl)
      have posR := List.count_pos_iff.mpr (support hr)
      have bound := cap x
      rw [eqn]
      constructor
      · exact .join (lo x hl (by omega)) (ro x hr (by omega))
      · intro z hz hz1
        have ov : ∃ x, (fitch l).active x ∧ (fitch r).active x := ⟨x,hl,hr⟩
        simp [fitch,combine,ov] at hz
        have := List.count_pos_iff.mpr (support hz.1)
        have := List.count_pos_iff.mpr (support hz.2)
        omega
    · have eqn : savings (.fork l r) = savings l + savings r := by
        simp [savings, leaves, fitch, combine, bit, h]; omega
      rw [eqn]
      constructor
      · exact .skip lc rc
      · intro z hz hz1
        simp [fitch,combine,h] at hz
        rcases hz with hl | hr
        · have := List.count_pos_iff.mpr (support hl)
          exact .left (lo z hl (by omega)) rc
        · have := List.count_pos_iff.mpr (support hr)
          exact .right lc (ro z hr (by omega))

private noncomputable def penalty (s : Summary σ) : Option σ → Int
  | none => 0
  | some x => bit (¬s.active x)

private theorem upper {t : Tree σ} (p : Packing t o k) :
    k + penalty (fitch t) o ≤ savings t := by
  classical
  induction p with
  | leaf x => simp [savings,leaves,fitch,penalty]
  | endpoint x => simp [savings,leaves,fitch,penalty,bit]
  | @skip l a r b _ _ il ir =>
    by_cases h : ∃ x, (fitch l).active x ∧ (fitch r).active x <;>
      simp [savings,penalty,leaves,fitch,combine,bit,h] at * <;> omega
  | @left l x a r b _ _ il ir | @right l a r x b _ _ il ir | @join l x a r b _ _ il ir =>
    by_cases h : ∃ z, (fitch l).active z ∧ (fitch r).active z <;>
      by_cases hl : (fitch l).active x <;> by_cases hr : (fitch r).active x <;>
      first | exact False.elim (h ⟨x,hl,hr⟩)
            | simp [savings,penalty,leaves,fitch,combine,bit,h,hl,hr] at * <;> omega

theorem exactPacking [DecidableEq σ] (t : Tree σ) (cap : ∀ x, (leaves t).count x ≤ 2) :
    ∃ m, Packing t none m ∧ (∀ k, Packing t none k → k ≤ m) ∧
      (fitch t).score = (leaves t).length - 1 - m := by
  refine ⟨savings t,(attain t cap).1,?_,?_⟩
  · intro k hk
    simpa [penalty] using upper hk
  · unfold savings
    omega

end PairedPaths
