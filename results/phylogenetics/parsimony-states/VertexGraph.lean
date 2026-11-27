import ParsimonyDistance

namespace VertexGraph
open ExactScore ConvexAdjacency CommonTaxa ParsimonyDistance

-- V names the actual vertices. The two endpoints of the cut already occur
-- in the halves and the joining edge introduces no extra vertex.
inductive Branch (V X : Type) where
  | leaf (v : V) (x : X)
  | fork (v : V) (l r : Branch V X)

namespace Branch
def root : Branch V X → V
  | .leaf v _ | .fork v _ _ => v

def tree : Branch V X → Tree X
  | .leaf _ x => .leaf x
  | .fork _ l r => .fork l.tree r.tree

def vertices : Branch V X → List V
  | .leaf v _ => [v]
  | .fork v l r => v :: (l.vertices ++ r.vertices)

def edges : Branch V X → List (V × V)
  | .leaf _ _ => []
  | .fork v l r => (l.root,v)::(r.root,v)::(l.edges ++ r.edges)

def pins : Branch V X → List (V × X)
  | .leaf v x => [(v,x)]
  | .fork _ l r => l.pins ++ r.pins

def respects (t : Branch V X) (f : V → σ) (c : X → σ) :=
  ∀ v x, (v,x) ∈ t.pins → f v = c x

noncomputable def changesOn (f : V → σ) (es : List (V × V)) : Int :=
  (es.map (fun e => bit (f e.1 ≠ f e.2))).sum

-- Entry for each original vertex of an indexed extension.
def entries (c : X → σ) : (t : Branch V X) → Extension (t.tree.map c) → List (V × σ)
  | .leaf v x, _ => [(v,c x)]
  | .fork v l r, .fork z a b => (v,z)::(entries c l a ++ entries c r b)

private theorem keys (t : Branch V X) (e : Extension (t.tree.map c)) :
    (entries c t e).map Prod.fst = t.vertices := by
  induction t with
  | leaf => rfl
  | fork _ _ _ il ir => cases e; simp [entries,vertices,List.map_append,il,ir]

private theorem entryRoot (t : Branch V X) (e : Extension (t.tree.map c)) :
    (t.root,label e) ∈ entries c t e := by
  cases t <;> cases e <;> simp [entries,root,label]

private theorem assignmentCost {c : X → σ} (t : Branch V X) (e : Extension (t.tree.map c)) (f : V → σ)
    (h : ∀ p ∈ entries c t e, f p.1 = p.2) :
    respects t f c ∧ ∀ y : σ, costAt e y = changesOn f t.edges + bit (f t.root ≠ y) := by
  induction t with
  | leaf v x =>
    cases e
    have hv := h (v,c x) (by simp [entries])
    change f v = c x at hv
    exact ⟨by simpa [respects,pins] using hv,by simp [costAt,changesOn,edges,root,hv]⟩
  | fork v l r il ir =>
    cases e with | fork z a b =>
      have hv : f v = z := h (v,z) (by simp [entries])
      obtain ⟨pl,cl⟩ := il a (fun p hp => h p (by simp [entries,hp]))
      obtain ⟨pr,cr⟩ := ir b (fun p hp => h p (by simp [entries,hp]))
      constructor
      · intro w x hx
        rcases List.mem_append.mp hx with left|right
        · exact pl w x left
        · exact pr w x right
      · intro y
        simp only [costAt,cl,cr,edges,root,changesOn,List.map_cons,List.map_append,
          List.sum_cons,List.sum_append,hv]
        omega

private theorem extend (t : Branch V X) (f : V → σ) (c : X → σ) (h : respects t f c) :
    ∃ e : Extension (t.tree.map c), ∀ p ∈ entries c t e, f p.1 = p.2 := by
  induction t with
  | leaf v x =>
    exact ⟨.leaf _,by simpa [entries] using h v x (by simp [pins])⟩
  | fork v l r il ir =>
    obtain ⟨a,ha⟩ := il (fun w x hw => h w x (List.mem_append_left _ hw))
    obtain ⟨b,hb⟩ := ir (fun w x hw => h w x (List.mem_append_right _ hw))
    refine ⟨.fork (f v) a b,?_⟩
    intro p hp
    rcases List.mem_cons.mp hp with eq|mem
    · rw [eq]
    · exact (List.mem_append.mp mem).elim (ha p) (hb p)

end Branch
open Branch

structure Graph (V X : Type) where
  left : Branch V X
  right : Branch V X
  distinct : (left.vertices ++ right.vertices).Nodup
  covers : ∀ v, v ∈ left.vertices ++ right.vertices
  once : (leaves (.fork left.tree right.tree)).Nodup
  taxa : ∀ x, x ∈ leaves (.fork left.tree right.tree)

def presentation (g : Graph V X) : XTree X := ⟨g.left.tree,g.right.tree,g.once,g.taxa⟩

def edgeList (g : Graph V X) :=
  (g.left.root,g.right.root)::(g.left.edges ++ g.right.edges)

def feasible (g : Graph V X) (c : X → σ) (f : V → σ) :=
  respects g.left f c ∧ respects g.right f c

private theorem count (g : Graph V X) (c : X → σ) (f : V → σ)
    (a : Extension (g.left.tree.map c)) (b : Extension (g.right.tree.map c))
    (ha : ∀ p ∈ entries c g.left a, f p.1 = p.2)
    (hb : ∀ p ∈ entries c g.right b, f p.1 = p.2) :
    changesOn f (edgeList g) = edgeCost a b := by
  have la := ha _ (entryRoot _ a)
  have lb := hb _ (entryRoot _ b)
  change f g.left.root = label a at la
  change f g.right.root = label b at lb
  simp only [edgeCost,(assignmentCost _ a f ha).2,(assignmentCost _ b f hb).2,
    changesOn,edgeList,List.map_cons,List.map_append,List.sum_cons,List.sum_append,la,lb]
  simp [bit]; omega

private theorem realize (ps : List (V × σ)) (nd : (ps.map Prod.fst).Nodup) (defaultState : σ) :
    ∃ f : V → σ, ∀ p ∈ ps, f p.1 = p.2 := by
  classical
  induction ps with
  | nil => exact ⟨fun _ => defaultState,by simp⟩
  | cons q qs ih =>
    obtain ⟨fresh,tail⟩ := List.nodup_cons.mp nd
    obtain ⟨f,hf⟩ := ih tail
    refine ⟨fun v => if v=q.1 then q.2 else f v,?_⟩
    intro p hp
    rcases List.mem_cons.mp hp with rfl|mem
    · simp
    · have ne : p.1 ≠ q.1 := fun eq => fresh (List.mem_map.mpr ⟨p,mem,eq⟩)
      simp [ne,hf p mem]

theorem vertexMinimum (g : Graph V X) (c : X → σ) :
    (∀ f, feasible g c f → lengthOn (presentation g) c ≤ changesOn f (edgeList g)) ∧
    ∃ f, feasible g c f ∧ changesOn f (edgeList g) = lengthOn (presentation g) c := by
  obtain ⟨lower,attain⟩ := unrootedMinimum (presentation g) c
  constructor
  · intro f ⟨hl,hr⟩
    obtain ⟨a,ha⟩ := extend _ f c hl
    obtain ⟨b,hb⟩ := extend _ f c hr
    rw [count g c f a b ha hb]
    exact lower a b
  · obtain ⟨a,b,opt⟩ := attain
    let ps := entries c g.left a ++ entries c g.right b
    have nd : (ps.map Prod.fst).Nodup := by unfold ps; rw [List.map_append,keys g.left a,keys g.right b]; exact g.distinct
    obtain ⟨f,h⟩ := realize ps nd (label a)
    have ha := fun p (hp : p ∈ entries c g.left a) => h p (List.mem_append_left _ hp)
    have hb := fun p (hp : p ∈ entries c g.right b) => h p (List.mem_append_right _ hp)
    exact ⟨f,⟨(assignmentCost _ a f ha).1,(assignmentCost _ b f hb).1⟩,(count _ _ _ a b ha hb).trans opt⟩

-- Raw graph data have no distinguished edge, orientation, or list ordering.
abbrev Edge (V : Type) := Quot (fun p q : V × V => p.swap = q)

def forgetOrder (p : V × V) : Edge V := Quot.mk _ p

noncomputable def edgeChange (f : V → σ) : Edge V → Int :=
  Quot.lift (fun p : V × V => bit (f p.1 ≠ f p.2)) (by
    intro p q h
    change p.swap = q at h
    subst q
    dsimp only [Prod.fst_swap,Prod.snd_swap]
    rw [ne_comm])

structure Input (V X : Type) where
  edges : List (Edge V)
  pins : List (V × X)

structure Decomposition (input : Input V X) where
  graph : Graph V X
  sameEdges : input.edges.Perm ((edgeList graph).map forgetOrder)
  samePins : input.pins.Perm (graph.left.pins ++ graph.right.pins)

def agrees (i : Input V X) (c : X → σ) (f : V → σ) :=
  ∀ v x, (v,x) ∈ i.pins → f v = c x

noncomputable def mutations (i : Input V X) (f : V → σ) := (i.edges.map (edgeChange f)).sum

def Minimum (i : Input V X) (c : X → σ) (s : Int) :=
  (∀ f, agrees i c f → s ≤ mutations i f) ∧ ∃ f, agrees i c f ∧ mutations i f = s

private theorem permSum {xs ys : List Int} (h : xs.Perm ys) : xs.sum = ys.sum := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp [ih]
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ a b => exact a.trans b

theorem inputMinimum {i : Input V X} (d : Decomposition i) (c : X → σ) :
    Minimum i c (lengthOn (presentation d.graph) c) := by
  have cost (f : V → σ) : mutations i f = changesOn f (edgeList d.graph) := by
    have perm := d.sameEdges.map (edgeChange f)
    simpa only [mutations,changesOn,List.map_map,Function.comp_def,forgetOrder,edgeChange] using permSum perm
  have pin (f : V → σ) : agrees i c f ↔ feasible d.graph c f := by
    constructor
    · intro h
      exact ⟨fun v x hx => h v x (d.samePins.mem_iff.mpr (List.mem_append_left _ hx)),
             fun v x hx => h v x (d.samePins.mem_iff.mpr (List.mem_append_right _ hx))⟩
    · intro ⟨hl,hr⟩ v x hx
      exact (List.mem_append.mp (d.samePins.mem_iff.mp hx)).elim (hl v x) (hr v x)
  obtain ⟨lb,f,hf,he⟩ := vertexMinimum d.graph c
  exact ⟨fun f hf => by rw [cost]; exact lb f ((pin f).mp hf),
    f,(pin f).mpr hf,(cost f).trans he⟩

-- Characterize k by the attained maximum of gaps of the raw graph minima.
def IsGap (i : Input V X) (j : Input W X) (a : Used X) (m : Nat) :=
  ∃ s t, Minimum i a.c s ∧ Minimum j a.c t ∧ (t-s).natAbs = m

def IsMaximum (i : Input V X) (j : Input W X) (k : Nat) :=
  (∃ a, IsGap i j a k) ∧ ∀ a m, IsGap i j a m → m ≤ k

theorem uniqueMin {i : Input V X} {c : X → σ} (a : Minimum i c s) (b : Minimum i c t) :
    s = t := by
  obtain ⟨f,hf,ef⟩ := a.2
  obtain ⟨g,hg,eg⟩ := b.2
  have h₁ := a.1 g hg
  have h₂ := b.1 f hf
  omega

theorem atDistance {i : Input V X} {j : Input W X} (di : Decomposition i) (dj : Decomposition j)
    (k : Nat) (hk : IsMaximum i j k) :
    ∃ a : Used X, IsGap i j a k ∧ (Minimum i a.c ((a.names.length : Int)-1) ∨
      Minimum j a.c ((a.names.length : Int)-1)) ∧ a.names.length ≤ k+1 := by
  let t := presentation di.graph
  let u := presentation dj.graph
  have gapEq (a : Used X) (m : Nat) : IsGap i j a m ↔ gap t u a = m := by
    obtain l := inputMinimum di a.c
    obtain r := inputMinimum dj a.c
    constructor
    · rintro ⟨s,y,hs,hy,h⟩
      rw [uniqueMin hs l,uniqueMin hy r] at h
      exact h
    · intro h; exact ⟨_,_,l,r,h⟩
  obtain ⟨⟨a,ha⟩,ub⟩ := hk
  have spec := distanceSpec t u
  obtain ⟨b,hb⟩ := spec.1
  have lo := spec.2 a
  have hi := ub b _ ((gapEq _ _).mpr hb)
  have hk' := (gapEq _ _).mp ha
  have eq : distance t u = k := by omega
  obtain ⟨w,hw,cv,sz⟩ := ParsimonyDistance.sharpStateBound t u
  refine ⟨w,(gapEq _ _).mpr (hw.trans eq),cv.elim (fun h => Or.inl (h ▸ inputMinimum di w.c))
    (fun h => Or.inr (h ▸ inputMinimum dj w.c)),by omega⟩

end VertexGraph
