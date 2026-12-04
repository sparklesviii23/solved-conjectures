import TieAudit

open RNA TieAudit
open scoped BigOperators

namespace AddressAudit

variable {n : ℕ}

-- The coordinate of the face at a backbone cut, using only open target pairs.
def openCounter (T : SecondaryStructure n) (w : Sequence n)
    (k : Fin (n+1)) (t : ℤ) : ℤ :=
  ∑ v ∈ openTargetPairsAtBoundary T k, layerCharge w t v.val.left

def prefixCounter (T : SecondaryStructure n) (w : Sequence n)
    (k : Fin (n+1)) (t : ℤ) : ℤ :=
  ∑ i, if i.val < k.val ∧ T.positionPaired i then layerCharge w t i else 0

-- Any charges which cancel on target pairs obey the contour identity.
theorem cut_sum {T : SecondaryStructure n} (g : Fin n → ℤ)
    (cancelPair : ∀ a ∈ T.arcs, g a.left + g a.right = 0) (k : Fin (n+1)) :
    (∑ i : Fin n, if i.val < k.val ∧ T.positionPaired i then g i else 0) =
      ∑ v ∈ openTargetPairsAtBoundary T k, g v.val.left := by
  classical
  let f (i : Fin n) : ℤ := if i.val < k.val ∧ T.positionPaired i then g i else 0
  change (∑ i, f i) = _
  rw [← (positionRoleEquiv T).sum_comp f]
  change (∑ r : PositionRole T, f (positionOfRole T r)) = _
  rw [Fintype.sum_sum_type, Fintype.sum_prod_type]
  have z : (∑ u : UnpairedPosition T, f (positionOfRole T (.inl u))) = 0 := by
    apply Finset.sum_eq_zero
    intro u _
    simp [f, positionOfRole, u.property]
  rw [z, zero_add, openTargetPairsAtBoundary, Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro v _
  have partner : PositionPartner T v.val.left v.val.right := ⟨v.val, v.property, Or.inl ⟨rfl,rfl⟩⟩
  have lp := positionPartner_positionPaired_left partner
  have rp := positionPartner_positionPaired_right partner
  have cancel := cancelPair v.val v.property
  have sides : (Finset.univ : Finset EndpointSide) = {.left, .right} := by
    ext x; cases x <;> decide
  have ord : v.val.left.val < v.val.right.val := v.val.ordered
  rw [sides, Finset.sum_insert (by decide : EndpointSide.left ∉ ({.right} : Finset _)),
    Finset.sum_singleton]
  by_cases left : v.val.left.val < k.val
  · by_cases right : v.val.right.val < k.val
    · simp [f, positionOfRole, lp, rp, left, right, Nat.not_le.mpr right, cancel]
    · simp [f, positionOfRole, lp, rp, left, right, Nat.le_of_not_gt right]
  · have right : ¬ v.val.right.val < k.val := by omega
    simp [f, positionOfRole, left, right]

theorem prefix_eq_open {T : SecondaryStructure n} {w : Sequence n}
    (ht : StructureCompatible w T) (dt : ∀ i, ¬ T.positionPaired i → w i = .A)
    (k : Fin (n+1)) (t : ℤ) :
    prefixCounter T w k t = openCounter T w k t :=
  cut_sum (layerCharge w t) (layer_cancel ht dt t) k

theorem height_eq_open_before {T : SecondaryStructure n} {w : Sequence n}
    (ht : StructureCompatible w T) (dt : ∀ i, ¬ T.positionPaired i → w i = .A)
    (i : Fin n) (au : w i = .A ∨ w i = .U) :
    height w i = ∑ v ∈ openTargetPairsAtBoundary T (boundaryBefore i),
      nucleotideWeight (w v.val.left) := by
  classical
  let g (j : Fin n) := nucleotideWeight (w j)
  have cancels (a : Arc n) (ha : a ∈ T.arcs) : g a.left + g a.right = 0 := by
    simp only [g, (compatible_iff_eq_comp ..).mp (ht a ha), nucleotideWeight_comp, add_neg_cancel]
  rw [← cut_sum g cancels (boundaryBefore i)]
  unfold height prefixBalanceAt prefixBalanceBoundary balanceOn positionsBeforeBoundary
  rw [Finset.sum_filter]
  apply Finset.sum_congr rfl
  intro j _
  simp only [boundaryAfter_val, boundaryBefore_val]
  by_cases eq : j = i
  · subst j
    rcases au with h | h <;> simp [g, h]
  · have cut : j.val < i.val + 1 ↔ j.val < i.val := by
      have ne : j.val ≠ i.val := fun h => eq (Fin.ext h)
      omega
    by_cases paired : T.positionPaired j
    · simp [cut, paired, g]
    · simp [paired, g, dt j paired]

theorem interior_eq_difference {T : SecondaryStructure n} {w : Sequence n}
    (a : Arc n) (t : ℤ) (different : height w a.left ≠ t) :
    interiorScore T w a t =
      prefixCounter T w (boundaryBefore a.right) t -
      prefixCounter T w (boundaryBefore a.left) t := by
  classical
  unfold interiorScore prefixCounter
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  simp only [boundaryBefore_val, StrictlyInside]
  have ord := a.ordered
  rcases lt_trichotomy i a.left with h | he | h
  · have hr := lt_trans h ord
    simp [hr, Fin.lt_def.mp h, Fin.lt_def.mp hr, not_lt_of_gt h]
  · subst i
    simp [layerCharge, different]
  · have hn : ¬ i.val < a.left.val := Nat.not_lt_of_ge (Fin.lt_def.mp h).le
    change (if (a.left < i ∧ i < a.right) ∧ T.positionPaired i then _ else _) = _
    simp only [h, true_and, hn, false_and, ite_false, sub_zero]
    rfl

-- The quantifier runs over all possible dot/U arcs, in either backbone order.
theorem ranked_of_open_address {T : SecondaryStructure n} {w : Sequence n}
    (ht : StructureCompatible w T) (dt : ∀ i, ¬ T.positionPaired i → w i = .A)
    (addr : ∀ a : Arc n,
      ((¬ T.positionPaired a.left ∧ w a.right = .U) ∨
       (¬ T.positionPaired a.right ∧ w a.left = .U)) →
      height w a.left = height w a.right →
      ∃ t : ℤ, t.natAbs < (height w a.left).natAbs ∧
        openCounter T w (boundaryBefore a.left) t ≠
        openCounter T w (boundaryBefore a.right) t) :
    RankedSeparation T w Int.natAbs := by
  intro a ends eqh
  obtain ⟨t, lt, diff⟩ := addr a ends eqh
  refine ⟨t, lt, ?_⟩
  have different : height w a.left ≠ t := by
    intro h
    rw [h] at lt
    exact (lt_irrefl _ lt)
  rw [interior_eq_difference a t different, prefix_eq_open ht dt, prefix_eq_open ht dt]
  exact sub_ne_zero.mpr (Ne.symm diff)

#print axioms height_eq_open_before
#print axioms ranked_of_open_address

end AddressAudit

namespace AddressAudit

-- Project an outward word to its gray charge at radius j, measured from
-- the beginning of that word. G and C each consume one radial step.
def radialCounter (j : ℕ) : List Nucleotide → ℤ
  | [] => 0
  | x :: xs =>
    match x with
    | .A => (if j = 0 then 1 else 0) + radialCounter j xs
    | .U => (if j = 0 then -1 else 0) + radialCounter j xs
    | .G | .C => match j with
      | 0 => 0
      | k+1 => radialCounter k xs

inductive Digit | direct | viaA | viaU
  deriving DecidableEq

def Digit.value : Digit → ℤ
  | .direct => 0
  | .viaA => 1
  | .viaU => -1

inductive Direction | positive | negative

def Direction.letter : Direction → Nucleotide
  | .positive => .G
  | .negative => .C

def prependGray (d : Digit) (xs : List Nucleotide) : List Nucleotide :=
  match d with
  | .direct => xs
  | .viaA => .A :: xs
  | .viaU => .U :: xs

-- Each completed block ends in one G/C step. The final optional gray
-- represents a cut reached after a gray opening but before advancing.
def pathWord (s : Direction) (tail : Digit) : List Digit → List Nucleotide
  | [] => prependGray tail []
  | d :: ds => prependGray d (s.letter :: pathWord s tail ds)

private theorem block_zero (s : Direction) (x tail : Digit) (xs : List Digit) :
    radialCounter 0 (pathWord s tail (x::xs)) = x.value := by
  cases s <;> cases x <;> rfl

private theorem block_succ (s : Direction) (x tail : Digit) (xs : List Digit) (j : ℕ) :
    radialCounter (j+1) (pathWord s tail (x::xs)) = radialCounter j (pathWord s tail xs) := by
  cases s <;> cases x <;> simp [pathWord, Direction.letter, prependGray, radialCounter]

theorem decode_lower {s v : Direction} {tail otherTail : Digit} {xs ys : List Digit}
    (len : xs.length = ys.length)
    (agree : ∀ j < xs.length,
      radialCounter j (pathWord s tail xs) = radialCounter j (pathWord v otherTail ys)) :
    xs = ys := by
  induction xs generalizing ys with
  | nil => simpa using len.symm
  | cons x xs ih =>
    cases ys with
    | nil => simp at len
    | cons y ys =>
      have e := agree 0 (by simp)
      rw [block_zero, block_zero] at e
      have xy : x = y := by
        cases x <;> cases y <;> simp_all [Digit.value]
      have rest : xs = ys := by
        apply ih (by simpa using len)
        intro j hj
        have h := agree (j+1) (by simpa using hj)
        simpa only [block_succ] using h
      rw [xy, rest]

#print axioms decode_lower

end AddressAudit

namespace AddressAudit

def directionAt (h : ℤ) : Direction :=
  if h < 0 then .negative else .positive

def signedLevel (h : ℤ) (j : ℕ) : ℤ :=
  if h < 0 then -(j : ℤ) else (j : ℤ)

-- Pointwise trace data. The predicate is the mark on the face reached by
-- following the entry word from the root, before any final gray step.
structure TraceData (T : SecondaryStructure n) (w : Sequence n) where
  digits : Fin n → List Digit
  tail : Fin n → Digit
  markedEntry : List Nucleotide → Prop
  length_at : ∀ i, w i = .A ∨ w i = .U → (digits i).length = (height w i).natAbs
  counter_at : ∀ i, w i = .A ∨ w i = .U → ∀ j < (digits i).length,
    openCounter T w (boundaryBefore i) (signedLevel (height w i) j) =
    radialCounter j (pathWord (directionAt (height w i)) (tail i) (digits i))
  dot_marked : ∀ i, ¬ T.positionPaired i →
    markedEntry (pathWord (directionAt (height w i)) .direct (digits i))
  u_unmarked : ∀ i, w i = .U →
    ¬ markedEntry (pathWord (directionAt (height w i)) .direct (digits i))

private theorem trace_separates {T : SecondaryStructure n} {w : Sequence n}
    (dt : ∀ i, ¬ T.positionPaired i → w i = .A) (tr : TraceData T w)
    (d u : Fin n) (dot : ¬ T.positionPaired d) (hu : w u = .U)
    (hh : height w d = height w u) :
    ∃ t : ℤ, t.natAbs < (height w d).natAbs ∧
      openCounter T w (boundaryBefore d) t ≠ openCounter T w (boundaryBefore u) t := by
  classical
  by_contra! same
  have da : w d = .A ∨ w d = .U := Or.inl (dt d dot)
  have ua : w u = .A ∨ w u = .U := Or.inr hu
  have ld := tr.length_at d da
  have lu := tr.length_at u ua
  have words : tr.digits d = tr.digits u := by
    apply decode_lower (s := directionAt (height w d)) (v := directionAt (height w u))
      (tail := tr.tail d) (otherTail := tr.tail u) (ld.trans ((congrArg Int.natAbs hh).trans lu.symm))
    intro j hj
    have hjd : j < (height w d).natAbs := ld ▸ hj
    have hju : j < (tr.digits u).length := by simpa only [lu, ← hh] using hjd
    rw [← tr.counter_at d da j hj, ← tr.counter_at u ua j hju, ← hh]
    apply same
    simpa [signedLevel, apply_ite Int.natAbs] using hjd
  apply tr.u_unmarked u hu
  simpa only [← hh, ← words] using tr.dot_marked d dot

-- No pairwise separation assumption remains: every trace condition is local
-- to an individual backbone position and a single mark predicate on words.
theorem ranked_of_face_traces {T : SecondaryStructure n} {w : Sequence n}
    (ht : StructureCompatible w T) (dt : ∀ i, ¬ T.positionPaired i → w i = .A)
    (tr : TraceData T w) : RankedSeparation T w Int.natAbs := by
  apply ranked_of_open_address ht dt
  intro a ends eqh
  rcases ends with ⟨dot,hu⟩ | ⟨dot,hu⟩
  · exact trace_separates dt tr a.left a.right dot hu eqh
  · obtain ⟨t,lt,ne⟩ := trace_separates dt tr a.right a.left dot hu eqh.symm
    exact ⟨t, eqh ▸ lt, Ne.symm ne⟩

theorem unique_of_face_traces {T : SecondaryStructure n} {w : Sequence n}
    (ht : StructureCompatible w T) (dt : ∀ i, ¬ T.positionPaired i → w i = .A)
    (localLabels : LocallyDistinct T w) (tr : TraceData T w) : UniqueDesigns w T :=
  unique_of_ranked ht dt localLabels (ranked_of_face_traces ht dt tr)

#print axioms ranked_of_face_traces
#print axioms unique_of_face_traces

end AddressAudit
