import PathCodes

open RNA TieAudit AddressAudit FaceLabels PathCodes
namespace FacePaths
variable {n : ℕ} {T : SecondaryStructure n}
abbrev Face (T : SecondaryStructure n) := PairedOrRootNode T

noncomputable def nodePath (v : PairedNode T) : List Nucleotide :=
  opening v :: (match _h : parent T (.inl v) with
    | none => []
    | some p => nodePath p)
termination_by v.val.left.val
decreasing_by exact (parent_pair_contains T _h).1

noncomputable def path : Face T → List Nucleotide
  | none => []
  | some v => nodePath v

theorem path_cons (v : PairedNode T) :
    path (some v) = opening v :: path (parent T (.inl v)) := by
  change nodePath v = _
  rw [nodePath]
  split <;> simp_all [path]

theorem path_inj (mf : MotifFree T) : Function.Injective (path (T := T)) := by
  intro p q eq
  generalize hw : path p = xs at *
  induction xs generalizing p q with
  | nil =>
    have root (f : Face T) (nil : path f = []) : f = none := by
      cases f with
      | none => rfl
      | some v => rw [path_cons] at nil; contradiction
    exact (root p hw).trans (root q eq.symm).symm
  | cons x xs ih =>
    cases p with
    | none => contradiction
    | some v =>
      cases q with
      | none => contradiction
      | some u =>
        rw [path_cons] at hw
        rw [path_cons] at eq
        have hpar := ih (List.cons.inj hw).2 (List.cons.inj eq).2
        have hv : v ∈ pairedChildren T (parent T (.inl u)) := by simp [pairedChildren,hpar]
        have hu : u ∈ pairedChildren T (parent T (.inl u)) := by simp [pairedChildren]
        congr 1
        exact sibling_letters mf _ hv hu (by simpa using
          ((List.cons.inj hw).1.trans (List.cons.inj eq).1))

def family : Face T → Finset (PairedNode T)
  | none => ∅
  | some v => insert v (enclosingPairs T (.inl v))

theorem enclosing_eq (c : NonRootNode T) :
    enclosingPairs T c = family (parent T c) := by
  cases h : parent T c with
  | none =>
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro q hq
    exact (parent_eq_root_iff T c).mp h q (Finset.mem_filter.mp hq).2
  | some p =>
    ext q
    simp only [family, enclosingPairs, Finset.mem_filter, Finset.mem_univ, true_and,
      Finset.mem_insert]
    constructor
    · exact (parent_pair_smallest T h).2 q
    · rintro (rfl | hq)
      · exact parent_pair_contains T h
      · have hp := parent_pair_contains T h
        cases c <;> simp only [PairedNode.StrictlyContains] at * <;>
          exact ⟨lt_trans hq.1 hp.1, lt_trans hp.2 hq.2⟩

theorem not_mem_own (v : PairedNode T) : v ∉ enclosingPairs T (.inl v) := by
  intro h
  exact (lt_irrefl v.val.left) (Finset.mem_filter.mp h).2.1

theorem sum_rec (g : PairedNode T → ℤ) (v : PairedNode T) :
    ∑ p ∈ family (some v), g p =
      (∑ p ∈ family (parent T (.inl v)), g p) + g v := by
  rw [← enclosing_eq, family, Finset.sum_insert (not_mem_own v), add_comm]

theorem fold_path (g : PairedNode T → ℤ) (F : List Nucleotide → ℤ) (base : F [] = 0)
    (step : ∀ v : PairedNode T,
      F (opening v :: path (parent T (.inl v))) = F (path (parent T (.inl v))) + g v)
    (p : Face T) : (∑ v ∈ family p, g v) = F (path p) := by
  cases p with
  | none => simp [family,path,base]
  | some v =>
    generalize hm : v.val.left.val = m
    induction m using Nat.strong_induction_on generalizing v with
    | h m ih =>
      rw [sum_rec, path_cons, step]
      congr 1
      cases hp : parent T (.inl v) with
      | none => simp [path,family,base]
      | some p => exact ih _ (hm ▸ (parent_pair_contains T hp).1) p rfl

theorem weights (p : Face T) :
    (∑ v ∈ family p, nucleotideWeight (opening v)) = lev (path p) :=
  fold_path _ lev rfl (fun _ => rfl) p

-- Walk words start from the root and use its chosen direction until the end
-- of the branch. A lone final gray edge is the only incomplete block.
theorem normal_node (noOne : ∀ H : MaximalHelix T, H.length ≠ 1) (v : PairedNode T) :
    ∃ ds : List Digit, ∃ d : Digit,
      path (some v) = prependGray d (code (negative v) ds) ∧
      (Gray (opening v) → d ≠ .direct) ∧ (¬ Gray (opening v) → d = .direct) := by
  generalize hm : v.val.left.val = m
  induction m using Nat.strong_induction_on generalizing v with
  | h m ih =>
    have extend (ds : List Digit) (d : Digit)
        (prev : path (parent T (.inl v)) = prependGray d (code (negative v) ds))
        (ready : Gray (opening v) → d = .direct) :
        ∃ es : List Digit, ∃ e : Digit, path (some v) = prependGray e (code (negative v) es) ∧
          (Gray (opening v) → e ≠ .direct) ∧ (¬ Gray (opening v) → e = .direct) := by
      by_cases g : Gray (opening v)
      · specialize ready g
        subst d
        rcases g with h | h
        · exact ⟨ds,.viaA, by rw [path_cons, prev,h]; rfl, fun _ => by decide, fun f => (f (Or.inl h)).elim⟩
        · exact ⟨ds,.viaU, by rw [path_cons, prev,h]; rfl, fun _ => by decide, fun f => (f (Or.inr h)).elim⟩
      · exact ⟨d::ds,.direct, by rw [path_cons,prev,nongray_advance v g]; rfl,
          fun f => (g f).elim, fun _ => rfl⟩
    cases hp : parent T (.inl v) with
    | none => exact extend [] .direct (by rw [hp]; rfl) (fun _ => rfl)
    | some p =>
      obtain ⟨ds,d,prev,_,clear⟩ := ih _ (hm ▸ (parent_pair_contains T hp).1) p rfl
      apply extend ds d
      · simpa only [hp, negative_child hp] using prev
      · intro vg
        apply clear
        intro pg
        rw [after_gray noOne pg hp] at vg
        cases hb : negative p <;> simp [Gray,hb,advance] at vg

theorem normal_clear (noOne : ∀ H : MaximalHelix T, H.length ≠ 1)
    (p : Face T) (clear : ∀ v, p = some v → ¬ Gray (opening v)) :
    ∃ b ds, path p = code b ds := by
  cases p with
  | none => exact ⟨false, [], rfl⟩
  | some v =>
    obtain ⟨ds,d,h,_,e⟩ := normal_node noOne v
    exact ⟨negative v, ds, by simpa [e (clear v rfl), prependGray] using h⟩

#print axioms normal_clear
end FacePaths
