import SourceTree

namespace GraphAxioms
open VertexGraph SourceTree

inductive Reach (A : V → V → Prop) (s : V) : V → Prop where
  | start : Reach A s s
  | step : Reach A s u → A u v → Reach A s v

-- Lists run from the current endpoint back to the starting vertex.
inductive Path (A : V → V → Prop) (s : V) : V → List V → Prop where
  | start : Path A s s [s]
  | step : Path A s u xs → A u v → v ∉ xs → Path A s v (v::xs)

private theorem truncate (h : Path A s v xs) (mem : w ∈ xs) : ∃ ys, Path A s w ys := by
  induction h with
  | start =>
    have eq : w=s := by simpa using mem
    subst w; exact ⟨_,.start⟩
  | step old adj fresh ih =>
    rcases List.mem_cons.mp mem with eq|hm
    · exact ⟨_,eq ▸ Path.step old adj fresh⟩
    · exact ih hm

private theorem simplePath (h : Reach A s v) : ∃ xs, Path A s v xs := by
  classical
  induction h with
  | start => exact ⟨_,.start⟩
  | @step u v _ adj ih =>
    obtain ⟨xs,path⟩ := ih
    by_cases mem : v ∈ xs
    · exact truncate path mem
    · exact ⟨_,.step path adj mem⟩

private theorem mono (h : Path A s v xs) (incl : ∀ u w, A u w → B u w) : Path B s v xs := by
  induction h with
  | start => exact .start
  | step _ adj fresh ih => exact .step ih (incl _ _ adj) fresh

private theorem shortPath (h : Path A s v xs) (small : xs.length < 3) : s=v ∨ A s v := by
  cases h with
  | start => exact Or.inl rfl
  | step path adj _ =>
    cases path with
    | start => exact Or.inr adj
    | step older _ _ =>
      cases older <;> simp at small <;> omega

def Incident (es : List (V × V)) := es.flatMap fun e => [e,e.swap]

def neighbors [DecidableEq V] (es : List (V × V)) (v : V) :=
  ((Incident es).filter (fun e => decide (e.1=v))).map Prod.snd

structure Source (V X : Type) [DecidableEq V] where
  verts : List V
  distinct : verts.Nodup
  full : ∀ v, v ∈ verts
  vertex : Nonempty V
  edges : List (V × V)
  loopless : ∀ v, v ∉ neighbors edges v
  simple : ∀ v, (neighbors edges v).Nodup
  degree : ∀ v, (neighbors edges v).length = 1 ∨ (neighbors edges v).length = 3
  connected : ∀ a b, Reach (fun v w => w ∈ neighbors edges v) a b
  acyclic : ∀ p q xs, Path (fun v w => w ∈ neighbors edges v) p q xs →
    3 ≤ xs.length → p ∉ neighbors edges q
  mark : V → Option X
  leafMark : ∀ v, (∃ x, mark v = some x) ↔ (neighbors edges v).length = 1
  labelsOnce : ((verts.filterMap fun v => (mark v).map fun x => (v,x)).map Prod.snd).Nodup
  allLabels : ∀ x, x ∈ (verts.filterMap fun v => (mark v).map fun y => (v,y)).map Prod.snd

namespace Source
variable [DecidableEq V]

def input (s : Source V X) : Input V X :=
  ⟨s.edges.map forgetOrder,s.verts.filterMap fun v => (s.mark v).map fun x => (v,x)⟩

private theorem neighborIff (es : List (V × V)) (v w : V) :
    w ∈ neighbors es v ↔ (v,w) ∈ Incident es := by
  simp only [neighbors,List.mem_map,List.mem_filter,decide_eq_true_eq]
  constructor
  · rintro ⟨⟨a,b⟩,⟨hm,rfl⟩,rfl⟩
    exact hm
  · intro h; exact ⟨_,⟨h,rfl⟩,rfl⟩

private theorem symm (es : List (V × V)) (h : w ∈ neighbors es v) : v ∈ neighbors es w := by
  rw [neighborIff] at h ⊢
  simp only [Incident,List.mem_flatMap,List.mem_cons] at *
  obtain ⟨⟨a,b⟩,mem,order⟩ := h
  exact ⟨_,mem,by simp_all [Prod.ext_iff]; grind⟩

private theorem cut (s : Source V X) (p q : V) (pq : q ∈ neighbors s.edges p) :
    ∃ side : V → Bool, side p = false ∧ side q = true ∧
      ∀ a b, b ∈ neighbors s.edges a → side a ≠ side b → (a=p ∧ b=q) ∨ (a=q ∧ b=p) := by
  classical
  let keep (a b : V) := b ∈ neighbors s.edges a ∧ ¬((a=p ∧ b=q) ∨ (a=q ∧ b=p))
  have separate : ¬ Reach keep q p := by
    intro reach
    obtain ⟨xs,path⟩ := simplePath reach
    have long : 3 ≤ xs.length := by
      apply Classical.byContradiction; intro h
      rcases shortPath path (by omega) with eq|edge
      · exact s.loopless p (eq ▸ pq)
      · exact edge.2 (Or.inr ⟨rfl,rfl⟩)
    exact s.acyclic q p xs (mono path (fun _ _ h => h.1)) long pq
  let side (v : V) := decide (Reach keep q v)
  refine ⟨side,by simp [side,separate],by simp [side,Reach.start],?_⟩
  intro a b ab diff
  apply Classical.byContradiction; intro missing
  have fwd : Reach keep q a → Reach keep q b := fun path => .step path ⟨ab,missing⟩
  have rev : Reach keep q b → Reach keep q a := fun path =>
    .step path ⟨symm s.edges ab,by grind⟩
  exact diff (by simp [side,show Reach keep q a ↔ Reach keep q b from ⟨fwd,rev⟩])

noncomputable def data (s : Source V X) : Data V X where
  verts := s.verts
  full := s.full
  adj := neighbors s.edges
  simple := s.simple
  symm := fun h => symm s.edges h
  degree := s.degree
  leafMark := s.leafMark
  mark := s.mark
  connected := by
    intro P a ha close b
    induction s.connected a b with
    | start => exact ha
    | step _ adj ih => exact close _ _ ih adj
  bridge := cut s

private def buckets (keys : List V) (xs : List (V × V)) :=
  keys.flatMap fun k => xs.filter (fun e => decide (e.1=k))

private theorem skip (e : V × V) (ks : List V) (xs : List (V × V)) (h : e.1 ∉ ks) :
    buckets ks (e::xs) = buckets ks xs := by
  induction ks with
  | nil => rfl
  | cons k ks ih =>
    simp only [List.mem_cons,not_or] at h
    simpa [buckets,h.1] using congrArg
      (fun ys => xs.filter (fun p => decide (p.1=k)) ++ ys) (ih h.2)

private theorem insertBucket (e : V × V) (ks : List V) (xs : List (V × V))
    (nd : ks.Nodup) (mem : e.1 ∈ ks) :
    (buckets ks (e::xs)).Perm (e::buckets ks xs) := by
  induction ks with
  | nil => simp at mem
  | cons k ks ih =>
    obtain ⟨fresh,nd⟩ := List.nodup_cons.mp nd
    by_cases eq : e.1=k
    · have h := skip e ks xs (eq ▸ fresh)
      apply List.Perm.of_eq
      simpa [buckets,eq] using congrArg
        (fun ys => e :: (xs.filter (fun p => decide (p.1=k)) ++ ys)) h
    · have h := ih nd ((List.mem_cons.mp mem).resolve_left eq)
      simpa [buckets,eq] using (h.append_left (xs.filter (fun p => decide (p.1=k)))).trans List.perm_middle

private theorem group (ks : List V) (nd : ks.Nodup) (allK : ∀ k, k ∈ ks) (xs : List (V × V)) :
    (buckets ks xs).Perm xs := by
  induction xs with
  | nil => simp [buckets]
  | cons e xs ih => exact (insertBucket e ks xs nd (allK _)).trans (ih.cons _)

private def entry (e : V × V) := (e.1,forgetOrder e)

private theorem starEq (s : Source V X) (v : V) :
    star s.data v = (((Incident s.edges).filter (fun e => decide (e.1=v))).map entry) := by
  change (((_ : List (V × V)).filter _).map Prod.snd).map _ = _
  rw [List.map_map]
  apply List.map_congr_left
  intro e he
  have h := of_decide_eq_true (List.mem_filter.mp he).2
  cases e; simp_all [entry]

omit [DecidableEq V] in
private theorem entriesEq (es : List (V × V)) : (Incident es).map entry = es.flatMap ends := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    have flip : forgetOrder e.swap = forgetOrder e := (show forgetOrder e = forgetOrder e.swap from Quot.sound (show e.swap=e.swap from rfl)).symm
    simpa [Incident,entry,ends,List.map_append,flip] using ih

theorem presents (s : Source V X) : Presents s.data s.input := by
  refine ⟨s.distinct,⟨s.edges,List.Perm.refl _,?_⟩,List.Perm.refl _,s.labelsOnce,s.allLabels⟩
  have h := (group s.verts s.distinct s.full (Incident s.edges)).map entry
  change (s.verts.flatMap (star s.data)).Perm (s.edges.flatMap ends)
  simpa only [buckets,List.map_flatMap,←starEq,entriesEq] using h

theorem decompose (s : Source V X) (p q : V) (edge : q ∈ neighbors s.edges p) :
    ∃ d : Decomposition s.input, d.graph.left.root=p ∧ d.graph.right.root=q :=
  decomposeAt s.presents p q edge

private theorem hasDecomposition (s : Source V X) [Nonempty V] : Nonempty (Decomposition s.input) := by
  obtain ⟨p⟩ := ‹Nonempty V›
  have h := s.degree p
  cases eq : neighbors s.edges p with
  | nil => rw [eq] at h; simp at h
  | cons q qs =>
    obtain ⟨d,_⟩ := s.decompose p q (by simp [eq])
    exact ⟨d⟩

theorem atDistance [DecidableEq W] [Nonempty V] [Nonempty W] (s : Source V X) (t : Source W X)
    (k : Nat) (hk : IsMaximum s.input t.input k) :
    ∃ a : CommonTaxa.Used X, IsGap s.input t.input a k ∧
      (Minimum s.input a.c ((a.names.length : Int)-1) ∨ Minimum t.input a.c ((a.names.length : Int)-1)) ∧
      a.names.length ≤ k+1 := by
  obtain ⟨ds⟩ := s.hasDecomposition
  obtain ⟨dt⟩ := t.hasDecomposition
  exact VertexGraph.atDistance ds dt k hk

theorem existsMaximum [DecidableEq W] [Nonempty V] [Nonempty W] (s : Source V X) (t : Source W X) :
    ∃ k, IsMaximum s.input t.input k := by
  obtain ⟨ds⟩ := s.hasDecomposition
  obtain ⟨dt⟩ := t.hasDecomposition
  let l := presentation ds.graph
  let r := presentation dt.graph
  obtain ⟨k,⟨a,ha⟩,ub⟩ := ParsimonyDistance.existsDistance l r
  refine ⟨k,⟨a,_,_,inputMinimum ds a.c,inputMinimum dt a.c,ha⟩,?_⟩
  intro b m gap
  obtain ⟨sc,tc,hs,ht,he⟩ := gap
  rw [uniqueMin hs (inputMinimum ds b.c),uniqueMin ht (inputMinimum dt b.c)] at he
  exact he ▸ ub b

theorem fourStates [DecidableEq W] [Nonempty V] [Nonempty W] (s : Source V X) (t : Source W X)
    (hk : IsMaximum s.input t.input 3) :
    ∃ a : CommonTaxa.Used X, IsGap s.input t.input a 3 ∧
      (Minimum s.input a.c ((a.names.length : Int)-1) ∨ Minimum t.input a.c ((a.names.length : Int)-1)) ∧
      a.names.length ≤ 4 := atDistance s t 3 hk


-- The same convex witness dominates every competing taxon map, including
-- maps into alphabets containing states absent from the leaves.
theorem optimalAgainstAllMaps [DecidableEq W] [Nonempty V] [Nonempty W]
    (s : Source V X) (t : Source W X) :
    ∃ (a : CommonTaxa.Used X) (l r : Int),
      Minimum s.input a.c l ∧ Minimum t.input a.c r ∧
      (l = (a.names.length : Int)-1 ∨ r = (a.names.length : Int)-1) ∧
      a.names.length ≤ (r-l).natAbs+1 ∧
      ∀ (σ : Type) (c : X → σ), ∃ u v : Int,
        Minimum s.input c u ∧ Minimum t.input c v ∧ (v-u).natAbs ≤ (r-l).natAbs := by
  obtain ⟨k,hk⟩ := existsMaximum s t
  obtain ⟨a,⟨l,r,hl,hr,gap⟩,conv,size⟩ := atDistance s t k hk
  refine ⟨a,l,r,hl,hr,conv.imp (uniqueMin hl) (uniqueMin hr),gap ▸ size,?_⟩
  intro σ c
  obtain ⟨ds⟩ := s.hasDecomposition
  obtain ⟨dt⟩ := t.hasDecomposition
  let left := presentation ds.graph
  let right := presentation dt.graph
  obtain ⟨b,_,_,same⟩ := CommonTaxa.restrictImage (ParsimonyDistance.rooted left) left.allTaxa c
  have sl : ParsimonyDistance.lengthOn left b.c = ParsimonyDistance.lengthOn left c :=
    same (ParsimonyDistance.rooted left)
  have sr : ParsimonyDistance.lengthOn right b.c = ParsimonyDistance.lengthOn right c :=
    same (ParsimonyDistance.rooted right)
  have gb : IsGap s.input t.input b
      (ParsimonyDistance.lengthOn right c - ParsimonyDistance.lengthOn left c).natAbs :=
    ⟨_,_,sl ▸ inputMinimum ds b.c,sr ▸ inputMinimum dt b.c,rfl⟩
  exact ⟨_,_,inputMinimum ds c,inputMinimum dt c,gap ▸ hk.2 b _ gb⟩

end Source
end GraphAxioms
