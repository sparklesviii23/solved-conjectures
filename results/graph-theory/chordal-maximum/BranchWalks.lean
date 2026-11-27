import FormalTarget

namespace ChordalMaximum.BranchWalks

variable {n : Nat}

-- Snoc form permits induction at the last entrance to the branch.
inductive Steps (r : Rel n) (s : Fin n) : Fin n → Nat → Prop
  | nil : Steps r s s 0
  | snoc {v x k} : Steps r s v k → r v x → Steps r s x (k+1)

theorem walk_iff_steps {r : Rel n} {s x k} : Walk r s x k ↔ Steps r s x k := by
  constructor
  · rintro ⟨f, hs, hx, he⟩
    have pref (i : Fin (k+1)) : Steps r s (f i) i.val := by
      induction i using Fin.induction with
      | zero => simpa [hs] using (Steps.nil : Steps r s s 0)
      | succ i ih => exact ih.snoc (he i)
    simpa [hx] using pref (Fin.last k)
  · intro p
    induction p with
    | nil => exact ⟨fun _ => s, rfl, rfl, fun i => Fin.elim0 i⟩
    | @snoc v x k _ e ih =>
      obtain ⟨f, hs, hx, he⟩ := ih
      refine ⟨Fin.lastCases x f, ?_, ?_, ?_⟩
      · change (Fin.lastCases (motive := fun _ => Fin n) x f) (0 : Fin (k+1)).castSucc = s
        rw [Fin.lastCases_castSucc]
        exact hs
      · simp
      · intro i
        induction i using Fin.lastCases with
        | last => simpa [hx] using e
        | cast i => simpa only [Fin.succ_castSucc, Fin.lastCases_castSucc] using he i

theorem Steps.concat {r : Rel n} {s v x k l} (p : Steps r s v k) (q : Steps r v x l) :
    Steps r s x (k+l) := by
  induction q with
  | nil => exact p
  | snoc _ e ih => exact ih.snoc e

theorem Steps.lift {r t : Rel n} (h : ∀ u v, r u v → t u v)
    {s x k} (p : Steps r s x k) : Steps t s x k := by
  induction p with
  | nil => exact .nil
  | snoc _ e ih => exact ih.snoc (h _ _ e)

abbrev Flip (r : Rel n) : Rel n := fun u v => r v u

theorem walk_reverse {r : Rel n} {s x k} : Walk r s x k → Walk (Flip r) x s k := by
  rintro ⟨f, hs, hx, he⟩
  exact ⟨fun i => f i.rev, by simpa using hx, by simpa using hs,
    fun i => by simpa [Flip, Fin.rev_succ, Fin.rev_castSucc] using he i.rev⟩

def Within (r : Rel n) (s v : Fin n) (budget : Nat) :=
  ∃ k, Walk r s v k ∧ k ≤ budget

def Shortest (r : Rel n) (s v : Fin n) (length : Nat) :=
  Walk r s v length ∧ ∀ k, Walk r s v k → length ≤ k

-- All edges entering the interior come from within it or one of its terminals,
-- and the local relation retains every such edge.
structure EntryBoundary (r localR : Rel n) (inside : Fin n → Prop) (a b : Fin n) : Prop where
  sub : ∀ u v, localR u v → r u v
  enter : ∀ u v, inside v → r u v → localR u v ∧ (inside u ∨ u = a ∨ u = b)

private theorem lastEntrance {r t : Rel n} {inside a b s x k}
    (cut : EntryBoundary r t inside a b) (outside : ¬inside s)
    (p : Steps r s x k) (hx : inside x) :
    ∃ v i j, (v = a ∨ v = b) ∧ Steps r s v i ∧ Steps t v x j ∧ i+j=k := by
  induction p with
  | nil => exact (outside hx).elim
  | @snoc y x k pre edge ih =>
    obtain ⟨e, hy⟩ := cut.enter y x hx edge
    rcases hy with hy | hy
    · obtain ⟨v,i,j,hv,p,q,h⟩ := ih hy
      exact ⟨v,i,j+1,hv,p,q.snoc e, by omega⟩
    · exact ⟨y,k,1,hy,pre,Steps.nil.snoc e,rfl⟩

-- Exact threshold form of min(da + local(a,x), db + local(b,x)).
-- An unreachable local leg contributes no candidate at any finite budget.
theorem entry {r t : Rel n} {inside a b s x da db budget}
    (cut : EntryBoundary r t inside a b) (outside : ¬inside s) (hx : inside x)
    (ha : Shortest r s a da) (hb : Shortest r s b db) :
    Within r s x budget ↔
      (∃ j, Walk t a x j ∧ da+j ≤ budget) ∨ (∃ j, Walk t b x j ∧ db+j ≤ budget) := by
  constructor
  · rintro ⟨k,p,hk⟩
    obtain ⟨v,i,j,hv,pre,q,h⟩ := lastEntrance cut outside (walk_iff_steps.mp p) hx
    have hp := walk_iff_steps.mpr pre
    have hq := walk_iff_steps.mpr q
    rcases hv with rfl | rfl
    · exact Or.inl ⟨j,hq,by have := ha.2 i hp; omega⟩
    · exact Or.inr ⟨j,hq,by have := hb.2 i hp; omega⟩
  · have join {v d j} (h : Shortest r s v d) (q : Walk t v x j) (hj : d+j ≤ budget) :
          Within r s x budget := by
        exact ⟨_,walk_iff_steps.mpr ((walk_iff_steps.mp h.1).concat
          ((walk_iff_steps.mp q).lift cut.sub)),hj⟩
    rintro (⟨j,q,hj⟩ | ⟨j,q,hj⟩)
    · exact join ha q hj
    · exact join hb q hj

private theorem flip_walk {r : Rel n} {s v k} : Walk (Flip r) s v k ↔ Walk r v s k :=
  ⟨walk_reverse,walk_reverse⟩

theorem exitBudget {r t : Rel n} {inside a b z x da db budget}
    (cut : EntryBoundary (Flip r) (Flip t) inside a b) (outside : ¬inside z)
    (hx : inside x) (ha : Shortest r a z da) (hb : Shortest r b z db) :
    Within r x z budget ↔
      (∃ j, Walk t x a j ∧ da+j ≤ budget) ∨ (∃ j, Walk t x b j ∧ db+j ≤ budget) := by
  have rev {v d} (h : Shortest r v z d) : Shortest (Flip r) z v d :=
    ⟨walk_reverse h.1, fun k p => h.2 k (walk_reverse p)⟩
  simpa only [Within, flip_walk] using
    (entry (budget := budget) cut outside hx (rev ha) (rev hb))


private theorem firstHit {r : Rel n} {s x : Fin n} {k}
    [DecidablePred (Walk r s x)] :
    (List.range n).find? (fun j => decide (Walk r s x j)) = some k ↔
      k < n ∧ Within r s x k ∧ ∀ j, j < k → ¬Within r s x j := by
  rw [List.find?_range_eq_some]
  simp only [decide_eq_true_eq, List.mem_range, Bool.not_eq_true', decide_eq_false_iff_not]
  constructor
  · rintro ⟨p,hn,small⟩
    exact ⟨hn,⟨k,p,Nat.le_refl _⟩,fun j hj ⟨l,q,hl⟩ => small l (by omega) q⟩
  · rintro ⟨hn,⟨j,q,hj⟩,small⟩
    have eq : j = k := by
      by_cases h : j < k
      · exact False.elim (small j h ⟨j,q,Nat.le_refl _⟩)
      · omega
    subst j
    exact ⟨q,hn,fun l hl p => small l hl ⟨l,p,Nat.le_refl _⟩⟩

theorem distance_congr_budget {r r' : Rel n} {s x}
    (he : ∀ k, Within r s x k ↔ Within r' s x k) :
    distance r s x = distance r' s x := by
  classical
  unfold distance
  apply congrArg (fun o : Option Nat => o.getD 0)
  apply Option.ext
  intro k
  simp only [firstHit,he]

-- A local walk between gates can be replaced by a no-longer global walk.
def Bypass (t r' : Rel n) (a b : Fin n) :=
  ∀ v y, (v=a ∨ v=b) → (y=a ∨ y=b) → ∀ k, Steps t v y k → Within r' v y k

theorem twoGateBypass {t r' : Rel n} {a b : Fin n} {g : Nat}
    (hab : a ≠ b) (forward : Walk r' a b g) (backward : r' b a)
    (admissible : ∀ k, Walk t a b k → g ≤ k) : Bypass t r' a b := by
  intro v y hv hy k p
  rcases hv with rfl | rfl <;> rcases hy with rfl | rfl
  · exact ⟨0,walk_iff_steps.mpr .nil,Nat.zero_le _⟩
  · exact ⟨g,forward,admissible k (walk_iff_steps.mpr p)⟩
  · refine ⟨1,walk_iff_steps.mpr (Steps.nil.snoc backward),?_⟩
    cases p with
    | nil => exact False.elim (hab rfl)
    | snoc => omega
  · exact ⟨0,walk_iff_steps.mpr .nil,Nat.zero_le _⟩

theorem exteriorBudget {r t r' : Rel n} {inside a b s x budget}
    (ent : EntryBoundary r t inside a b) (ext : EntryBoundary (Flip r) (Flip t) inside a b)
    (keep : ∀ u v, ¬inside u → ¬inside v → r u v → r' u v)
    (bypass : Bypass t r' a b) (hs : ¬inside s) (hx : ¬inside x)
    (p : Within r s x budget) : Within r' s x budget := by
  obtain ⟨k,p,hk⟩ := p
  have track {x k} (p : Steps r s x k) :
      (¬inside x → Within r' s x k) ∧
      (inside x → ∃ v i j, (v=a ∨ v=b) ∧ Within r' s v i ∧ Steps t v x j ∧ i+j=k) := by
    induction p with
    | nil => exact ⟨fun _ => ⟨0,walk_iff_steps.mpr .nil,Nat.le_refl _⟩,fun h => (hs h).elim⟩
    | @snoc y x k _ edge ih =>
      constructor
      · intro ox
        by_cases iy : inside y
        · obtain ⟨e,hy⟩ := ext.enter x y iy edge
          obtain ⟨v,i,j,hv,⟨l,pre,hl⟩,q,hij⟩ := ih.2 iy
          obtain ⟨m,post,hm⟩ := bypass v x hv (hy.resolve_left ox) _ (q.snoc e)
          exact ⟨l+m,walk_iff_steps.mpr ((walk_iff_steps.mp pre).concat (walk_iff_steps.mp post)),
            by omega⟩
        · obtain ⟨l,pre,hl⟩ := ih.1 iy
          exact ⟨l+1,walk_iff_steps.mpr ((walk_iff_steps.mp pre).snoc (keep _ _ iy ox edge)),
            by omega⟩
      · intro ix
        obtain ⟨e,hy⟩ := ent.enter y x ix edge
        by_cases iy : inside y
        · obtain ⟨v,i,j,hv,pre,q,hij⟩ := ih.2 iy
          exact ⟨v,i,j+1,hv,pre,q.snoc e,by omega⟩
        · exact ⟨y,k,1,hy.resolve_left iy,ih.1 iy,Steps.nil.snoc e,rfl⟩
  obtain ⟨l,q,hl⟩ := (track (walk_iff_steps.mp p)).1 hx
  exact ⟨l,q,by omega⟩


-- The distinct vertices visited by a walk can all be reached in fewer steps
-- than their number. A repeat requires no enlargement of the witness list.
theorem bounded_walk {r : Rel n} {s x k} (p : Walk r s x k) :
    ∃ j, Walk r s x j ∧ j < n ∧ j ≤ k := by
  have visit {x k} (p : Steps r s x k) : ∃ vs : List (Fin n),
      vs.Nodup ∧ x ∈ vs ∧ vs.length ≤ k+1 ∧
      ∀ v ∈ vs, ∃ l, Steps r s v l ∧ l < vs.length := by
    induction p with
    | nil =>
      refine ⟨[s],by simp,by simp,by simp,?_⟩
      intro v hv
      obtain rfl : v=s := by simpa using hv
      exact ⟨0,.nil,by simp⟩
    | @snoc y x k _ edge ih =>
      obtain ⟨vs,hn,hy,hk,all⟩ := ih
      by_cases hx : x ∈ vs
      · exact ⟨vs,hn,hx,by omega,all⟩
      · refine ⟨x::vs,by simpa using And.intro hx hn,by simp,by simp; omega,?_⟩
        intro v hv
        rcases List.mem_cons.mp hv with rfl | hm
        · obtain ⟨l,q,hl⟩ := all y hy
          exact ⟨l+1,q.snoc edge,by simp; omega⟩
        · obtain ⟨l,q,hl⟩ := all v hm
          exact ⟨l,q,by simp; omega⟩
  obtain ⟨vs,hn,hx,hk,all⟩ := visit (walk_iff_steps.mp p)
  have sub : vs ⊆ List.finRange n := fun v _ => List.mem_finRange v
  have size := hn.length_le_of_subset sub
  simp only [List.length_finRange] at size
  obtain ⟨j,q,hj⟩ := all x hx
  exact ⟨j,walk_iff_steps.mpr q,by omega,by omega⟩

noncomputable def optDist (r : Rel n) (s x : Fin n) : Option Nat := by
  classical
  exact (List.range n).find? (fun k => decide (Walk r s x k))

def Fits (d : Option Nat) (k : Nat) : Prop := ∃ j, d = some j ∧ j ≤ k

theorem fits_dist {r : Rel n} {s x k} : Fits (optDist r s x) k ↔ Within r s x k := by
  classical
  constructor
  · rintro ⟨j,hj,hjk⟩
    obtain ⟨_,⟨l,q,hl⟩,_⟩ := firstHit.mp hj
    exact ⟨l,q,by omega⟩
  · intro hw
    obtain ⟨l,p,hl⟩ := hw
    obtain ⟨i,q,hin,hil⟩ := bounded_walk p
    cases hd : optDist r s x with
    | none =>
      unfold optDist at hd
      have no := List.find?_range_eq_none.mp hd i hin
      simp [q] at no
    | some j =>
      refine ⟨j,rfl,?_⟩
      have small := (firstHit.mp hd).2.2
      by_cases h : l < j
      · exact False.elim (small l h ⟨l,p,Nat.le_refl _⟩)
      · omega

def earlier : Option Nat → Option Nat → Option Nat
  | none, y => y
  | x, none => x
  | some x, some y => some (min x y)

private theorem fits_earlier {a b k} : Fits (earlier a b) k ↔ Fits a k ∨ Fits b k := by
  cases a <;> cases b <;> simp [Fits,earlier] <;> omega

theorem fits_ext {a b : Option Nat} (h : ∀ k, Fits a k ↔ Fits b k) : a=b := by
  cases a with
  | none =>
    cases b with
    | none => rfl
    | some j => simpa [Fits] using h j
  | some i =>
    cases b with
    | none => simpa [Fits] using h i
    | some j =>
      have hi := (h i).mp ⟨i,rfl,Nat.le_refl _⟩
      have hj := (h j).mpr ⟨j,rfl,Nat.le_refl _⟩
      simp [Fits] at hi hj
      congr 1
      omega

noncomputable def via (t : Rel n) (a x : Fin n) (offset : Nat) : Option Nat :=
  (optDist t a x).map (offset+·)

private theorem fits_via {t : Rel n} {a x offset k} :
    Fits (via t a x offset) k ↔ ∃ j, Walk t a x j ∧ offset+j ≤ k := by
  constructor
  · rintro ⟨z,hz,hk⟩
    cases hd : optDist t a x with
    | none => simp [via,hd] at hz
    | some j =>
      obtain ⟨l,p,hl⟩ := fits_dist.mp (show Fits (optDist t a x) j from ⟨j,hd,Nat.le_refl _⟩)
      simp [via,hd] at hz
      exact ⟨l,p,by omega⟩
  · rintro ⟨j,p,hj⟩
    obtain ⟨l,hd,hl⟩ := fits_dist.mpr (show Within t a x j from ⟨j,p,Nat.le_refl _⟩)
    exact ⟨offset+l,by simp [via,hd],by omega⟩

-- Exported formula uses none for infinity until the final score conversion.
noncomputable def bestVia (t : Rel n) (a b x : Fin n) (da db : Nat) :=
  earlier (via t a x da) (via t b x db)

theorem entryDistance {r t : Rel n} {inside a b s x da db}
    (cut : EntryBoundary r t inside a b) (outside : ¬inside s) (hx : inside x)
    (ha : Shortest r s a da) (hb : Shortest r s b db) :
    optDist r s x = bestVia t a b x da db := by
  apply fits_ext
  intro k
  rw [fits_dist,bestVia,fits_earlier,fits_via,fits_via]
  exact entry cut outside hx ha hb

theorem exitDistance {r t : Rel n} {inside a b z x da db}
    (cut : EntryBoundary (Flip r) (Flip t) inside a b) (outside : ¬inside z) (hx : inside x)
    (ha : Shortest r a z da) (hb : Shortest r b z db) :
    optDist r x z = bestVia (Flip t) a b x da db := by
  apply fits_ext
  intro k
  rw [fits_dist,bestVia,fits_earlier,fits_via,fits_via]
  simpa only [flip_walk] using exitBudget (budget := k) cut outside hx ha hb

theorem scoredDistance (r : Rel n) (s x : Fin n) :
    distance r s x = (optDist r s x).getD 0 := rfl


structure BranchView (r t : Rel n) (inside : Fin n → Prop) (a b : Fin n) (g : Nat) : Prop where
  incoming : EntryBoundary r t inside a b
  outgoing : EntryBoundary (Flip r) (Flip t) inside a b
  forward : Walk r a b g
  backward : r b a
  admissible : ∀ k, Walk t a b k → g ≤ k

theorem exteriorSame {r t r' t' : Rel n} {inside a b g}
    (old : BranchView r t inside a b g) (new : BranchView r' t' inside a b g)
    (distinct : a ≠ b) (unchanged : ∀ u v, ¬inside u → ¬inside v → (r u v ↔ r' u v))
    {s x} (hs : ¬inside s) (hx : ¬inside x) : optDist r s x = optDist r' s x := by
  apply fits_ext
  intro k
  rw [fits_dist,fits_dist]
  constructor
  · exact exteriorBudget old.incoming old.outgoing (fun u v hu hv => (unchanged u v hu hv).mp)
      (twoGateBypass distinct new.forward new.backward old.admissible) hs hx
  · exact exteriorBudget new.incoming new.outgoing (fun u v hu hv => (unchanged u v hu hv).mpr)
      (twoGateBypass distinct old.forward old.backward new.admissible) hs hx

def leg (d : Option Nat) : Nat := (d.map (·+1)).getD 0

open Classical in
theorem leg_agrees (r : Rel n) (s x : Fin n) :
    leg (optDist r s x) = (if _ : Reach r s x then distance r s x + 1 else 0) := by
  classical
  rw [scoredDistance]
  cases hd : optDist r s x with
  | none =>
    have h : ¬ Reach r s x := by
      rintro ⟨k,p⟩
      obtain ⟨j,hj,_⟩ := fits_dist.mpr (show Within r s x k from ⟨k,p,Nat.le_refl _⟩)
      simp [hd] at hj
    simp [leg,h]
  | some j =>
    obtain ⟨l,p,_⟩ := fits_dist.mp (show Fits (optDist r s x) j from ⟨j,hd,Nat.le_refl _⟩)
    have h : Reach r s x := ⟨l,p⟩
    simp [leg,h]

noncomputable def term (r : Rel n) (w u x : Fin n) :=
  leg (optDist r w x) + leg (optDist r x u)

noncomputable def residual (r : Rel n) (w u : Fin n) :=
  ((List.finRange n).map (term r w u)).sum

private theorem splitSum {V : Type} (inside : V → Bool) (f : V → Nat) (vs : List V) :
    (vs.map f).sum = ((vs.filter inside).map f).sum +
      ((vs.filter (fun x => !inside x)).map f).sum := by
  induction vs with
  | nil => rfl
  | cons v vs ih =>
    cases h : inside v <;> simp [h,ih] <;> omega

theorem localGain {r t r' t' : Rel n} {inside : Fin n → Bool} {a b g w u}
    (old : BranchView r t (fun x => inside x = true) a b g)
    (new : BranchView r' t' (fun x => inside x = true) a b g)
    (distinct : a ≠ b)
    (unchanged : ∀ y z, ¬inside y = true → ¬inside z = true → (r y z ↔ r' y z))
    (hw : ¬inside w = true) (hu : ¬inside u = true)
    (gain : (((List.finRange n).filter inside).map (term r w u)).sum <
      (((List.finRange n).filter inside).map (term r' w u)).sum) :
    residual r w u < residual r' w u := by
  have same {s x} (hs : ¬inside s = true) (hx : ¬inside x = true) :
      optDist r s x = optDist r' s x := exteriorSame old new distinct unchanged hs hx
  have rest : (((List.finRange n).filter (fun x => !inside x)).map (term r w u)) =
      (((List.finRange n).filter (fun x => !inside x)).map (term r' w u)) := by
    apply List.map_congr_left
    intro x hx
    have hout : ¬inside x = true := by simpa using (List.mem_filter.mp hx).2
    unfold term
    rw [same hw hout,same hout hu]
  unfold residual
  rw [splitSum inside (term r w u),splitSum inside (term r' w u),rest]
  omega


theorem shortest_iff_opt {r : Rel n} {s x k} :
    Shortest r s x k ↔ optDist r s x = some k := by
  classical
  constructor
  · rintro ⟨p,least⟩
    obtain ⟨j,q,hn,_⟩ := bounded_walk p
    have hkj := least j q
    apply firstHit.mpr
    exact ⟨by omega,⟨k,p,Nat.le_refl _⟩,fun i hi ⟨l,path,hl⟩ => by
      have := least l path
      omega⟩
  · intro h
    obtain ⟨_,⟨j,q,hj⟩,small⟩ := firstHit.mp h
    have least (l) (p : Walk r s x l) : k ≤ l := by
      by_cases hl : l < k
      · exact (small l hl ⟨l,p,Nat.le_refl _⟩).elim
      · omega
    have hkj := least j q
    have he : j=k := by omega
    exact ⟨he ▸ q,least⟩

def shift (offset : Nat) (d : Option Nat) := d.map (offset+·)

private theorem factorOffset {t : Rel n} {a b x i g} :
    bestVia t a b x i (i+g) = shift i (bestVia t a b x 0 g) := by
  unfold bestVia via shift
  cases optDist t a x <;> cases optDist t b x <;> simp [earlier,Nat.add_assoc] <;> omega

-- Conditions read directly from the prefix, chord interval, and suffix of a geodesic.
structure GateLengths (r : Rel n) (w u a b : Fin n) (i g h : Nat) : Prop where
  entryA : Shortest r w a i
  entryB : Shortest r w b (i+g)
  exitB : Shortest r b u h
  exitA : Shortest r a u (h+g)

private theorem appendWalk {r : Rel n} {s x y i j} (p : Walk r s x i) (q : Walk r x y j) :
    Walk r s y (i+j) := walk_iff_steps.mpr ((walk_iff_steps.mp p).concat (walk_iff_steps.mp q))

theorem gateLengths_of_geodesic {r : Rel n} {w a b u i g h}
    (pre : Walk r w a i) (mid : Walk r a b g) (post : Walk r b u h)
    (geodesic : Shortest r w u (i+g+h)) : GateLengths r w u a b i g h := by
  constructor
  · refine ⟨pre,?_⟩
    intro k q
    have := geodesic.2 _ (appendWalk (appendWalk q mid) post)
    omega
  · refine ⟨appendWalk pre mid,?_⟩
    intro k q
    have := geodesic.2 _ (appendWalk q post)
    omega
  · refine ⟨post,?_⟩
    intro k q
    have := geodesic.2 _ (appendWalk (appendWalk pre mid) q)
    omega
  · refine ⟨by simpa [Nat.add_comm h g] using appendWalk mid post,?_⟩
    intro k q
    have := geodesic.2 _ (appendWalk pre q)
    omega

theorem necessary_gap {r t : Rel n} {w a b u i g h}
    (sub : ∀ y z, t y z → r y z) (pre : Walk r w a i) (post : Walk r b u h)
    (geodesic : Shortest r w u (i+g+h)) {k} (through : Walk t a b k) : g ≤ k := by
  have q := walk_iff_steps.mpr ((walk_iff_steps.mp through).lift sub)
  have := geodesic.2 _ (appendWalk (appendWalk pre q) post)
  omega

private theorem EntryBoundary.swap {r t : Rel n} {inside a b}
    (cut : EntryBoundary r t inside a b) : EntryBoundary r t inside b a := by
  refine ⟨cut.sub,?_⟩
  intro u v hv e
  obtain ⟨f,hu⟩ := cut.enter u v hv e
  exact ⟨f,hu.imp_right Or.symm⟩

theorem localTerms {r t : Rel n} {inside a b w u x i g h}
    (view : BranchView r t inside a b g) (lengths : GateLengths r w u a b i g h)
    (hw : ¬inside w) (hu : ¬inside u) (hx : inside x) :
    term r w u x =
      leg (shift i (bestVia t a b x 0 g)) +
      leg (shift h (bestVia (Flip t) b a x 0 g)) := by
  unfold term
  rw [entryDistance view.incoming hw hx lengths.entryA lengths.entryB,
      exitDistance view.outgoing.swap hu hx lengths.exitB lengths.exitA,
      factorOffset,factorOffset]

theorem keepLengths {r t r' t' : Rel n} {inside a b w u i g h}
    (old : BranchView r t inside a b g) (new : BranchView r' t' inside a b g)
    (distinct : a≠b) (same : ∀ y z, ¬inside y → ¬inside z → (r y z ↔ r' y z))
    (hw : ¬inside w) (hu : ¬inside u) (ha : ¬inside a) (hb : ¬inside b)
    (lengths : GateLengths r w u a b i g h) : GateLengths r' w u a b i g h := by
  have carry {v z k} (hv : ¬inside v) (hz : ¬inside z) (d : Shortest r v z k) :
      Shortest r' v z k :=
    shortest_iff_opt.mpr ((exteriorSame old new distinct same hv hz).symm.trans (shortest_iff_opt.mp d))
  exact ⟨carry hw ha lengths.entryA,carry hw hb lengths.entryB,
         carry hb hu lengths.exitB,carry ha hu lengths.exitA⟩

noncomputable def interiorScore (t : Rel n) (a b : Fin n) (g : Nat) (x : Fin n) :=
  leg (bestVia t a b x 0 g) + leg (bestVia (Flip t) b a x 0 g)

def AttachedAt (t : Rel n) (a b : Fin n) (g : Nat) (x : Fin n) : Prop :=
  (bestVia t a b x 0 g).isSome ∧ (bestVia (Flip t) b a x 0 g).isSome

private theorem shift_le (offset : Nat) (d : Option Nat) :
    leg (shift offset d) ≤ leg d + offset := by
  cases d <;> simp [leg,shift] <;> omega

private theorem shift_eq (offset : Nat) (d : Option Nat) (finite : d.isSome) :
    leg (shift offset d) = leg d + offset := by
  cases d <;> simp_all [leg,shift] <;> omega

private theorem sumShift {V : Type} {actual base : V → Nat} (xs : List V) (c : Nat)
    (bound : ∀ x ∈ xs, actual x ≤ base x + c) :
    (xs.map actual).sum ≤ (xs.map base).sum + xs.length*c := by
  induction xs with
  | nil => simp
  | cons v xs ih =>
    have one := bound v (by simp)
    have tail := ih (fun x hx => bound x (by simp [hx]))
    simp only [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul]
    omega

private theorem sumExactShift {V : Type} {actual base : V → Nat} (xs : List V) (c : Nat)
    (bound : ∀ x ∈ xs, actual x = base x + c) :
    (xs.map actual).sum = (xs.map base).sum + xs.length*c := by
  induction xs with
  | nil => simp
  | cons v xs ih =>
    have one := bound v (by simp)
    have tail := ih (fun x hx => bound x (by simp [hx]))
    simp only [List.map_cons,List.sum_cons,List.length_cons,Nat.succ_mul]
    omega

theorem strictProfileGain {r t r' t' : Rel n} {inside : Fin n → Bool} {a b g w u i h}
    (old : BranchView r t (fun x => inside x = true) a b g)
    (new : BranchView r' t' (fun x => inside x = true) a b g)
    (distinct : a ≠ b)
    (same : ∀ y z, ¬inside y = true → ¬inside z = true → (r y z ↔ r' y z))
    (hw : ¬inside w = true) (hu : ¬inside u = true)
    (ha : ¬inside a = true) (hb : ¬inside b = true)
    (lengths : GateLengths r w u a b i g h)
    (attached : ∀ x, inside x = true → AttachedAt t' a b g x)
    (gain : (((List.finRange n).filter inside).map (interiorScore t a b g)).sum <
            (((List.finRange n).filter inside).map (interiorScore t' a b g)).sum) :
    residual r w u < residual r' w u := by
  apply localGain old new distinct same hw hu
  let xs := (List.finRange n).filter inside
  have member {x} (hmem : x ∈ xs) : inside x = true := (List.mem_filter.mp hmem).2
  have upper := sumShift (actual := term r w u) (base := interiorScore t a b g) xs (i+h)
    (fun x hx => by
      rw [localTerms old lengths hw hu (member hx)]
      unfold interiorScore
      have h1 := shift_le i (bestVia t a b x 0 g)
      have h2 := shift_le h (bestVia (Flip t) b a x 0 g)
      omega)
  have lens := keepLengths old new distinct same hw hu ha hb lengths
  have lower := sumExactShift (actual := term r' w u) (base := interiorScore t' a b g) xs (i+h)
    (fun x hx => by
      obtain ⟨he,hf⟩ := attached x (member hx)
      rw [localTerms new lens hw hu (member hx), shift_eq _ _ he, shift_eq _ _ hf]
      unfold interiorScore
      omega)
  change (xs.map (interiorScore t a b g)).sum < (xs.map (interiorScore t' a b g)).sum at gain
  change (xs.map (term r w u)).sum < (xs.map (term r' w u)).sum
  omega


private theorem viaGrowth (t : Rel n) (a b x : Fin n) (s k : Nat) :
    leg (bestVia t a b x 0 (s+k)) ≤ leg (bestVia t a b x 0 s) + k := by
  unfold bestVia via
  cases optDist t a x <;> cases optDist t b x <;> simp [earlier,leg] <;> omega

-- The earlier terminal has no local exit to x, and the later one reaches x.
private theorem viaExactGrowth {t : Rel n} {a b x : Fin n} (s k : Nat)
    (missing : optDist t a x = none) (present : (optDist t b x).isSome) :
    leg (bestVia t a b x 0 (s+k)) = leg (bestVia t a b x 0 s) + k := by
  unfold bestVia via
  cases hd : optDist t b x <;> simp_all [earlier,leg] <;> omega

def PureAt (t : Rel n) (a b x : Fin n) : Prop :=
  optDist t a x = none ∧ (optDist t b x).isSome ∧
  optDist (Flip t) b x = none ∧ (optDist (Flip t) a x).isSome

theorem pureAt_attached {t : Rel n} {a b x : Fin n} (g : Nat) (hp : PureAt t a b x) :
    AttachedAt t a b g x := by
  obtain ⟨ha,hb,hb',ha'⟩ := hp
  unfold AttachedAt bestVia via
  cases d : optDist t b x <;> cases e : optDist (Flip t) a x <;> simp_all [earlier]

theorem width_suffices {t pure : Rel n} {a b : Fin n} (xs : List (Fin n)) (s k : Nat)
    (isPure : ∀ x ∈ xs, PureAt pure a b x)
    (win : (xs.map (interiorScore t a b s)).sum < (xs.map (interiorScore pure a b s)).sum) :
    (xs.map (interiorScore t a b (s+k))).sum < (xs.map (interiorScore pure a b (s+k))).sum := by
  have upper := sumShift (actual := interiorScore t a b (s+k)) (base := interiorScore t a b s)
    xs (k+k) (fun x _ => by
      unfold interiorScore
      have e := viaGrowth t a b x s k
      have f := viaGrowth (Flip t) b a x s k
      omega)
  have lower := sumExactShift (actual := interiorScore pure a b (s+k)) (base := interiorScore pure a b s)
    xs (k+k) (fun x hx => by
      obtain ⟨ha,hb,hb',ha'⟩ := isPure x hx
      unfold interiorScore
      rw [viaExactGrowth s k ha hb,viaExactGrowth s k hb' ha']
      omega)
  omega


-- This version also applies to an interior gate that the chosen source cannot reach.
def series (p q : Option Nat) : Option Nat := p.bind (fun i => shift i q)

private theorem seriesFits {n' : Nat} {r : Rel n} {t : Rel n'} {s v y x k} :
    Fits (series (optDist r s v) (optDist t y x)) k ↔
      ∃ i j, Walk r s v i ∧ Walk t y x j ∧ i+j ≤ k := by
  constructor
  · rintro ⟨l,hl,hk⟩
    cases hp : optDist r s v with
    | none => simp [series,hp] at hl
    | some i =>
      cases hq : optDist t y x with
      | none => simp [series,shift,hp,hq] at hl
      | some j =>
        simp [series,shift,hp,hq] at hl
        exact ⟨i,j,(shortest_iff_opt.mpr hp).1,(shortest_iff_opt.mpr hq).1,by omega⟩
  · rintro ⟨i,j,p,q,hij⟩
    obtain ⟨l,hp,hl⟩ := fits_dist.mpr (show Within r s v i from ⟨i,p,Nat.le_refl _⟩)
    obtain ⟨m,hq,hm⟩ := fits_dist.mpr (show Within t y x j from ⟨j,q,Nat.le_refl _⟩)
    exact ⟨l+m,by simp [series,shift,hp,hq],by omega⟩

noncomputable def gateMinimum (r t : Rel n) (s a b x : Fin n) :=
  earlier (series (optDist r s a) (optDist t a x)) (series (optDist r s b) (optDist t b x))

theorem entryOptional {r t : Rel n} {inside a b s x}
    (cut : EntryBoundary r t inside a b) (hs : ¬inside s) (hx : inside x) :
    optDist r s x = gateMinimum r t s a b x := by
  apply fits_ext
  intro k
  rw [fits_dist,gateMinimum,fits_earlier,seriesFits,seriesFits]
  constructor
  · rintro ⟨l,p,hl⟩
    obtain ⟨v,i,j,hv,pre,q,hij⟩ := lastEntrance cut hs (walk_iff_steps.mp p) hx
    rcases hv with rfl | rfl
    · exact Or.inl ⟨i,j,walk_iff_steps.mpr pre,walk_iff_steps.mpr q,by omega⟩
    · exact Or.inr ⟨i,j,walk_iff_steps.mpr pre,walk_iff_steps.mpr q,by omega⟩
  · have join {v i j} (p : Walk r s v i) (q : Walk t v x j) (bound : i+j ≤ k) :
        Within r s x k := ⟨_,appendWalk p (walk_iff_steps.mpr ((walk_iff_steps.mp q).lift cut.sub)),bound⟩
    rintro (⟨i,j,p,q,bound⟩ | ⟨i,j,p,q,bound⟩)
    · exact join p q bound
    · exact join p q bound

end ChordalMaximum.BranchWalks
