import VertexGraph

namespace SourceTree
open VertexGraph VertexGraph.Branch ConvexAdjacency

-- In an undirected graph every edge of a tree is a bridge. The two Boolean
-- sides witness that removing this particular edge disconnects its endpoints.
structure Data (V X : Type) where
  verts : List V
  full : ∀ v, v ∈ verts
  adj : V → List V
  simple : ∀ v, (adj v).Nodup
  symm : ∀ {v w}, v ∈ adj w → w ∈ adj v
  degree : ∀ v, (adj v).length = 1 ∨ (adj v).length = 3
  mark : V → Option X
  leafMark : ∀ v, (∃ x, mark v = some x) ↔ (adj v).length = 1
  connected : ∀ (P : V → Prop) (v : V), P v →
    (∀ a b, P a → b ∈ adj a → P b) → ∀ w, P w
  bridge : ∀ p v, v ∈ adj p → ∃ side : V → Bool, side p = false ∧ side v = true ∧
    ∀ a b, b ∈ adj a → side a ≠ side b → (a=p ∧ b=v) ∨ (a=v ∧ b=p)

-- Local specification of a traversal. The neighbor permutation includes
-- the incoming edge, even at a singleton half.
inductive Grows (g : Data V X) : V → Branch V X → Prop where
  | leaf (p v x) : (g.adj v).Perm [p] → g.mark v = some x → Grows g p (.leaf v x)
  | fork (p v l r) : (g.adj v).Perm [p,l.root,r.root] →
      Grows g v l → Grows g v r → Grows g p (.fork v l r)

private theorem noLoop (g : Data V X) (v : V) : v ∉ g.adj v := by
  intro h
  obtain ⟨s,a,b,_⟩ := g.bridge v v h
  simp_all

private theorem build (g : Data V X) (pool : List V) (p v : V) (hv : v ∈ pool)
    (hp : p ∈ g.adj v) (out : p ∉ pool)
    (closed : ∀ a ∈ pool, ∀ b ∈ g.adj a, b ∈ pool ∨ (a=v ∧ b=p)) :
    ∃ t : Branch V X, t.root=v ∧ Grows g p t ∧ t.vertices.Nodup ∧ t.vertices ⊆ pool := by
  classical
  let ns := (g.adj v).erase p
  have perm : (g.adj v).Perm (p :: ns) := List.perm_cons_erase hp
  have len := perm.length_eq
  have deg := g.degree v
  have nd := perm.nodup_iff.mp (g.simple v)
  match hn : ns with
  | [] =>
    obtain ⟨x,hx⟩ := (g.leafMark v).2 (by simp at len; omega)
    exact ⟨.leaf v x,rfl,.leaf _ _ _ (hn ▸ perm) hx,by simp [vertices],by simpa [vertices] using hv⟩
  | [l,r] =>
    have mem (w : V) : w ∈ g.adj v ↔ w=p ∨ w=l ∨ w=r := by simpa using (perm.mem_iff (a := w))
    have hl := (mem l).mpr (by simp)
    have hr := (mem r).mpr (by simp)
    have vl := noLoop g v
    have dl : l ≠ v := fun eq => vl (eq ▸ hl)
    have dr : r ≠ v := fun eq => vl (eq ▸ hr)
    simp only [List.nodup_cons,List.mem_cons,not_or] at nd
    obtain ⟨s,sv,sl,cross⟩ := g.bridge v l hl
    have sr : s r = false := by
      cases h : s r
      · rfl
      · have := cross v r hr (by simp [sv,h]); grind
    have leftIn : l ∈ pool := by have := closed v hv l hl; grind
    have rightIn : r ∈ pool := by have := closed v hv r hr; grind
    let left := pool.filter (fun w => s w)
    let right := pool.filter (fun w => !s w && decide (w ≠ v))
    have lm (w : V) : w ∈ left ↔ w ∈ pool ∧ s w = true := by simp [left]
    have rm (w : V) : w ∈ right ↔ w ∈ pool ∧ s w = false ∧ w ≠ v := by simp [right]
    have lc : ∀ a ∈ left, ∀ b ∈ g.adj a, b ∈ left ∨ (a=l ∧ b=v) := by
      intro a ha b hb
      obtain ⟨ha,sa⟩ := (lm a).mp ha
      have h₁ := closed a ha b hb
      have h₂ := cross a b hb
      rw [lm]; cases sb : s b <;> grind
    have rc : ∀ a ∈ right, ∀ b ∈ g.adj a, b ∈ right ∨ (a=r ∧ b=v) := by
      intro a ha b hb
      obtain ⟨ha,sa,av⟩ := (rm a).mp ha
      have h₁ := closed a ha b hb
      have h₂ := cross a b hb
      have h₃ : b=v → a=p ∨ a=l ∨ a=r := fun h => (mem a).mp (h ▸ g.symm hb)
      rw [rm]; cases sb : s b <;> grind
    have smaller (f : V → Bool) (miss : f v = false) : (pool.filter f).length < pool.length :=
      List.length_filter_lt_length_iff_exists.mpr ⟨v,hv,by simp [miss]⟩
    obtain ⟨tl,rl,gl,nl,subL⟩ := build g left v l ((lm l).mpr ⟨leftIn,sl⟩) (g.symm hl)
      (by simp [lm,sv]) lc
    obtain ⟨tr,rr,gr,nr,subR⟩ := build g right v r ((rm r).mpr ⟨rightIn,sr,dr⟩) (g.symm hr)
      (by simp [rm]) rc
    refine ⟨.fork v tl tr,rfl,.fork _ _ _ _ (by simpa [rl,rr] using perm) gl gr,?_,?_⟩
    · simp only [vertices,List.nodup_cons,List.mem_append,List.nodup_append]
      exact ⟨by intro h; rcases h with h|h
                · have := (lm v).mp (subL h); grind
                · have := (rm v).mp (subR h); grind,
        nl,nr,fun a ha b hb eq => by
          have := (lm a).mp (subL ha); have := (rm b).mp (subR hb); grind⟩
    · intro w hw
      rcases List.mem_cons.mp hw with eq|mem'
      · exact eq ▸ hv
      · rcases List.mem_append.mp mem' with h|h
        · exact ((lm w).mp (subL h)).1
        · exact ((rm w).mp (subR h)).1
  | [_] | _ :: _ :: _ :: _ => simp at len; omega
termination_by pool.length
decreasing_by
  · apply smaller; exact sv
  · apply smaller; simp

-- A branch contains all neighbors of every visited vertex except possibly
-- the incoming parent at its root.
private theorem rootMem (t : Branch V X) : t.root ∈ t.vertices := by
  cases t <;> simp [root,vertices]

private theorem neighbors {g : Data V X} (h : Grows g p t) :
    ∀ a ∈ t.vertices, ∀ b ∈ g.adj a, b ∈ t.vertices ∨ (a=t.root ∧ b=p) := by
  induction h with
  | leaf p v x perm _ =>
    intro a ha b hb
    simp [vertices] at ha; subst a
    exact Or.inr ⟨rfl,by simpa using perm.mem_iff.mp hb⟩
  | fork p v l r perm _ _ il ir =>
    intro a ha b hb
    simp only [vertices,List.mem_cons,List.mem_append] at ha ⊢
    rcases ha with eq|hl|hr
    · subst a
      have hm := perm.mem_iff.mp hb
      simp only [List.mem_cons,List.not_mem_nil,or_false] at hm
      rcases hm with eq|eq|eq
      · exact Or.inr ⟨rfl,eq⟩
      · exact Or.inl (Or.inr (Or.inl (eq ▸ rootMem l)))
      · exact Or.inl (Or.inr (Or.inr (eq ▸ rootMem r)))
    · rcases il a hl b hb with h|h
      · exact Or.inl (Or.inr (Or.inl h))
      · exact Or.inl (Or.inl h.2)
    · rcases ir a hr b hb with h|h
      · exact Or.inl (Or.inr (Or.inr h))
      · exact Or.inl (Or.inl h.2)

theorem cutHalves (g : Data V X) (p q : V) (pq : q ∈ g.adj p) :
    ∃ l r : Branch V X, l.root=p ∧ r.root=q ∧ Grows g q l ∧ Grows g p r ∧
      (l.vertices ++ r.vertices).Nodup ∧ ∀ v, v ∈ l.vertices ++ r.vertices := by
  classical
  obtain ⟨s,sp,sq,cross⟩ := g.bridge p q pq
  let half (b : Bool) := g.verts.filter (fun v => decide (s v = b))
  have hm (v : V) (b : Bool) : v ∈ half b ↔ s v = b := by simp [half,g.full]
  obtain ⟨l,lp,gl,nl,subL⟩ := build g (half false) q p ((hm _ _).mpr sp) pq
    (by simp [hm,sq]) (by
      intro a ha b hb; rw [hm] at ha ⊢; have := cross a b hb; grind)
  obtain ⟨r,rq,gr,nr,subR⟩ := build g (half true) p q ((hm _ _).mpr sq) (g.symm pq)
    (by simp [hm,sp]) (by
      intro a ha b hb; rw [hm] at ha ⊢; have := cross a b hb; grind)
  have pl := lp ▸ rootMem l
  have qr := rq ▸ rootMem r
  refine ⟨l,r,lp,rq,gl,gr,List.nodup_append.mpr ⟨nl,nr,?_⟩,?_⟩
  · intro a ha b hb eq
    have := (hm _ _).mp (subL ha); have := (hm _ _).mp (subR hb); grind
  · apply g.connected (fun v => v ∈ l.vertices ++ r.vertices) p (List.mem_append_left _ pl)
    intro a b ha hb
    simp only [List.mem_append] at ha ⊢
    rcases ha with ha|ha
    · rcases neighbors gl a ha b hb with h|h
      · exact Or.inl h
      · exact Or.inr (h.2 ▸ qr)
    · rcases neighbors gr a ha b hb with h|h
      · exact Or.inr h
      · exact Or.inl (h.2 ▸ pl)

private def total (w : α → Nat) (xs : List α) := (xs.map w).sum

private theorem totalPerm (w : α → Nat) (h : xs.Perm ys) : total w xs = total w ys := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [total] at ih ⊢; omega
  | swap => simp [total]; omega
  | trans _ _ a b => exact a.trans b

private theorem permOfTotals (xs ys : List α) (h : ∀ w, total w xs = total w ys) : xs.Perm ys := by
  classical
  apply List.perm_iff_count.mpr
  intro a
  have count (l : List α) : l.count a = total (fun b => if b=a then 1 else 0) l := by
    induction l with
    | nil => rfl
    | cons b l ih =>
      by_cases eq : b=a <;> simp [total,eq] at ih ⊢ <;> omega
  rw [count,count]; apply h

private theorem swapEdge (v w : V) : forgetOrder (v,w) = forgetOrder (w,v) :=
  Quot.sound (show (v,w).swap = (w,v) from rfl)

-- Summing a weight at both endpoints counts an internal edge twice and
-- the incoming boundary edge once.
private theorem incidence {g : Data V X} (h : Grows g p t) (w : Edge V → Nat) :
    total (fun v => total (fun b => w (forgetOrder (v,b))) (g.adj v)) t.vertices =
      2 * total (fun e => w (forgetOrder e)) t.edges + w (forgetOrder (t.root,p)) := by
  induction h with
  | leaf p v x perm _ =>
    have eq := totalPerm (fun b => w (forgetOrder (v,b))) perm
    simpa [total,vertices,edges,root] using eq
  | fork p v l r perm _ _ il ir =>
    have eq := totalPerm (fun b => w (forgetOrder (v,b))) perm
    simp only [total,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,Nat.add_zero] at eq
    rw [swapEdge v l.root,swapEdge v r.root] at eq
    simp only [total] at il ir
    simp only [vertices,edges,Branch.root.eq_2,total,List.map_cons,List.map_append,List.sum_cons,List.sum_append]
    omega

def pinAt (g : Data V X) (v : V) := (g.mark v).map (fun x => (v,x))

private theorem branchPins {g : Data V X} (h : Grows g p t) :
    t.vertices.filterMap (pinAt g) = t.pins := by
  induction h with
  | leaf p v x _ hx => simp [vertices,pins,pinAt,hx]
  | fork p v l r perm _ _ il ir =>
    have no : g.mark v = none := by
      cases eq : g.mark v with
      | none => rfl
      | some x =>
        have := (g.leafMark v).mp ⟨x,eq⟩
        have len := perm.length_eq
        simp at len; omega
    simp [vertices,pins,List.filterMap_append,pinAt,no] at il ir ⊢
    rw [il,ir]

private theorem leafPins (t : Branch V X) : t.pins.map Prod.snd = leaves t.tree := by
  induction t <;> simp_all [pins,tree,leaves,List.map_append]

-- Enumerate the endpoints of an unordered edge, retaining multiplicity.
-- Permutation avoids choosing a preferred endpoint of a Quot edge.
def hasEndpoints (es : List (Edge V)) (arcs : List (V × V)) := es.Perm (arcs.map forgetOrder)

def star (g : Data V X) (v : V) := (g.adj v).map (fun u => (v,forgetOrder (v,u)))
def ends (e : V × V) := [(e.1,forgetOrder e),(e.2,forgetOrder e)]

-- The incidence permutation states that the neighbor table and raw edge
-- list describe the same graph. It makes no reference to a decomposition.
structure Presents (g : Data V X) (i : Input V X) where
  distinct : g.verts.Nodup
  incidenceTable : ∃ es, hasEndpoints i.edges es ∧
    (g.verts.flatMap (star g)).Perm (es.flatMap ends)
  pins : i.pins.Perm (g.verts.filterMap (pinAt g))
  labelsOnce : (i.pins.map Prod.snd).Nodup
  allLabels : ∀ x, x ∈ i.pins.map Prod.snd

private theorem totalFlat (w : β → Nat) (xs : List α) (f : α → List β) :
    total w (xs.flatMap f) = total (fun a => total w (f a)) xs := by
  induction xs <;> simp_all [total,List.map_append,List.sum_append]

theorem decomposeAt {g : Data V X} {i : Input V X} (source : Presents g i)
    (p q : V) (pq : q ∈ g.adj p) :
    ∃ d : Decomposition i, d.graph.left.root=p ∧ d.graph.right.root=q := by
  obtain ⟨l,r,lp,rq,gl,gr,nd,allV⟩ := cutHalves g p q pq
  have vs : g.verts.Perm (l.vertices ++ r.vertices) := by
    apply List.perm_ext_iff_of_nodup source.distinct nd |>.mpr
    intro v; simp [allV v,g.full v]
  have pinsEq : i.pins.Perm (l.pins ++ r.pins) := by
    have h := vs.filterMap (pinAt g)
    rw [List.filterMap_append,branchPins gl,branchPins gr] at h
    exact source.pins.trans h
  have labels := pinsEq.map Prod.snd
  rw [List.map_append,leafPins,leafPins] at labels
  let graph : Graph V X := ⟨l,r,nd,allV,labels.nodup_iff.mp source.labelsOnce,
    fun x => labels.mem_iff.mp (source.allLabels x)⟩
  refine ⟨⟨graph,?_,pinsEq⟩,lp,rq⟩
  obtain ⟨es,raw,table⟩ := source.incidenceTable
  apply permOfTotals
  intro w
  have left := incidence gl w
  have right := incidence gr w
  have ot := totalPerm (fun h : V × Edge V => w h.2) table
  rw [totalFlat,totalFlat] at ot
  have move := totalPerm (fun v => total (fun b => w (forgetOrder (v,b))) (g.adj v)) vs
  have rawSum := totalPerm w raw
  have twice (ls : List (V × V)) :
      total (fun e => total (fun h : V × Edge V => w h.2) (ends e)) ls =
      2 * total (fun e => w (forgetOrder e)) ls := by
    induction ls with
    | nil => rfl
    | cons a ls ih => simp [total,ends] at ih ⊢; omega
  rw [twice] at ot
  simp only [total,star,List.map_map,Function.comp_def] at ot rawSum
  simp only [total,List.map_append,List.sum_append] at move left right
  rw [lp] at left
  rw [rq,swapEdge q p] at right
  simp only [graph,edgeList,lp,rq,total,List.map_cons,List.map_append,List.sum_cons,List.sum_append,
    List.map_map,Function.comp_def]
  omega

end SourceTree
