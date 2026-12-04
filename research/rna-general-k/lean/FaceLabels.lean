import RNA.LocalAllocations
import RNA.NoTie

open RNA
namespace FaceLabels
variable {n : ℕ} {T : SecondaryStructure n}

noncomputable def slot (v : PairedNode T) : ℕ :=
  (pairedChildIndex T (parent T (.inl v)) v (by simp [pairedChildren])).val

theorem slot_at {p : PairedOrRootNode T} {v : PairedNode T} (hp : parent T (.inl v) = p) :
    slot v = (pairedChildIndex T p v (by simp [pairedChildren, hp])).val := by
  subst p
  rfl

theorem slot_lt {p : PairedOrRootNode T} {v : PairedNode T} (hp : parent T (.inl v) = p) :
    slot v < pairedChildCount T p := by
  rw [slot_at hp]
  exact Fin.isLt _

theorem sibling_eq {p : PairedOrRootNode T} {v u : PairedNode T}
    (hv : parent T (.inl v) = p) (hu : parent T (.inl u) = p)
    (eq : slot v = slot u) : v = u := by
  rw [slot_at hv, slot_at hu] at eq
  have hv' : v ∈ pairedChildren T p := by simp [pairedChildren, hv]
  have hu' : u ∈ pairedChildren T p := by simp [pairedChildren, hu]
  calc
    v = orderedPairedChild T p (pairedChildIndex T p v hv') :=
      (orderedPairedChild_pairedChildIndex ..).symm
    _ = orderedPairedChild T p (pairedChildIndex T p u hu') :=
      congrArg (orderedPairedChild T p) (Fin.ext eq)
    _ = u := orderedPairedChild_pairedChildIndex ..

noncomputable def negative (v : PairedNode T) : Bool :=
  match _h : parent T (.inl v) with
  | none => decide (slot v = 1)
  | some p => negative p
termination_by v.val.left.val
decreasing_by exact (parent_pair_contains T _h).1

def advance : Bool → Nucleotide
  | true => .C
  | false => .G

def rootLetter (i : ℕ) : Nucleotide :=
  if i = 0 then .G else if i = 1 then .C else if i = 2 then .A else .U

def innerLetter (b : Bool) (i : ℕ) : Nucleotide :=
  if i = 0 then advance b else if i = 1 then .A else .U

noncomputable def opening (v : PairedNode T) : Nucleotide :=
  match parent T (.inl v) with
  | none => rootLetter (slot v)
  | some p => innerLetter (negative p) (slot v)

def Gray (x : Nucleotide) : Prop := x = .A ∨ x = .U

theorem negative_child {v p : PairedNode T} (hp : parent T (.inl v) = some p) :
    negative v = negative p := by
  conv_lhs => rw [negative]
  split <;> rename_i h
  · simp_all
  · simp_all

theorem negative_root {v : PairedNode T} (hp : parent T (.inl v) = none) :
    negative v = decide (slot v = 1) := by
  conv_lhs => rw [negative]
  split <;> simp_all

theorem nongray_advance (v : PairedNode T) (clear : ¬ Gray (opening v)) :
    opening v = advance (negative v) := by
  cases h : parent T (.inl v) with
  | none =>
    rw [negative_root h]; simp only [opening, h, rootLetter, Gray] at *
    split_ifs at * <;> simp_all [advance]
  | some p =>
    rw [negative_child h]
    simp only [opening, h, innerLetter, Gray] at *
    split_ifs at * <;> simp_all

noncomputable def word (T : SecondaryStructure n) (i : Fin n) : Nucleotide :=
  match positionRoleAt T i with
  | .inl _ => .A
  | .inr (v, .left) => opening v
  | .inr (v, .right) => (opening v).comp

@[simp] theorem word_left (v : PairedNode T) : word T v.val.left = opening v := by simp [word]
@[simp] theorem word_right (v : PairedNode T) : word T v.val.right = (opening v).comp := by simp [word]

theorem dots (i : Fin n) (hi : ¬ T.positionPaired i) : word T i = .A := by
  let u : UnpairedPosition T := ⟨i,hi⟩
  change word T u.val = .A
  simp [word]

theorem compatible : StructureCompatible (word T) T := by
  intro a ha
  let v : PairedNode T := ⟨a,ha⟩
  change word T v.val.right = (word T v.val.left).comp
  simp

private theorem slot_zero_of_stacked {v p : PairedNode T} (st : p.val.Stacked v.val) :
    slot v = 0 := by
  have hp := parent_eq_some_of_stacked T p v st
  have lt := slot_lt hp
  rw [pairedChildCount, pairedChildren_eq_singleton_of_stacked T p v st,
    Finset.card_singleton] at lt
  omega

theorem gray_no_predecessor {v : PairedNode T} (g : Gray (opening v)) :
    ¬ ∃ a ∈ T.arcs, a.Stacked v.val := by
  rintro ⟨a,ha,st⟩
  let p : PairedNode T := ⟨a,ha⟩
  have st' : p.val.Stacked v.val := st
  have hp := parent_eq_some_of_stacked T p v st'
  have hz := slot_zero_of_stacked st'
  simp only [opening, hp, hz, innerLetter] at g
  cases hb : negative p <;> simp [hb, Gray, advance] at g

theorem gray_child_face (noOne : ∀ H : MaximalHelix T, H.length ≠ 1)
    {v : PairedNode T} (g : Gray (opening v)) :
    ∃ c : PairedNode T, pairedChildren T (some v) = {c} ∧
      unpairedChildren T (some v) = ∅ := by
  obtain ⟨H, mem⟩ := exists_maximalHelix_containing T v.val v.property
  have head := H.head_eq_of_member_of_no_outward_at mem (gray_no_predecessor g)
  have hn := noOne H
  have pos := H.positive
  have two : 0 + 1 < H.length := by omega
  have st := H.offsetArc_stacked_succ 0 two
  rw [← H.head_eq_offsetArc_zero, head] at st
  exact ⟨H.offsetNode ⟨1,two⟩,
    stacked_implies_unique_pairedChild_no_unpaired T v (H.offsetNode ⟨1,two⟩) st⟩

theorem gray_parent_unmarked (mf : MotifFree T) {v : PairedNode T} (g : Gray (opening v)) :
    ¬ HasUnpairedChild T (parent T (.inl v)) := by
  cases hp : parent T (.inl v) with
  | none =>
    intro marked
    have le := root_pairedChildren_le_two_of_unpaired T mf marked
    have bound := slot_lt hp
    have slots : slot v = 0 ∨ slot v = 1 := by omega
    rcases slots with h | h <;> simp [Gray, opening, hp, rootLetter, h] at g
  | some p =>
    intro marked
    have le := paired_pairedChildren_le_one_of_unpaired T mf p marked
    have bound := slot_lt hp
    have zero : slot v = 0 := by omega
    cases hb : negative p <;> simp [Gray, opening, hp, innerLetter, zero, hb, advance] at g

theorem after_gray (noOne : ∀ H : MaximalHelix T, H.length ≠ 1)
    {v p : PairedNode T} (g : Gray (opening p)) (hp : parent T (.inl v) = some p) :
    opening v = advance (negative p) := by
  obtain ⟨c,one,_⟩ := gray_child_face noOne g
  have lt := slot_lt hp
  rw [pairedChildCount, one, Finset.card_singleton] at lt
  have zero : slot v = 0 := by omega
  simp [opening, hp, innerLetter, zero]

private theorem root_inj {i j : ℕ} (hi : i < 4) (hj : j < 4)
    (eq : rootLetter i = rootLetter j) : i = j := by
  interval_cases i <;> interval_cases j <;> revert eq <;> decide

private theorem inner_inj (b : Bool) {i j : ℕ} (hi : i < 3) (hj : j < 3)
    (eq : innerLetter b i = innerLetter b j) : i = j := by
  cases b <;> interval_cases i <;> interval_cases j <;> revert eq <;> decide

theorem sibling_letters (mf : MotifFree T) (p : PairedOrRootNode T) :
    ChildLeftLettersDistinct T (word T) p := by
  intro v u hv hu eq
  have pv : parent T (.inl v) = p := (Finset.mem_filter.mp hv).2
  have pu : parent T (.inl u) = p := (Finset.mem_filter.mp hu).2
  apply sibling_eq pv pu
  have bv := slot_lt pv
  have bu := slot_lt pu
  have bd := pairedDegree_le_four T mf p
  cases p with
  | none =>
    simp only [pairedDegree] at bd
    exact root_inj (by omega) (by omega) (by simpa [opening, pv, pu] using eq)
  | some p =>
    simp only [pairedDegree] at bd
    exact inner_inj (negative p) (by omega) (by omega) (by simpa [opening, pv, pu] using eq)

theorem localDistinct (mf : MotifFree T) (noOne : ∀ H : MaximalHelix T, H.length ≠ 1) :
    LocallyDistinct T (word T) := by
  refine ⟨sibling_letters mf none, fun p => ⟨sibling_letters mf (some p), ?_⟩⟩
  intro v hv
  have hp : parent T (.inl v) = some p := (Finset.mem_filter.mp hv).2
  rw [word_left, word_right]
  by_cases g : Gray (opening p)
  · rw [after_gray noOne g hp]
    rcases g with h | h <;> rw [h] <;> cases negative p <;> decide
  · rw [nongray_advance p g]
    simp only [opening, hp, innerLetter]
    cases negative p <;> split_ifs <;> decide

#print axioms localDistinct
#print axioms gray_child_face
#print axioms gray_parent_unmarked
end FaceLabels
