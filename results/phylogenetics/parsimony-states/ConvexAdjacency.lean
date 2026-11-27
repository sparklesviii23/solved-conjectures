import FitchRecords

namespace ConvexAdjacency
open ExactScore FitchRecords MergerBound

def leaves : Tree σ → List σ
  | .leaf x => [x]
  | .fork l r => leaves l ++ leaves r

def links {t : Tree σ} : Extension t → σ → List (σ × σ)
  | .leaf x, y => [(x,y)]
  | .fork z l r, y => (z,y)::(links l z ++ links r z)

-- Add at most one discovery edge when arriving at a vertex.
private theorem arrive (g : StateTree σ vs es) (hp : p ∈ vs) (x : σ) :
    ∃ ws fs, StateTree σ ws fs ∧ vs ⊆ ws ∧ x ∈ ws ∧
      ∀ e ∈ fs, e ∈ es ∨ e = (x,p) := by
  classical
  by_cases hx : x ∈ vs
  · exact ⟨vs,es,g,fun _ h => h,hx,fun _ h => Or.inl h⟩
  · refine ⟨x::vs,(x,p)::es,.attach g p x hp hx,?_,by simp,?_⟩
    · intro a ha; simp [ha]
    · intro e he; exact (List.mem_cons.mp he).symm

private theorem walk {t : Tree σ} (a : Extension t) (g : StateTree σ vs es) (hp : p ∈ vs) :
    ∃ ws fs, StateTree σ ws fs ∧ vs ⊆ ws ∧ leaves t ⊆ ws ∧
      ∀ e ∈ fs, e ∈ es ∨ e ∈ links a p := by
  induction a generalizing vs es p with
  | leaf x =>
    obtain ⟨ws,fs,g',sub,hx,he⟩ := arrive g hp x
    refine ⟨ws,fs,g',sub,?_,?_⟩
    · simpa [leaves] using hx
    · simpa [links] using he
  | fork z l r il ir =>
    obtain ⟨w,f,g0,h0,hz,e0⟩ := arrive g hp z
    obtain ⟨wl,fl,gl,sl,hl,el⟩ := il g0 hz
    obtain ⟨wr,fr,gr,sr,hr,er⟩ := ir gl (sl hz)
    refine ⟨wr,fr,gr,fun _ h => sr (sl (h0 h)),?_,?_⟩
    · intro x hx
      rcases List.mem_append.mp hx with h|h
      · exact sr (hl h)
      · exact hr h
    · intro e he
      simp only [links,List.mem_cons,List.mem_append]
      rcases er e he with hf|h
      · rcases el e hf with hf|h
        · rcases e0 e hf with h|h
          · exact Or.inl h
          · exact Or.inr (Or.inl h)
        · exact Or.inr (Or.inr (Or.inl h))
      · exact Or.inr (Or.inr (Or.inr h))

theorem discovery {t : Tree σ} (a : Extension t) :
    ∃ vs es, StateTree σ vs es ∧ leaves t ⊆ vs ∧ es ⊆ links a (label a) := by
  obtain ⟨vs,es,g,_,hl,he⟩ := walk (p := label a) a (.root (label a)) (by simp)
  exact ⟨vs,es,g,hl,fun e h => (he e h).resolve_left (by simp)⟩

private theorem treeFacts (g : StateTree σ vs es) :
    vs.Nodup ∧ es.Nodup ∧ vs.length = es.length+1 ∧
      ∀ e ∈ es, e.1 ∈ vs ∧ e.2 ∈ vs ∧ e.1 ≠ e.2 := by
  induction g with
  | root => simp
  | attach old p c hp fresh ih =>
    obtain ⟨nv,ne,len,ends⟩ := ih
    have he : (c,p) ∉ _ := fun h => fresh (ends _ h).1
    refine ⟨List.nodup_cons.mpr ⟨fresh,nv⟩, List.nodup_cons.mpr ⟨he,ne⟩, by simp [len],?_⟩
    intro e h
    rcases List.mem_cons.mp h with rfl|h
    · exact ⟨by simp,by simp [hp],fun eq => fresh ((show c=p from eq).symm ▸ hp)⟩
    · obtain ⟨a,b,n⟩ := ends e h
      exact ⟨by simp [a],by simp [b],n⟩

def changes [DecidableEq σ] (ls : List (σ × σ)) := ls.filter (fun e => decide (e.1 ≠ e.2))

private theorem countCost [DecidableEq σ] {t : Tree σ} (a : Extension t) (p : σ) :
    (changes (links a p)).length = costAt a p := by
  induction a generalizing p with
  | leaf x => by_cases h : x=p <;> simp [changes,links,costAt,bit,h]
  | fork z l r il ir =>
    have hl := il z
    have hr := ir z
    simp only [changes] at *
    by_cases h : z=p <;> simp [links,List.filter_append,h,costAt,bit] at hl hr ⊢ <;> omega

theorem stateLower [DecidableEq σ] (t : Tree σ) (xs : List σ) (nd : xs.Nodup)
    (used : xs ⊆ leaves t) : (xs.length : Int) - 1 ≤ (fitch t).score := by
  obtain ⟨a,ha⟩ := (exactScore t).2
  obtain ⟨vs,es,g,hl,he⟩ := discovery a
  obtain ⟨_,ne,len,ends⟩ := treeFacts g
  have h1 := nd.length_le_of_subset (fun _ hx => hl (used hx))
  have sub : es ⊆ changes (links a (label a)) := by
    intro e h; exact List.mem_filter.mpr ⟨he h,decide_eq_true (ends e h).2.2⟩
  have h2 := ne.length_le_of_subset sub
  have h3 := countCost a (label a)
  omega

def mapExt (f : σ → τ) {t : Tree σ} : Extension t → Extension (t.map f)
  | .leaf x => .leaf (f x)
  | .fork z l r => .fork (f z) (mapExt f l) (mapExt f r)

private theorem mapLinks (f : σ → τ) {t : Tree σ} (a : Extension t) (p : σ) :
    links (mapExt f a) (f p) = (links a p).map (fun e => (f e.1,f e.2)) := by
  induction a generalizing p <;> simp_all [mapExt,links,List.map_append]

private theorem change_cons {β} [DecidableEq β] (p : β × β) (ps : List (β × β)) :
        (changes (p::ps)).length = (changes ps).length + (if p.1=p.2 then 0 else 1) := by
  by_cases ep : p.1=p.2 <;> simp [changes,ep]

private theorem saves [DecidableEq σ] [DecidableEq τ] (f : σ → τ) (ls : List (σ × σ)) :
    let ms := ls.map (fun e => (f e.1,f e.2))
    (changes ms).length ≤ (changes ls).length ∧
    (∀ e ∈ ls, e.1 ≠ e.2 → f e.1 = f e.2 → (changes ms).length < (changes ls).length) := by
  induction ls with
  | nil => simp [changes]
  | cons q qs ih =>
    obtain ⟨le,lt⟩ := ih
    simp only [List.map_cons,change_cons]
    by_cases eq : q.1=q.2
    · simp only [eq, ↓reduceIte,Nat.add_zero]
      refine ⟨le,?_⟩
      intro e he hn hf
      rcases List.mem_cons.mp he with rfl|h
      · exact False.elim (hn eq)
      · exact lt e h hn hf
    · by_cases eq' : f q.1=f q.2
      · simp only [eq,eq', ↓reduceIte,Nat.add_zero]
        exact ⟨by omega,fun _ _ _ _ => by omega⟩
      · simp only [eq,eq', ↓reduceIte,Nat.add_le_add_iff_right,Nat.add_lt_add_iff_right]
        refine ⟨le,?_⟩
        intro e he hn hf
        rcases List.mem_cons.mp he with rfl|h
        · exact False.elim (eq' hf)
        · exact lt e h hn hf

theorem mappedLeaves (t : Tree σ) (f : σ → τ) :
    leaves (t.map f) = (leaves t).map f := by
  induction t <;> simp_all [Tree.map,leaves,List.map_append]

private theorem mergedLower [DecidableEq σ] (t : Tree σ) (vs : List σ) (nv : vs.Nodup)
    (allUsed : vs ⊆ leaves t) (c p : σ) (hc : c ∈ vs) :
    (vs.length : Int) - 2 ≤ (fitch (t.map (project ∘ encode c p))).score := by
  let f := project ∘ encode c p
  let rest := vs.erase c
  have nd : rest.Nodup := nv.erase c
  have unique (x y : σ) (hx : x ∈ rest) (hy : y ∈ rest) (eq : f x = f y) : x=y := by
    have xc : x≠c := fun h => nv.not_mem_erase (h ▸ hx)
    have yc : y≠c := fun h => nv.not_mem_erase (h ▸ hy)
    simp only [f,Function.comp_apply,encode,xc,yc, ↓reduceIte] at eq
    by_cases xp : x=p <;> by_cases yp : y=p <;>
      simp_all [project]
  have mappedNd : (rest.map f).Nodup :=
    List.pairwise_map.mpr (nd.imp_of_mem (fun hx hy h eq => h (unique _ _ hx hy eq)))
  have used : rest.map f ⊆ leaves (t.map f) := by
    rw [mappedLeaves]
    intro x hx
    obtain ⟨y,hy,rfl⟩ := List.mem_map.mp hx
    exact List.mem_map.mpr ⟨y,allUsed (List.mem_of_mem_erase hy),rfl⟩
  have lo := stateLower (t.map f) (rest.map f) mappedNd used
  simp only [List.length_map,rest,List.length_erase_of_mem hc] at lo
  change _ ≤ (fitch (t.map f)).score
  omega

-- σ is the alphabet actually observed at the leaves. Every discovery edge
-- of an optimal convex extension then lowers the minimum by exactly one.
theorem convexAdjacency [DecidableEq σ] (t : Tree σ) (xs : List σ) (nd : xs.Nodup)
    (covers : ∀ x, x ∈ xs) (observed : ∀ x, x ∈ leaves t)
    (convex : (fitch t).score = (xs.length : Int)-1) :
    ∃ vs es, StateTree σ vs es ∧ (∀ x, x ∈ vs) ∧ (es.length : Int) = (fitch t).score ∧
      ∀ e ∈ es, drop t e = 1 := by
  obtain ⟨a,ha⟩ := (exactScore t).2
  obtain ⟨vs,es,g,hl,he⟩ := discovery a
  obtain ⟨nv,_,len,ends⟩ := treeFacts g
  have full (x : σ) : x ∈ vs := hl (observed x)
  have h1 := nd.length_le_of_subset (fun x _ => full x)
  have h2 := nv.length_le_of_subset (fun x _ => covers x)
  refine ⟨vs,es,g,full,by omega,?_⟩
  intro e edge
  let f := project ∘ encode e.1 e.2
  obtain ⟨hc,_,ne⟩ := ends e edge
  have same : f e.1 = f e.2 := by simp [f,Function.comp_def,encode,project,Ne.symm ne]
  have saved := (saves f (links a (label a))).2 e (he edge) ne same
  rw [←mapLinks] at saved
  have changed := countCost (mapExt f a) (f (label a))
  have old := countCost a (label a)
  have lab : label (mapExt f a) = f (label a) := by cases a <;> rfl
  have minCost := (exactScore (t.map f)).1 (mapExt f a)
  rw [lab] at minCost
  have lo := mergedLower t vs nv (fun x _ => observed x) e.1 e.2 hc
  change (fitch t).score - (fitch (t.map f)).score = 1
  change _ ≤ (fitch (t.map f)).score at lo
  omega

theorem commonMerger [DecidableEq σ] (t u : Tree σ) (xs : List σ) (nd : xs.Nodup)
    (covers : ∀ x, x ∈ xs) (observed : ∀ x, x ∈ leaves t)
    (convex : (fitch t).score = (xs.length : Int)-1)
    (margin : (fitch u).score < 2 * (fitch t).score)
    (optimal : ∀ e : σ × σ, e.1 ≠ e.2 →
      (fitch (u.map (project ∘ encode e.1 e.2))).score -
      (fitch (t.map (project ∘ encode e.1 e.2))).score ≤ (fitch u).score - (fitch t).score) :
    ∃ e : σ × σ, e.1 ≠ e.2 ∧ drop t e = 1 ∧ drop u e = 1 := by
  obtain ⟨vs,es,g,full,len,allEdges⟩ := convexAdjacency t xs nd covers observed convex
  obtain ⟨e,he,small⟩ := smallDrop u g full (by omega)
  have ne := ((treeFacts g).2.2.2 e he).2.2
  have lt := allEdges e he
  have bound := optimal e ne
  refine ⟨e,ne,lt,?_⟩
  unfold drop at *
  omega

end ConvexAdjacency
