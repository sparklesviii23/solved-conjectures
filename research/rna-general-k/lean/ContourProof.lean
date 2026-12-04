import FacePaths
import RNA.AtMostTwoShort.TargetClass

open RNA TieAudit AddressAudit FaceLabels FacePaths PathCodes
namespace ContourProof
variable {n : ℕ} {T : SecondaryStructure n}

noncomputable def atFace (T : SecondaryStructure n) (i : Fin n) : Face T :=
  parent T (match positionRoleAt T i with
  | .inl u => .inr u
  | .inr (v,_) => .inl v)

@[simp] theorem face_left (v : PairedNode T) : atFace T v.val.left = parent T (.inl v) := by
  simp [atFace]
@[simp] theorem face_right (v : PairedNode T) : atFace T v.val.right = parent T (.inl v) := by
  simp [atFace]
@[simp] theorem face_dot (u : UnpairedPosition T) : atFace T u.val = parent T (.inr u) := by
  simp [atFace]

private theorem mem_open (q : PairedNode T) (k : Fin (n+1)) :
    q ∈ openTargetPairsAtBoundary T k ↔ q.val.left.val < k.val ∧ k.val ≤ q.val.right.val := by
  simp [openTargetPairsAtBoundary]

theorem before_dot (u : UnpairedPosition T) :
    openTargetPairsAtBoundary T (boundaryBefore u.val) = enclosingPairs T (.inr u) := by
  rw [← openPairs_boundaryAfter_unpaired]
  apply Finset.ext
  intro q
  rw [mem_open,mem_open]
  simp only [boundaryBefore_val,boundaryAfter_val]
  have hl : u.val.val ≠ q.val.left.val :=
    fun e => u.property ⟨q.val,q.property,Or.inl (Fin.ext e)⟩
  have hr : u.val.val ≠ q.val.right.val :=
    fun e => u.property ⟨q.val,q.property,Or.inr (Fin.ext e)⟩
  omega

theorem before_right (v : PairedNode T) :
    openTargetPairsAtBoundary T (boundaryBefore v.val.right) = insert v (pairedAncestors v) := by
  rw [← openPairs_boundaryAfter_right]
  apply Finset.ext
  intro q
  rw [Finset.mem_insert, mem_open, mem_open]
  simp only [boundaryBefore_val,boundaryAfter_val]
  by_cases e : q = v
  · subst q
    have ord : v.val.left.val < v.val.right.val := v.val.ordered
    exact ⟨fun _ => Or.inl rfl, fun _ => ⟨ord, le_rfl⟩⟩
  · have hr : q.val.right.val ≠ v.val.right.val := by
      intro he
      apply e
      exact Subtype.ext (T.eq_of_mem_of_incident q.property v.property q.val.incident_right
        (Or.inr (Fin.ext he)))
    have hl : q.val.left.val ≠ v.val.right.val := fun he => no_left_right_endpoint T q v (Fin.ext he)
    simp only [e,false_or]
    omega

-- At a closing endpoint the before-cut contains the endpoint's own pair.
-- The strict ancestral interface suffices for projections vanishing on it.
theorem cut_to_face (i : Fin n) (g : PairedNode T → ℤ)
    (zr : ∀ v : PairedNode T, i = v.val.right → g v = 0) :
    (∑ v ∈ openTargetPairsAtBoundary T (boundaryBefore i), g v) =
    ∑ v ∈ family (atFace T i), g v := by
  obtain ⟨r,rfl⟩ := positionOfRole_surjective T i
  rcases r with u | ⟨v,s⟩
  · change (∑ v ∈ openTargetPairsAtBoundary T (boundaryBefore u.val), _) = _
    rw [before_dot, enclosing_eq]
    simp only [positionOfRole, face_dot]
  · cases s with
    | left =>
      change (∑ p ∈ openTargetPairsAtBoundary T (boundaryBefore v.val.left), _) = _
      rw [openPairs_boundaryBefore_left]
      change (∑ p ∈ enclosingPairs T (.inl v), _) = _
      rw [enclosing_eq]
      simp only [positionOfRole, face_left]
    | right =>
      change (∑ p ∈ openTargetPairsAtBoundary T (boundaryBefore v.val.right), _) = _
      rw [before_right, Finset.sum_insert (show v ∉ pairedAncestors v from not_mem_own v), zr v rfl, zero_add]
      change (∑ p ∈ enclosingPairs T (.inl v), _) = _
      rw [enclosing_eq]
      simp only [positionOfRole, face_right]

theorem gray_of_right {v : PairedNode T} (g : Gray (word T v.val.right)) : Gray (opening v) := by
  cases h : opening v <;> simp_all [Gray]

theorem face_height (i : Fin n) (au : Gray (word T i)) :
    height (word T) i = lev (path (atFace T i)) := by
  rw [height_eq_open_before compatible dots i au]
  simp only [word_left]
  rw [cut_to_face i _ ?_, weights]
  rintro v rfl
  rcases gray_of_right au with h | h <;> rw [h] <;> rfl

theorem face_hist (p : Face T) (t : ℤ) :
    (∑ v ∈ family p, layerCharge (word T) t v.val.left) = hist t (path p) := by
  apply fold_path _ _ rfl _ p
  intro v
  by_cases gv : Gray (opening v)
  · have gh : Gray (word T v.val.left) := by simpa using gv
    simp only [hist, layerCharge, face_height _ gh, face_left, word_left]
  · have z : charge (opening v) = 0 := by
      cases h : opening v <;> simp_all [Gray,charge]
    simp [hist, layerCharge, z]

theorem face_counter (i : Fin n) (au : Gray (word T i)) (t : ℤ) (ne : height (word T) i ≠ t) :
    openCounter T (word T) (boundaryBefore i) t = hist t (path (atFace T i)) := by
  unfold openCounter
  rw [cut_to_face i _ ?_, face_hist]
  rintro v rfl
  have left : Gray (word T v.val.left) := by simpa using gray_of_right au
  have eq := equal_height compatible dots v.property left
  simp [layerCharge, eq, ne]

theorem dot_mark (i : Fin n) (dot : ¬ T.positionPaired i) : HasUnpairedChild T (atFace T i) := by
  let u : UnpairedPosition T := ⟨i,dot⟩
  change HasUnpairedChild T (atFace T u.val)
  rw [face_dot]
  exact ⟨u, by simp [unpairedChildren]⟩

theorem u_arc (i : Fin n) (hu : word T i = .U) :
    ∃ v : PairedNode T, Gray (opening v) ∧ atFace T i = parent T (.inl v) := by
  obtain ⟨r,rfl⟩ := positionOfRole_surjective T i
  rcases r with u | ⟨v,s⟩
  · change word T u.val = .U at hu
    rw [dots _ u.property] at hu
    contradiction
  · cases s with
    | left =>
      change word T v.val.left = .U at hu
      exact ⟨v, Or.inr (by simpa using hu), face_left v⟩
    | right =>
      change word T v.val.right = .U at hu
      exact ⟨v, gray_of_right (Or.inr hu), face_right v⟩

theorem marked_clear (noOne : ∀ H : MaximalHelix T, H.length ≠ 1)
    {p : Face T} (hm : HasUnpairedChild T p) (v : PairedNode T) (eq : p = some v) :
    ¬ Gray (opening v) := by
  subst p
  intro g
  obtain ⟨_,_,empty⟩ := gray_child_face noOne g
  simp [HasUnpairedChild, empty] at hm

theorem gray_parent_clear (noOne : ∀ H : MaximalHelix T, H.length ≠ 1)
    {v : PairedNode T} (g : Gray (opening v)) (p : PairedNode T) (hp : parent T (.inl v) = some p) :
    ¬ Gray (opening p) := by
  intro pg
  rw [after_gray noOne pg hp] at g
  cases hb : negative p <;> simp [Gray,hb,advance] at g

theorem separate (mf : MotifFree T) (noOne : ∀ H : MaximalHelix T, H.length ≠ 1)
    (d u : Fin n) (dot : ¬ T.positionPaired d) (hu : word T u = .U)
    (hh : height (word T) d = height (word T) u) :
    ∃ t : ℤ, t.natAbs < (height (word T) d).natAbs ∧
      openCounter T (word T) (boundaryBefore d) t ≠ openCounter T (word T) (boundaryBefore u) t := by
  classical
  by_contra! same
  have da : Gray (word T d) := Or.inl (dots d dot)
  have ua : Gray (word T u) := Or.inr hu
  have dm := dot_mark d dot
  obtain ⟨v,g,pv⟩ := u_arc u hu
  obtain ⟨b,ds,ed⟩ := normal_clear noOne (atFace T d) (marked_clear noOne dm)
  obtain ⟨c,es,eu⟩ := normal_clear noOne (atFace T u) (pv ▸ gray_parent_clear noOne g)
  have hD := (face_height d da).trans (congrArg lev ed)
  have hU := (face_height u ua).trans (congrArg lev eu)
  have eq : code b ds = code c es := by
    apply code_inj (hD.symm.trans (hh.trans hU))
    intro t ht
    rw [← hD] at ht
    have ne : height (word T) d ≠ t := fun e => lt_irrefl _ (e ▸ ht)
    have h := same t ht
    simpa only [face_counter d da t ne, face_counter u ua t (hh ▸ ne), ed, eu] using h
  have faces := path_inj mf (ed.trans (eq.trans eu.symm))
  exact gray_parent_unmarked mf g (pv ▸ faces ▸ dm)

theorem all_ranks (mf : MotifFree T) (noOne : ∀ H : MaximalHelix T, H.length ≠ 1) :
    RankedSeparation T (word T) Int.natAbs := by
  apply ranked_of_open_address compatible dots
  intro a ends eqh
  rcases ends with ⟨dot,u⟩ | ⟨dot,u⟩
  · exact separate mf noOne _ _ dot u eqh
  · obtain ⟨t,lt,ne⟩ := separate mf noOne _ _ dot u eqh.symm
    exact ⟨t, eqh ▸ lt, ne.symm⟩

theorem all_targets (mf : MotifFree T) (noOne : ∀ H : MaximalHelix T, H.length ≠ 1) :
    Designable T :=
  ⟨word T, unique_of_ranked compatible dots (localDistinct mf noOne) (all_ranks mf noOne)⟩

theorem every_budget (k : ℕ) (_hk : 4 ≤ k)
    (mf : MotifFree T) (noOne : ∀ H : MaximalHelix T, H.length ≠ 1)
    (_short : shortHelixCount T ≤ k) : Designable T :=
  all_targets mf noOne

#print all_targets
#print every_budget
#print axioms every_budget
#print axioms all_targets
end ContourProof
