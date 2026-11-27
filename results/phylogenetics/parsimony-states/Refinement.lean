import CommonTaxa

namespace CommonTaxa
open ExactScore ConvexAdjacency FitchRecords

private theorem childChoice (l r : Tree σ) (z : σ) (hz : (fitch (.fork l r)).active z) :
    ∃ x y, (fitch l).active x ∧ (fitch r).active y ∧ (x=z ∨ y=z) ∧
      (fitch (.fork l r)).score = (fitch l).score + (fitch r).score +
        (bit (x ≠ z) + bit (y ≠ z)) := by
  classical
  by_cases h : ∃ w, (fitch l).active w ∧ (fitch r).active w
  · simp [fitch,combine,h] at hz
    exact ⟨z,z,hz.1,hz.2,Or.inl rfl,by simp [fitch,combine,h,bit]⟩
  · simp [fitch,combine,h] at hz
    rcases hz with hl|hr
    · obtain ⟨y,hy⟩ := active_exists r
      have ne : y ≠ z := fun eq => h ⟨z,hl,eq ▸ hy⟩
      exact ⟨z,y,hl,hy,Or.inl rfl,by simp [fitch,combine,h,bit,ne]⟩
    · obtain ⟨x,hx⟩ := active_exists l
      have ne : x ≠ z := fun eq => h ⟨z,eq ▸ hx,hr⟩
      exact ⟨x,z,hx,hr,Or.inr rfl,by simp [fitch,combine,h,bit,ne]⟩

-- Every fresh tag occurs at a leaf. An equal-state child inherits its parent's
-- tag, which ensures that separating optimal components is a leaf refinement.
private theorem tagTree (t : Tree σ) (z : σ) (hz : (fitch t).active z)
    (tag start : Nat) :
    ∃ (n : Nat) (v : Tree (σ × Nat)) (e : Extension v),
      v.map Prod.fst = t ∧ label e = (z,tag) ∧ costAt e (label e) = n ∧
      (fitch t).score = n ∧ tag ∈ (leaves v).map Prod.snd ∧
      ∀ i, start ≤ i → i < start+n → i ∈ (leaves v).map Prod.snd := by
  classical
  induction t generalizing z tag start with
  | leaf w =>
    change w=z at hz
    subst w
    exact ⟨0,.leaf (z,tag),.leaf _,rfl,rfl,by simp [costAt,label,bit],rfl,by simp [leaves],by omega⟩
  | fork l r il ir =>
    obtain ⟨x,y,hx,hy,one,sc⟩ := childChoice l r z hz
    let tx := if x=z then tag else start
    let ty := if y=z then tag else start
    let m : Nat := if x=z ∧ y=z then 0 else 1
    obtain ⟨nl,vl,el,backL,labL,costL,scoreL,usedL,rangeL⟩ := il x hx tx (start+m)
    obtain ⟨nr,vr,er,backR,labR,costR,scoreR,usedR,rangeR⟩ := ir y hy ty (start+m+nl)
    let n := nl+nr+m
    refine ⟨n,.fork vl vr,.fork (z,tag) el er,by simp [Tree.map,backL,backR],rfl,?_,?_,?_,?_⟩
    · change costAt el (z,tag) + costAt er (z,tag) + bit ((z,tag) ≠ (z,tag)) = _
      rw [shiftCost el (z,tag),shiftCost er (z,tag),costL,costR,labL,labR]
      by_cases a : x=z <;> by_cases b : y=z <;> simp_all [m,tx,ty,n,bit] <;> omega
    · by_cases a : x=z <;> by_cases b : y=z <;> simp_all [m,n,bit] <;> omega
    · simp only [leaves,List.map_append,List.mem_append]
      rcases one with h|h
      · exact Or.inl (by simpa [tx,h] using usedL)
      · exact Or.inr (by simpa [ty,h] using usedR)
    · intro i lo hi
      simp only [leaves,List.map_append,List.mem_append]
      by_cases first : i < start+m
      · have eq : i=start := by dsimp [m] at first; split at first <;> omega
        subst i
        by_cases a : x=z
        · have b : y ≠ z := by intro b; simp [m,a,b] at first
          exact Or.inr (by simpa [ty,b] using usedR)
        · exact Or.inl (by simpa [tx,a] using usedL)
      · by_cases left : i < start+m+nl
        · exact Or.inl (rangeL i (by omega) left)
        · exact Or.inr (rangeR i (by omega) (by dsimp [n] at hi; omega))

private theorem mapCongr (t : Tree X) (f g : X → σ) (h : ∀ x ∈ leaves t, f x = g x) :
    t.map f = t.map g := by
  induction t with
  | leaf x => simp [Tree.map,h x (by simp [leaves])]
  | fork l r il ir =>
    simp only [Tree.map]
    rw [il (fun x hx => h x (List.mem_append_left _ hx)),
        ir (fun x hx => h x (List.mem_append_right _ hx))]

private theorem realizeTags (t : Tree X) (c : X → σ) (nd : (leaves t).Nodup)
    (v : Tree (σ × Nat)) (back : v.map Prod.fst = t.map c) :
    ∃ tags : X → Nat, t.map (fun x => (c x,tags x)) = v := by
  classical
  induction t generalizing v with
  | leaf x =>
    cases v with
    | leaf p => exact ⟨fun _ => p.2,congrArg Tree.leaf (Prod.ext (Tree.leaf.inj back).symm rfl)⟩
    | fork => contradiction
  | fork l r il ir =>
    cases v with
    | leaf => contradiction
    | fork vl vr =>
      obtain ⟨nl,nr,disjoint⟩ := List.nodup_append.mp nd
      obtain ⟨tl,hl⟩ := il nl vl (Tree.fork.inj back).1
      obtain ⟨tr,hr⟩ := ir nr vr (Tree.fork.inj back).2
      let tag (x : X) := if x ∈ leaves l then tl x else tr x
      refine ⟨tag,?_⟩
      simp only [Tree.map,Tree.fork.injEq]
      constructor
      · rw [←hl]; exact mapCongr _ _ _ (by intro x hx; simp [tag,hx])
      · rw [←hr]; exact mapCongr _ _ _ (by intro x hx; have hn : x ∉ leaves l := fun h => disjoint x h x hx rfl; simp [tag,hn])

private theorem costMap (f : σ → τ) {t : Tree σ} (e : Extension t) (z : σ) :
    costAt (mapExt f e) (f z) ≤ costAt e z := by
  induction e generalizing z with
  | leaf x => by_cases h : x=z <;> simp [mapExt,costAt,bit,h] <;> split <;> omega
  | fork w l r il ir =>
    have hl := il w
    have hr := ir w
    by_cases h : w=z
    · subst z; simp [mapExt,costAt,bit]; omega
    · simp [mapExt,costAt,bit,h]; split <;> omega

private theorem mappedLabel (f : σ → τ) {v : Tree σ} (e : Extension v) : label (mapExt f e) = f (label e) := by cases e <;> rfl

theorem coarsen (t : Tree X) (c : X → σ) (f : σ → τ) :
    score t (f ∘ c) ≤ score t c := by
  obtain ⟨e,h⟩ := (exactScore (t.map c)).2
  have le := (exactScore ((t.map c).map f)).1 (mapExt f e)
  have lab : label (mapExt f e) = f (label e) := mappedLabel f e
  rw [lab] at le
  have cost := costMap f e (label e)
  unfold score
  rw [←mapMap]
  omega

theorem convexRefine (t u : Tree X) (taxa : ∀ x, x ∈ leaves t) (nd : (leaves t).Nodup)
    (c : X → σ) : ∃ a : Used X,
      score t a.c = (a.names.length : Int)-1 ∧ score t a.c = score t c ∧ score u c ≤ score u a.c := by
  classical
  obtain ⟨z,hz⟩ := active_exists (t.map c)
  obtain ⟨n,v,e,back,_,cost,sc,zero,range⟩ := tagTree (t.map c) z hz 0 1
  obtain ⟨tags,tagsEq⟩ := realizeTags t c nd v back
  let d (x : X) := (c x,tags x)
  obtain ⟨a,j,hj,eq⟩ := restrictImage t taxa d
  have upper := (exactScore v).1 e
  have le : score t d ≤ n := by unfold score; change (fitch (t.map (fun x => (c x,tags x)))).score ≤ _; rw [tagsEq]; omega
  have orig : score t c = n := sc
  have mono (w : Tree X) : score w c ≤ score w d := coarsen w d Prod.fst
  have lower := stateLower (t.map a.c) a.names a.distinct (by
    rw [mappedLeaves]
    intro y _
    obtain ⟨x,rfl⟩ := a.onto y
    exact List.mem_map.mpr ⟨x,taxa x,rfl⟩)
  have enough : n+1 ≤ a.names.length := by
    have sub : List.range (n+1) ⊆ a.names.map (fun s => (j s).2) := by
      intro i hi
      have hi' := List.mem_range.mp hi
      have mem : i ∈ (leaves v).map Prod.snd := by
        by_cases h : i=0
        · simpa [h] using zero
        · exact range i (by omega) (by omega)
      rw [←tagsEq,mappedLeaves,List.map_map] at mem
      obtain ⟨x,_,h⟩ := List.mem_map.mp mem
      exact List.mem_map.mpr ⟨a.c x,a.full _,by simpa [hj,d] using h⟩
    simpa using (List.nodup_range.length_le_of_subset sub)
  change (a.names.length : Int)-1 ≤ score t a.c at lower
  have same := eq t
  have m := mono t
  refine ⟨a,by omega,by omega,?_⟩
  rw [eq]; exact mono u

end CommonTaxa
