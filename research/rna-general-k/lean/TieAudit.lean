import RNA.NoTie
open RNA
open scoped BigOperators
namespace TieAudit
variable {n : Nat}

-- Cancellation on a matching, including any number of unpaired positions.
theorem sum_unpaired (S : SecondaryStructure n) (f : Fin n → ℤ)
    (cancel : ∀ a ∈ S.arcs, f a.left + f a.right = 0) :
    ∑ i, f i = ∑ u : UnpairedPosition S, f u.val := by
  classical
  rw [← (positionRoleEquiv S).sum_comp f]
  change ∑ r : PositionRole S, f (positionOfRole S r) = _
  rw [Fintype.sum_sum_type, Fintype.sum_prod_type]
  have sides : (Finset.univ : Finset EndpointSide) = {.left, .right} := by
    ext x; cases x <;> decide
  simp [sides, positionOfRole, cancel]

def charge : Nucleotide → ℤ
  | .A => 1
  | .U => -1
  | _ => 0

theorem charge_cancel {x y : Nucleotide} (h : Compatible x y) :
    charge x + charge y = 0 := by
  change y = x.comp at h
  subst y
  cases x <;> decide

-- The score bound and the saturation statement apply to an arbitrary word
-- compatible with the target whose unpaired letters are all A.
theorem score_and_saturation {w : Sequence n} {T S : SecondaryStructure n}
    (ht : StructureCompatible w T) (hs : StructureCompatible w S)
    (dots : ∀ i, ¬ T.positionPaired i → w i = .A) :
    pairCount S ≤ pairCount T ∧
    (pairCount S = pairCount T → ∀ i, ¬ S.positionPaired i → w i = .A) := by
  classical
  let deficit (u : UnpairedPosition S) := 1 - charge (w u.val)
  have nonneg (u) : 0 ≤ deficit u := by
    dsimp [deficit]; cases w u.val <;> decide
  have bal := (sum_unpaired T (fun i => charge (w i))
    (fun a ha => charge_cancel (ht a ha))).symm.trans
      (sum_unpaired S (fun i => charge (w i)) (fun a ha => charge_cancel (hs a ha)))
  have eqsum : (∑ u, deficit u) =
      (targetUnpairedCount S : ℤ) - targetUnpairedCount T := by
    simp only [deficit, Finset.sum_sub_distrib, ← bal]
    have atDot (u : UnpairedPosition T) : charge (w u.val) = 1 := by
      rw [dots _ u.property]; rfl
    simp only [atDot, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one]
    rfl
  have bound := Finset.sum_nonneg (fun u (_ : u ∈ Finset.univ) => nonneg u)
  have ct := targetUnpairedCount_add_two_mul_pairCount T
  have cs := targetUnpairedCount_add_two_mul_pairCount S
  constructor
  · omega
  · intro tie i hi
    have zero : ∑ u, deficit u = 0 := by omega
    have each := (Finset.sum_eq_zero_iff_of_nonneg
      (fun u (_ : u ∈ Finset.univ) => nonneg u)).mp zero ⟨i, hi⟩ (Finset.mem_univ _)
    change 1 - charge (w i) = 0 at each
    cases hw : w i <;> rw [hw] at each <;> first | rfl | contradiction

abbrev height (w : Sequence n) := prefixBalanceAt w

theorem equal_height {w : Sequence n} {S : SecondaryStructure n}
    (hs : StructureCompatible w S) (dots : ∀ i, ¬ S.positionPaired i → w i = .A)
    {a : Arc n} (ha : a ∈ S.arcs) (au : w a.left = .A ∨ w a.left = .U) :
    height w a.left = height w a.right := by
  have hc := (compatible_iff_eq_comp ..).mp (hs a ha)
  have zr : nucleotideWeight (w a.right) = 0 := by
    rcases au with h | h <;> rw [hc, h] <;> rfl
  have hcount := interior_G_count_eq_C_count_of_all_paired hs ha (by
    intro i _ hgc
    by_contra hn
    obtain h | h := hgc <;> rw [dots i hn] at h <;> contradiction)
  have eqcount :
      nucleotideCountIn w (openIntervalPositions a.left a.right) .G =
      nucleotideCountIn w (openIntervalPositions a.left a.right) .C := by
    simpa only [nucleotideCountIn_openInterval_eq_card_interior] using hcount
  have hdiff := openIntervalBalance_eq_prefix_sub_of_right_weight_zero w a.ordered zr
  rw [openIntervalBalance_eq_count_G_sub_C, eqcount, sub_self] at hdiff
  unfold height
  omega

def layerCharge (w : Sequence n) (t : ℤ) (i : Fin n) : ℤ :=
  if height w i = t then charge (w i) else 0

theorem layer_cancel {w : Sequence n} {S : SecondaryStructure n}
    (hs : StructureCompatible w S) (dots : ∀ i, ¬ S.positionPaired i → w i = .A)
    (t : ℤ) (a : Arc n) (ha : a ∈ S.arcs) :
    layerCharge w t a.left + layerCharge w t a.right = 0 := by
  have pair := charge_cancel (hs a ha)
  by_cases au : w a.left = .A ∨ w a.left = .U
  · have hh := equal_height hs dots ha au
    by_cases h : height w a.right = t <;> simp [layerCharge, hh, h, pair]
  · have zl : charge (w a.left) = 0 := by
      cases h : w a.left <;> simp_all [charge]
    have zr : charge (w a.right) = 0 := by omega
    simp [layerCharge, zl, zr]

def dotsAt (S : SecondaryStructure n) (w : Sequence n) (t : ℤ) :=
  Finset.univ.filter (fun i => ¬ S.positionPaired i ∧ height w i = t)

@[simp] theorem mem_dotsAt {S : SecondaryStructure n} {w : Sequence n}
    {t : ℤ} {i : Fin n} :
    i ∈ dotsAt S w t ↔ ¬ S.positionPaired i ∧ height w i = t := by simp [dotsAt]

theorem layer_count {w : Sequence n} {S : SecondaryStructure n}
    (hs : StructureCompatible w S) (dots : ∀ i, ¬ S.positionPaired i → w i = .A)
    (t : ℤ) : (dotsAt S w t).card = (∑ i, layerCharge w t i : ℤ) := by
  classical
  rw [sum_unpaired S _ (layer_cancel hs dots t)]
  have atDot (u : UnpairedPosition S) :
      layerCharge w t u.val = if height w u.val = t then (1 : ℤ) else 0 := by
    simp [layerCharge, dots _ u.property, charge]
  simp only [atDot, ← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, mul_one]
  congr 1
  apply Finset.card_bij (fun i hi => (⟨i, (mem_dotsAt.mp hi).1⟩ : UnpairedPosition S))
  · intro i hi
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, (mem_dotsAt.mp hi).2⟩
  · intro i _ j _ he
    exact congrArg Subtype.val he
  · intro u hu
    exact ⟨u.val, mem_dotsAt.mpr ⟨u.property, (Finset.mem_filter.mp hu).2⟩, rfl⟩

def interiorScore (T : SecondaryStructure n) (w : Sequence n)
    (a : Arc n) (t : ℤ) : ℤ :=
  ∑ i, if StrictlyInside a i ∧ T.positionPaired i then layerCharge w t i else 0

theorem interior_zero {w : Sequence n} {S : SecondaryStructure n}
    (hs : StructureCompatible w S) (dots : ∀ i, ¬ S.positionPaired i → w i = .A)
    {a : Arc n} (ha : a ∈ S.arcs) (t : ℤ) : interiorScore S w a t = 0 := by
  classical
  unfold interiorScore
  rw [sum_unpaired S]
  · apply Finset.sum_eq_zero
    intro u _
    simp [u.property]
  · intro b hb
    have link : PositionPartner S b.left b.right := ⟨b, hb, Or.inl ⟨rfl, rfl⟩⟩
    have hl := positionPartner_positionPaired_left link
    have hr := positionPartner_positionPaired_right link
    have same : StrictlyInside a b.left ↔ StrictlyInside a b.right :=
      ⟨fun h => positionPartner_strictlyInside_of_enclosing_arc ha h link,
       fun h => positionPartner_strictlyInside_of_enclosing_arc ha h (positionPartner_symm link)⟩
    by_cases h : StrictlyInside a b.right <;> simp [same, h, hl, hr, layer_cancel hs dots t b hb]

-- This certificate mentions the target, its word and a rank assignment only.
-- It treats both possible orders of the putative dot/U as separate alternatives.
def RankedSeparation (T : SecondaryStructure n) (w : Sequence n) (rank : ℤ → ℕ) : Prop :=
  ∀ a : Arc n,
    ((¬ T.positionPaired a.left ∧ w a.right = .U) ∨
     (¬ T.positionPaired a.right ∧ w a.left = .U)) →
    height w a.left = height w a.right →
    ∃ t, rank t < rank (height w a.left) ∧ interiorScore T w a t ≠ 0

theorem same_dots {T S : SecondaryStructure n} {w : Sequence n} {rank : ℤ → ℕ}
    (ht : StructureCompatible w T) (hs : StructureCompatible w S)
    (dt : ∀ i, ¬ T.positionPaired i → w i = .A)
    (ds : ∀ i, ¬ S.positionPaired i → w i = .A)
    (sep : RankedSeparation T w rank) : unpairedPositionSet S = unpairedPositionSet T := by
  classical
  have layers : ∀ r : ℕ, ∀ h, rank h = r → dotsAt T w h = dotsAt S w h := by
    intro r
    induction r using Nat.strong_induction_on with
    | h r ih =>
      intro h rdef
      apply Finset.eq_of_subset_of_card_le
      · intro i hi
        obtain ⟨dot, hiH⟩ := mem_dotsAt.mp hi
        apply mem_dotsAt.mpr
        refine ⟨?_, hiH⟩
        rintro ⟨a, ha, inc⟩
        have comp := (compatible_iff_eq_comp ..).mp (hs a ha)
        have wa := dt i dot
        have ends : ((¬ T.positionPaired a.left ∧ w a.right = .U) ∨
                     (¬ T.positionPaired a.right ∧ w a.left = .U)) ∧
                    (w a.left = .A ∨ w a.left = .U) := by
          rcases inc with e | e <;> subst i
          · exact ⟨Or.inl ⟨dot, by rw [comp, wa]; rfl⟩, Or.inl wa⟩
          · have hu : w a.left = .U := by
              rw [wa] at comp
              exact (Nucleotide.comp_comp _).symm.trans (congrArg Nucleotide.comp comp).symm
            exact ⟨Or.inr ⟨dot, hu⟩, Or.inr hu⟩
        have eqh := equal_height hs ds ha ends.2
        have hleft : height w a.left = h := by
          rcases inc with e | e <;> subst i <;> first | exact hiH | exact eqh.trans hiH
        obtain ⟨t, lt, ne⟩ := sep a ends.1 eqh
        rw [hleft, rdef] at lt
        have eqdots := ih (rank t) lt t rfl
        apply ne
        rw [← interior_zero hs ds ha t]
        apply Finset.sum_congr rfl
        intro j _
        by_cases hj : height w j = t
        · have mem := Finset.ext_iff.mp eqdots j
          simp only [mem_dotsAt, hj, and_true] at mem
          have iffP : T.positionPaired j ↔ S.positionPaired j := by tauto
          simp only [iffP]
        · simp [layerCharge, hj]
      · have ct := layer_count ht dt h
        have cs := layer_count hs ds h
        omega
  ext i
  have mem := Finset.ext_iff.mp (layers _ (height w i) rfl) i
  simpa only [mem_unpairedPositionSet, mem_dotsAt, and_true] using mem.symm

-- Discharging the ranked certificate and local distinctness suffices for design.
theorem unique_of_ranked {T : SecondaryStructure n} {w : Sequence n} {rank : ℤ → ℕ}
    (ht : StructureCompatible w T) (dt : ∀ i, ¬ T.positionPaired i → w i = .A)
    (localLabels : LocallyDistinct T w) (sep : RankedSeparation T w rank) :
    UniqueDesigns w T := by
  refine ⟨ht, ?_⟩
  intro S hs ne
  obtain ⟨bound, sat⟩ := score_and_saturation ht hs dt
  apply lt_of_le_of_ne bound
  intro tie
  have eqDots := same_dots ht hs dt (sat tie) sep
  apply ne
  apply eq_target_of_competitorPairedRestriction_eq T S eqDots
  apply saturated_unique_of_localDistinctness (targetPairedRestriction T) (pairedRestrictedSequence T w)
  · exact saturatedStructure_targetPairedRestriction T
  · exact structureCompatible_targetPairedRestriction T w ht
  · exact locallyDistinct_targetPairedRestriction T w localLabels
  · exact saturatedStructure_competitorPairedRestriction T S eqDots
  · exact structureCompatible_competitorPairedRestriction T S eqDots w hs

#print axioms unique_of_ranked
end TieAudit
