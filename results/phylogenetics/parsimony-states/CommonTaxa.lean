import ConvexAdjacency

namespace CommonTaxa
open ExactScore ConvexAdjacency FitchRecords MergerBound

noncomputable def score (t : Tree X) (c : X → σ) := (fitch (t.map c)).score

-- A bound on every character, including relabelings into a different alphabet.
def Bound (t u : Tree X) (k : Int) :=
  ∀ (σ : Type) (c : X → σ), score u c - score t c ≤ k

structure Used (X : Type) where
  S : Type
  c : X → S
  names : List S
  distinct : names.Nodup
  full : ∀ x, x ∈ names
  onto : ∀ y, ∃ x, c x = y

def Opt (t u : Tree X) (k : Int) (a : Used X) :=
  score t a.c = (a.names.length : Int)-1 ∧ score u a.c - score t a.c = k

private theorem eraseMerge (a : Used X) [DecidableEq a.S] (p q : a.S) (ne : p ≠ q) :
    ∃ (b : Used X) (j : b.S → Option a.S), (∀ {x y}, j x = j y → x=y) ∧
      b.names.length + 1 = a.names.length ∧
      (∀ x, j (b.c x) = project (encode p q (a.c x))) := by
  classical
  let R := {x : a.S // x ≠ p}
  let merge (x : a.S) : R := if h : x=p then ⟨q,Ne.symm ne⟩ else ⟨x,h⟩
  let j (x : R) : Option a.S := if x.val=q then none else some x.val
  let rest := a.names.erase p
  have mem (x : a.S) : x ∈ rest ↔ x ≠ p := by
    constructor
    · intro h eq; exact a.distinct.not_mem_erase (eq ▸ h)
    · intro h; exact (List.mem_erase_of_ne h).mpr (a.full x)
  let names := rest.pmap (fun x (h : x ≠ p) => (⟨x,h⟩ : R)) (fun x hx => (mem x).mp hx)
  have vals : names.map Subtype.val = rest := by simp [names,List.map_pmap,List.pmap_eq_map]
  have nd : names.Nodup := by
    have hn : (names.map Subtype.val).Nodup := vals ▸ a.distinct.erase p
    exact (List.pairwise_map.mp hn).imp (fun h eq => h (congrArg Subtype.val eq))
  have full (x : R) : x ∈ names := by
    have hx : x.val ∈ names.map Subtype.val := vals ▸ (mem _).mpr x.property
    obtain ⟨y,hy,he⟩ := List.mem_map.mp hx
    exact Subtype.ext he ▸ hy
  have onto (y : R) : ∃ x, merge (a.c x) = y := by
    obtain ⟨x,h⟩ := a.onto y.val
    exact ⟨x,by apply Subtype.ext; simp [h,merge,y.property]⟩
  refine ⟨⟨R,merge ∘ a.c,names,nd,full,onto⟩,j,?_,?_,?_⟩
  · intro x y eq
    apply Subtype.ext
    by_cases hx : x.val=q <;> by_cases hy : y.val=q <;> simp_all [j]
  · have hl := congrArg List.length vals
    have hr := List.length_erase_of_mem (a.full p)
    simp only [List.length_map] at hl
    have hp := List.length_pos_of_mem (a.full p)
    change names.length + 1 = _
    dsimp [rest] at hl
    omega
  · intro x
    change j (merge (a.c x)) = _
    by_cases hp : a.c x=p <;> by_cases hq : a.c x=q <;> simp_all [j,merge,project,encode]

private theorem realizeMerger (t u : Tree X) (k : Int) (a : Used X) [DecidableEq a.S]
    (ha : Opt t u k a) (p q : a.S) (ne : p ≠ q)
    (dt : drop (t.map a.c) (p,q) = 1) (du : drop (u.map a.c) (p,q) = 1) :
    ∃ b : Used X, Opt t u k b ∧ b.names.length + 1 = a.names.length ∧
      ∀ x y, b.c x = b.c y ↔ project (encode p q (a.c x)) = project (encode p q (a.c y)) := by
  obtain ⟨lo,gap⟩ := ha
  unfold score at lo gap
  obtain ⟨b,j,inj,len,agree⟩ := eraseMerge a p q ne
  have transport (v : Tree X) : score v b.c =
      (fitch ((v.map a.c).map (project ∘ encode p q))).score := by
    have h := congrArg Summary.score (mapSummary j inj (v.map b.c))
    rw [mapMap] at h ⊢
    have eq : j ∘ b.c = (project ∘ encode p q) ∘ a.c := funext agree
    exact (eq ▸ h.symm)
  have hb : Opt t u k b := by
    unfold Opt
    rw [transport,transport]
    unfold drop at dt du
    dsimp only at dt du
    constructor <;> omega
  refine ⟨b,hb,len,?_⟩
  intro x y
  rw [←agree,←agree]
  exact ⟨congrArg j,fun h => inj h⟩

theorem descend (t u : Tree X) (taxa : ∀ x, x ∈ leaves t) (k : Int)
    (bound : Bound t u k) (a : Used X) (ha : Opt t u k a) :
    ∃ b : Used X, Opt t u k b ∧ (b.names.length : Int) ≤ k+1 := by
  classical
  by_cases done : (a.names.length : Int) ≤ k+1
  · exact ⟨a,ha,done⟩
  have observed (y : a.S) : y ∈ leaves (t.map a.c) := by
    obtain ⟨x,rfl⟩ := a.onto y
    rw [mappedLeaves]
    exact List.mem_map.mpr ⟨x,taxa x,rfl⟩
  obtain ⟨lo,gap⟩ := ha
  unfold score at lo gap
  obtain ⟨⟨p,q⟩,ne,dt,du⟩ := commonMerger (t.map a.c) (u.map a.c) a.names
    a.distinct a.full observed lo (by omega) (by
      intro e _
      rw [mapMap,mapMap]
      rw [gap]
      exact bound _ _)
  obtain ⟨b,hb,len,_⟩ := realizeMerger t u k a ⟨lo,gap⟩ p q ne dt du
  exact descend t u taxa k bound b hb
termination_by a.names.length
decreasing_by omega

-- A competing merged taxon map cannot exceed the original signed optimum.
private theorem mergerFloor (t u : Tree X) (k : Int) (a : Used X) [DecidableEq a.S]
    (bound : Bound t u k) (opt : Opt t u k a) (p q : a.S) :
    drop (t.map a.c) (p,q) ≤ drop (u.map a.c) (p,q) := by
  let f := project ∘ encode p q
  have mx := bound _ (f ∘ a.c)
  have gap := opt.2
  unfold score at mx gap
  rw [←mapMap u a.c f,←mapMap t a.c f] at mx
  unfold drop
  dsimp only [f,Prod.fst,Prod.snd] at mx ⊢
  omega

theorem pairCountDescent (t u : Tree X) (k : Int) (a : Used X) [DecidableEq a.S]
    (bound : Bound t u k) (opt : Opt t u k a) (p q : a.S) (ne : p ≠ q)
    (low : drop (t.map a.c) (p,q) = 1)
    (count : total (hit p q) (records (u.map a.c)) ≤ 1) :
    total (hit p q) (records (u.map a.c)) = 1 ∧ drop (u.map a.c) (p,q) = 1 ∧
    ∃ b : Used X, Opt t u k b ∧ b.names.length + 1 = a.names.length ∧
      ∀ x y, b.c x = b.c y ↔ project (encode p q (a.c x)) = project (encode p q (a.c y)) := by
  have floor := mergerFloor t u k a bound opt p q
  have ceiling : drop (u.map a.c) (p,q) ≤ _ := arbitraryPair (u.map a.c) p q ne
  have high : drop (u.map a.c) (p,q) = 1 := by omega
  exact ⟨by omega,high,realizeMerger t u k a opt p q ne low high⟩

-- At r=k+1 the usual strict average is unavailable. A single record
-- deficit in the adjacency tree still suffices to reduce the optimizer.
theorem boundaryDescent (t u : Tree X) (taxa : ∀ x, x ∈ leaves t) (k : Int)
    (bound : Bound t u k) (a : Used X) [DecidableEq a.S] (ha : Opt t u k a)
    (boundary : (a.names.length : Int) = k+1) :
    ∃ vs es, StateTree a.S vs es ∧ (∀ x, x ∈ vs) ∧ (es.length : Int) = k ∧
      (∀ e ∈ es, drop (t.map a.c) e = 1) ∧
      ((∃ s ∈ records (u.map a.c), total (fun e => hit e.1 e.2 s) es < rank vs s) →
        ∃ b : Used X, Opt t u k b ∧ (b.names.length : Int) = k) := by
  have obs (y : a.S) : y ∈ leaves (t.map a.c) := by
    obtain ⟨x,rfl⟩ := a.onto y
    rw [mappedLeaves]
    exact List.mem_map.mpr ⟨x,taxa x,rfl⟩
  obtain ⟨lo,gap⟩ := ha
  unfold score at lo gap
  obtain ⟨vs,es,g,full,len,edges⟩ :=
    convexAdjacency (t.map a.c) a.names a.distinct a.full obs lo
  refine ⟨vs,es,g,full,by omega,edges,?_⟩
  rintro ⟨s,hs,deficit⟩
  have small : ∃ e ∈ es, drop (u.map a.c) e ≤ 1 := by
    apply Classical.byContradiction
    intro hn
    have blocked e (he : e ∈ es) : 2 ≤ drop (u.map a.c) e := by
      have h : ¬ drop (u.map a.c) e ≤ 1 := fun le => hn ⟨e,he,le⟩
      omega
    have tight := (mergerEquality (u.map a.c) g full (by omega) blocked).2 s hs
    omega
  obtain ⟨⟨p,q⟩,he,smallDrop⟩ := small
  have dt := edges (p,q) he
  have floor := mergerFloor t u k a bound ⟨lo,gap⟩ p q
  have du : drop (u.map a.c) (p,q) = 1 := by omega
  obtain ⟨b,hb,sz,_⟩ := realizeMerger t u k a ⟨lo,gap⟩ p q (distinctEnds g _ he) dt du
  exact ⟨b,hb,by omega⟩

-- A cut through an edge presents an unrooted tree as two rooted halves.
-- The unsplit extension pays one change across their original joining edge.
noncomputable def edgeCost {l r : Tree σ} (a : Extension l) (b : Extension r) :=
  costAt a (label a) + costAt b (label b) + bit (label a ≠ label b)

theorem shiftCost {t : Tree σ} (a : Extension t) (z : σ) :
    costAt a z = costAt a (label a) + bit (label a ≠ z) := by
  cases a <;> simp [costAt,label,bit] <;> split <;> simp_all

theorem edgeMinimum (l r : Tree σ) :
    (∀ (a : Extension l) (b : Extension r), (fitch (.fork l r)).score ≤ edgeCost a b) ∧
      ∃ (a : Extension l) (b : Extension r), edgeCost a b = (fitch (.fork l r)).score := by
  constructor
  · intro a b
    have h := (exactScore (.fork l r)).1 (.fork (label b) a b)
    change _ ≤ costAt a (label b) + costAt b (label b) + bit (label b ≠ label b) at h
    rw [shiftCost a (label b)] at h
    simpa [edgeCost,bit,Int.add_right_comm] using h
  · obtain ⟨e,he⟩ := (exactScore (.fork l r)).2
    cases e with
    | fork z a b =>
      refine ⟨a,b,?_⟩
      have lo := (exactScore (.fork l r)).1 (.fork (label b) a b)
      change _ ≤ costAt a (label b) + costAt b (label b) + bit (label b ≠ label b) at lo
      change _ = costAt a z + costAt b z + bit (z ≠ z) at he
      rw [shiftCost a z,shiftCost b z] at he
      rw [shiftCost a (label b)] at lo
      unfold edgeCost
      by_cases h : label a = label b <;> by_cases i : label a = z <;>
        by_cases j : label b = z <;> simp_all [bit] <;> omega

theorem uniqueNames (l : List α) : ∃ ns : List α, ns.Nodup ∧ ∀ x, x ∈ ns ↔ x ∈ l := by
  classical
  induction l with
  | nil => exact ⟨[],by simp,by simp⟩
  | cons a l ih =>
    obtain ⟨ns,hn,hm⟩ := ih
    by_cases ha : a ∈ ns
    · exact ⟨ns,hn,fun x => by simp only [List.mem_cons,← hm]; grind⟩
    · exact ⟨a::ns, List.nodup_cons.mpr ⟨ha,hn⟩, by simp [hm]⟩

theorem restrictImage (t : Tree X) (taxa : ∀ x, x ∈ leaves t) (c : X → σ) :
    ∃ (a : Used X) (j : a.S → σ), (∀ x, j (a.c x) = c x) ∧
      ∀ v : Tree X, score v a.c = score v c := by
  classical
  let R := {y : σ // ∃ x, c x = y}
  let d (x : X) : R := ⟨c x,x,rfl⟩
  obtain ⟨names,nd,mem⟩ := uniqueNames ((leaves t).map d)
  have onto (y : R) : ∃ x, d x = y := by
    obtain ⟨x,h⟩ := y.property
    exact ⟨x,Subtype.ext h⟩
  have full (y : R) : y ∈ names := by
    obtain ⟨x,rfl⟩ := onto y
    exact (mem _).mpr (List.mem_map.mpr ⟨x,taxa x,rfl⟩)
  refine ⟨⟨R,d,names,nd,full,onto⟩,Subtype.val,fun _ => rfl,?_⟩
  intro v
  have hv := congrArg Summary.score (mapSummary Subtype.val (fun e => Subtype.ext e) (v.map d))
  rw [mapMap] at hv
  exact hv.symm

theorem observedBound (t u : Tree X) (taxa : ∀ x, x ∈ leaves t) (k : Int)
    (bound : ∀ a : Used X, score u a.c - score t a.c ≤ k) : Bound t u k := by
  classical
  intro σ c
  obtain ⟨a,_,_,eq⟩ := restrictImage t taxa c
  have h := bound a
  rwa [eq,eq] at h

end CommonTaxa
