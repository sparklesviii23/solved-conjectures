import Std

namespace ForcedPath

abbrev Arc (n : Nat) := Fin n → Fin n → Prop

def Orientation {n} (G D : Arc n) : Prop :=
  ∀ x y, (G x y ↔ D x y ∨ D y x) ∧ ¬ (D x y ∧ D y x)

inductive Walk {V : Type} (D : V → V → Prop) : Nat → V → V → Prop where
  | nil (x) : Walk D 0 x x
  | step {m x y z} : D x y → Walk D m y z → Walk D (m+1) x z

noncomputable def distance {n} (D : Arc n) (x y : Fin n) : Nat := by
  classical
  exact ((List.range n).find? fun m => decide (Walk D m x y)).getD 0

noncomputable def wiener {n} (D : Arc n) : Nat :=
  ((List.finRange n).map fun x =>
    ((List.finRange n).map fun y => distance D x y).sum).sum

def Target : Prop :=
  ∀ k : Nat, 3 ≤ k → ∃ n : Nat, ∃ G : Arc n,
    (∀ x, ¬ G x x) ∧ (∀ x y, G x y → G y x) ∧
    (∃ c : Fin n → Fin 3, ∀ x y, G x y → c x ≠ c y) ∧
    ∀ D, Orientation G D → (∀ E, Orientation G E → wiener D ≤ wiener E) →
      ∃ p : Fin (k+1) → Fin n, (∀ i j, p i = p j → i = j) ∧
        ∀ i : Fin k, D (p i.castSucc) (p i.succ)

-- A representative sends to the common vertex. Three forbidden two-step
-- paths then force the edge from the predecessor to the threshold vertex.
theorem forceEdge {V : Type} (D : V → V → Prop) (r z a u v : V)
    (hr : D r z) (ha : D a z ∨ D z a) (hv : D a v ∨ D v a)
    (he : D u v ∨ D v u)
    (h₁ : ¬ (D r z ∧ D z a)) (h₂ : ¬ (D v a ∧ D a z))
    (h₃ : ¬ (D a v ∧ D v u)) : D u v := by
  grind

-- The endpoints of this two-step path are a nonedge, with an auxiliary
-- endpoint private to this copy of the gadget.
def PrivatePair {V : Type} (D G : V → V → Prop) (aux : V → Prop) : Prop :=
  ∃ x y z, D x y ∧ D y z ∧ x ≠ z ∧ ¬ G x z ∧ (aux x ∨ aux z)

-- Opposite spine edges yield a private pair in every copy, even when the
-- spine edges share a vertex. Neighborhood exclusions are symmetric.
theorem brokenLayer {V : Type} {D G : V → V → Prop} {aux : V → Prop}
    (z a b p u q v : V)
    (symm : ∀ x y, G x y → G y x)
    (edge : ∀ x y, G x y → D x y ∨ D y x)
    (ha : aux a) (hb : aux b) (hz : aux z)
    (haz : G a z) (hbz : G b z) (hau : G a u) (hbv : G b v)
    (forward : D p u) (backward : D v q)
    (nab : a ≠ b ∧ ¬ G a b) (nzu : z ≠ u ∧ ¬ G z u)
    (nzv : z ≠ v ∧ ¬ G z v) (nap : a ≠ p ∧ ¬ G a p)
    (nbq : b ≠ q ∧ ¬ G b q) : PrivatePair D G aux := by
  apply Classical.byContradiction
  intro h
  have ban (x y w : V) (hne : x ≠ w) (hn : ¬ G x w) (hx : aux x) :
      ¬ (D x y ∧ D y w) ∧ ¬ (D w y ∧ D y x) := by
    constructor
    · rintro ⟨h₁, h₂⟩
      exact h ⟨x, y, w, h₁, h₂, hne, hn, Or.inl hx⟩
    · rintro ⟨h₁, h₂⟩
      exact h ⟨w, y, x, h₁, h₂, Ne.symm hne, fun hg => hn (symm _ _ hg), Or.inr hx⟩
  have := ban a z b nab.1 nab.2 ha
  have := ban z a u nzu.1 nzu.2 hz
  have := ban z b v nzv.1 nzv.2 hz
  have := ban a u p nap.1 nap.2 ha
  have := ban b v q nbq.1 nbq.2 hb
  grind

private theorem zeroWalk {n} {D : Arc n} {x y} (h : Walk D 0 x y) : x = y := by
  cases h
  rfl

private theorem oneWalk {n} {D : Arc n} {x y} (h : Walk D 1 x y) : D x y := by
  cases h with
  | step he ht => cases zeroWalk ht; exact he

private theorem rangeStart (n t : Nat) (h : t ≤ n) :
    List.range n = List.range t ++ (List.range (n-t)).map (t + ·) := by
  rw [← List.range_add]
  congr 1
  omega

theorem distanceArc {n} {D : Arc n} {x y} (hn : 2 ≤ n) (hne : x ≠ y)
    (h : D x y) : distance D x y = 1 := by
  classical
  have h₀ : ¬ Walk D 0 x y := fun w => hne (zeroWalk w)
  have h₁ : Walk D 1 x y := .step h (.nil y)
  unfold distance
  rw [rangeStart n 2 hn, List.find?_append]
  change (([0,1].find? _).or _).getD 0 = 1
  simp [h₀, h₁]

theorem distanceTwo {n} {D : Arc n} {x y z} (hn : 3 ≤ n) (hne : x ≠ z)
    (h₁ : D x y) (h₂ : D y z) (hnon : ¬ D x z) : distance D x z = 2 := by
  classical
  have hw₀ : ¬ Walk D 0 x z := fun w => hne (zeroWalk w)
  have hw₁ : ¬ Walk D 1 x z := fun w => hnon (oneWalk w)
  have hw₂ : Walk D 2 x z := .step h₁ (.step h₂ (.nil z))
  unfold distance
  rw [rangeStart n 3 hn, List.find?_append]
  change (([0,1,2].find? _).or _).getD 0 = 2
  simp [hw₀, hw₁, hw₂]

private theorem selectedSum {α} (f : α → Nat) (s t : List α)
    (hu : s.Nodup) (hi : s ⊆ t) : (s.map f).sum ≤ (t.map f).sum := by
  induction s generalizing t with
  | nil => simp
  | cons a l ih =>
    obtain ⟨pre, post, rfl⟩ := List.append_of_mem (hi List.mem_cons_self)
    obtain ⟨hf, ht⟩ := List.nodup_cons.mp hu
    have sub : l ⊆ pre ++ post := by
      intro x hx
      have := hi (List.mem_cons_of_mem a hx)
      simp at this ⊢
      grind
    have := ih (pre ++ post) ht sub
    simp at this ⊢
    omega

private def cells {n} (rows : List (Fin n)) :=
  rows.flatMap fun x => (List.finRange n).map (x, ·)

private theorem cellsSum {n} (D : Arc n) (rows : List (Fin n)) :
    ((cells rows).map (fun p => distance D p.1 p.2)).sum =
    (rows.map fun x => ((List.finRange n).map fun y => distance D x y).sum).sum := by
  induction rows with
  | nil => simp [cells]
  | cons x xs ih =>
    simp [cells, List.map_map, Function.comp_def] at *
    exact ih

private theorem constantSum {α} (f : α → Nat) (s : List α) (c : Nat)
    (h : ∀ p ∈ s, f p = c) : (s.map f).sum = s.length * c := by
  rw [List.map_congr_left (g := Function.const α c) h, List.map_const, List.sum_replicate_nat]

-- The arcs list may contain all arcs. Each pair in extra records the
-- endpoints of a two-step path, together with a proof that it is a nonarc.
theorem packedScore {n} (D : Arc n) (hn : 3 ≤ n)
    (arcs extra : List (Fin n × Fin n)) (hu : (arcs ++ extra).Nodup)
    (ha : ∀ p ∈ arcs, p.1 ≠ p.2 ∧ D p.1 p.2)
    (he : ∀ p ∈ extra, p.1 ≠ p.2 ∧ ¬ D p.1 p.2 ∧ ∃ y, D p.1 y ∧ D y p.2) :
    arcs.length + 2 * extra.length ≤ wiener D := by
  let f := fun p : Fin n × Fin n => distance D p.1 p.2
  have sub : arcs ++ extra ⊆ cells (List.finRange n) := by
    intro p _
    exact List.mem_flatMap.mpr ⟨p.1, List.mem_finRange _, List.mem_map.mpr
      ⟨p.2, List.mem_finRange _, rfl⟩⟩
  have hs := selectedSum f _ _ hu sub
  have a := constantSum f arcs 1 fun p hp =>
    distanceArc (by omega) (ha p hp).1 (ha p hp).2
  have b := constantSum f extra 2 fun p hp => by
    obtain ⟨hne, hnon, y, h₁, h₂⟩ := he p hp
    exact distanceTwo hn hne h₁ h₂ hnon
  rw [List.map_append, List.sum_append, a, b] at hs
  change _ ≤ ((cells (List.finRange n)).map (fun p => distance D p.1 p.2)).sum at hs
  rw [cellsSum] at hs
  unfold wiener
  omega

-- Read the copy index from the first private endpoint, using the second
-- endpoint if the first lies on the common spine.
theorem layerScore {n L} (D : Arc n) (hn : 3 ≤ n)
    (arcs : List (Fin n × Fin n)) (hu : arcs.Nodup)
    (ha : ∀ p ∈ arcs, p.1 ≠ p.2 ∧ D p.1 p.2)
    (owner : Fin n → Option (Fin L))
    (hw : ∀ t : Fin L, ∃ p : Fin n × Fin n,
      (owner p.1).or (owner p.2) = some t ∧
      p.1 ≠ p.2 ∧ ¬ D p.1 p.2 ∧ ∃ y, D p.1 y ∧ D y p.2) :
    arcs.length + 2 * L ≤ wiener D := by
  classical
  let pick := fun t => Classical.choose (hw t)
  have spec (t) := Classical.choose_spec (hw t)
  have inj {s t} (h : pick s = pick t) : s = t := by
    have hs : (owner (pick s).1).or (owner (pick s).2) = some s := (spec s).1
    rw [h] at hs
    exact Option.some.inj (hs.symm.trans (spec t).1)
  let extra := (List.finRange L).map pick
  have he : extra.Nodup :=
    List.pairwise_map.mpr ((List.nodup_finRange L).imp fun h eq => h (inj eq))
  have valid (p) (hp : p ∈ extra) :
      p.1 ≠ p.2 ∧ ¬ D p.1 p.2 ∧ ∃ y, D p.1 y ∧ D y p.2 := by
    obtain ⟨t, _, rfl⟩ := List.mem_map.mp hp
    exact (spec t).2
  have disj : (arcs ++ extra).Nodup := by
    apply List.nodup_append.mpr
    refine ⟨hu, he, ?_⟩
    rintro a h₁ _ h₂ rfl
    exact (valid a h₂).2.1 (ha a h₁).2
  simpa [extra] using packedScore D hn arcs extra disj ha valid

inductive Vertex (k : Nat) (T : Type) where
  | spine (i : Fin (k+1))
  | hub (t : T)
  | anchor (t : T) (i : Fin k)
  deriving DecidableEq

namespace Vertex

def comparison {k T} : Vertex k T → Vertex k T → Prop
  | .spine i, .spine j => j.val = i.val + 1
  | .anchor t _, .hub s => t = s
  | .anchor _ i, .spine j => i.val < j.val
  | _, _ => False

def adjacent {k T} (x y : Vertex k T) := comparison x y ∨ comparison y x

def owner {k T} : Vertex k T → Option T
  | .spine _ => none
  | .hub t | .anchor t _ => some t

def embed {k T} (t : T) : Vertex k Unit → Vertex k T
  | .spine i => .spine i
  | .hub _ => .hub t
  | .anchor _ i => .anchor t i

theorem embedInj {k T} (t : T) {x y : Vertex k Unit} (h : embed t x = embed t y) : x = y := by
  cases x <;> cases y <;> simp_all [embed]

theorem embedAdjacent {k T} (t : T) (x y : Vertex k Unit) :
    adjacent (embed t x) (embed t y) ↔ adjacent x y := by
  cases x <;> cases y <;> simp [embed, adjacent, comparison]

theorem localWitness {k T} (D : Vertex k T → Vertex k T → Prop)
    (hor : ∀ x y, adjacent x y ↔ D x y ∨ D y x)
    (i j : Fin k) (hne : i ≠ j)
    (hf : D (.spine i.castSucc) (.spine i.succ))
    (hb : D (.spine j.succ) (.spine j.castSucc)) (t : T) :
    ∃ x z, (owner x).or (owner z) = some t ∧ x ≠ z ∧ ¬ D x z ∧ ∃ y, D x y ∧ D y z := by
  let d := fun x y => D (embed t x) (embed t y)
  have dir (x y : Vertex k Unit) (h : adjacent x y) : d x y ∨ d y x :=
    (hor _ _).mp ((embedAdjacent t x y).mpr h)
  have w := brokenLayer (D := d) (G := adjacent) (aux := fun x => owner x = some ())
    (.hub ()) (.anchor () i) (.anchor () j)
    (.spine i.castSucc) (.spine i.succ) (.spine j.castSucc) (.spine j.succ)
    (fun _ _ h => Or.symm h) dir rfl rfl rfl
    (Or.inl rfl) (Or.inl rfl)
    (Or.inl (Nat.lt_succ_self _)) (Or.inl (Nat.lt_succ_self _)) hf hb
    (by simp [hne, adjacent, comparison])
    (by simp [adjacent, comparison]) (by simp [adjacent, comparison])
    (by simp [adjacent, comparison]) (by simp [adjacent, comparison])
  obtain ⟨x, y, z, hxy, hyz, hxz, hnon, haux⟩ := w
  refine ⟨embed t x, embed t z, ?_, fun h => hxz (embedInj t h), ?_, embed t y, hxy, hyz⟩
  · cases x <;> cases z <;> simp_all [embed, owner]
  · exact fun h => hnon ((embedAdjacent t x z).mp ((hor _ _).mpr (Or.inl h)))

def color {k T} : Vertex k T → Fin 3
  | .spine i => ⟨i.val % 2, by omega⟩
  | .hub _ => 0
  | .anchor _ _ => 2

theorem colored {k T} {x y : Vertex k T} (h : adjacent x y) : color x ≠ color y := by
  intro eq
  have hv := congrArg Fin.val eq
  cases x <;> cases y <;> simp [adjacent, comparison, color] at * <;> omega

def vertices (k L : Nat) : List (Vertex k (Fin L)) :=
  (List.finRange (k+1)).map spine ++ (List.finRange L).flatMap fun t =>
    hub t :: (List.finRange k).map (anchor t)

private theorem listed {k L} (x : Vertex k (Fin L)) : x ∈ vertices k L := by
  cases x with
  | spine i => simp [vertices, List.mem_map, List.mem_finRange]
  | hub t =>
    exact List.mem_append_right _ (List.mem_flatMap.mpr ⟨t, List.mem_finRange _, List.mem_cons_self⟩)
  | anchor t i =>
    exact List.mem_append_right _ (List.mem_flatMap.mpr ⟨t, List.mem_finRange _,
      List.mem_cons_of_mem _ (List.mem_map.mpr ⟨i, List.mem_finRange _, rfl⟩)⟩)

abbrev Index (k L) := Fin (vertices k L).length

def encode {k L} (x : Vertex k (Fin L)) : Index k L :=
  ⟨(vertices k L).idxOf x, List.idxOf_lt_length_of_mem (listed x)⟩

def decode {k L} (i : Index k L) := (vertices k L)[i.val]

@[simp] theorem decodeEncode {k L} (x : Vertex k (Fin L)) : decode (encode x) = x :=
  List.getElem_idxOf _

def graph (k L) (x y : Index k L) := adjacent (decode x) (decode y)

theorem coloredGraph (k L) : ∃ c : Index k L → Fin 3, ∀ x y, graph k L x y → c x ≠ c y :=
  ⟨fun x => color (decode x), fun _ _ h => colored h⟩

theorem mixedScore {k L} (hk : 3 ≤ k) (D : Arc (vertices k L).length)
    (hor : Orientation (graph k L) D)
    (i j : Fin k)
    (hf : D (encode (.spine i.castSucc)) (encode (.spine i.succ)))
    (hb : D (encode (.spine j.succ)) (encode (.spine j.castSucc)))
    (arcs : List (Index k L × Index k L)) (hu : arcs.Nodup)
    (ha : ∀ p ∈ arcs, p.1 ≠ p.2 ∧ D p.1 p.2) :
    arcs.length + 2*L ≤ wiener D := by
  have hn : 3 ≤ (vertices k L).length := by
    simp only [vertices, List.length_append, List.length_map, List.length_finRange]
    omega
  apply layerScore D hn arcs hu ha (fun x => owner (decode x))
  intro t
  let d := fun x y : Vertex k (Fin L) => D (encode x) (encode y)
  have hd (x y) : adjacent x y ↔ d x y ∨ d y x := by
    simpa [graph, d] using (hor (encode x) (encode y)).1
  have hij : i ≠ j := by
    rintro rfl
    exact (hor _ _).2 ⟨hf, hb⟩
  obtain ⟨x,z,ht,hxz,hnon,y,hxy,hyz⟩ := localWitness d hd i j hij hf hb t
  refine ⟨(encode x, encode z), ?_, ?_, hnon, encode y, hxy, hyz⟩
  · simpa using ht
  · intro eq
    apply hxz
    simpa using congrArg decode eq

theorem comparisonAsymm {k T} (x y : Vertex k T) : comparison x y → ¬ comparison y x := by
  cases x <;> cases y <;> simp [comparison] <;> omega

def reference (k L) (x y : Index k L) := comparison (decode x) (decode y)

theorem referenceOrientation (k L) : Orientation (graph k L) (reference k L) :=
  fun x y => ⟨Iff.rfl, fun h => comparisonAsymm (decode x) (decode y) h.1 h.2⟩

private theorem cellsUnique (n : Nat) : (cells (List.finRange n)).Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro x _
    exact List.pairwise_map.mpr ((List.nodup_finRange n).imp fun h e => h (congrArg Prod.snd e))
  · apply (List.nodup_finRange n).imp
    intro a b h x hx y hy e
    obtain ⟨u, _, rfl⟩ := List.mem_map.mp hx
    obtain ⟨v, _, rfl⟩ := List.mem_map.mp hy
    exact h (congrArg Prod.fst e)

noncomputable def edgeList (k L) : List (Index k L × Index k L) := by
  classical
  exact (cells (List.finRange _)).filter fun p => decide (reference k L p.1 p.2)

theorem memEdgeList {k L} (p : Index k L × Index k L) :
    p ∈ edgeList k L ↔ reference k L p.1 p.2 := by
  classical
  have hm : p ∈ cells (List.finRange _) := List.mem_flatMap.mpr
    ⟨p.1, List.mem_finRange _, List.mem_map.mpr ⟨p.2, List.mem_finRange _, rfl⟩⟩
  simp [edgeList, hm]

theorem mixedEdgeBound {k L} (hk : 3 ≤ k) (D : Arc (vertices k L).length)
    (hor : Orientation (graph k L) D) (i j : Fin k)
    (hf : D (encode (.spine i.castSucc)) (encode (.spine i.succ)))
    (hb : D (encode (.spine j.succ)) (encode (.spine j.castSucc))) :
    (edgeList k L).length + 2*L ≤ wiener D := by
  classical
  let direct := fun p : Index k L × Index k L => if D p.1 p.2 then p else p.swap
  have uniq : (edgeList k L).Nodup := (cellsUnique _).filter _
  have du : ((edgeList k L).map direct).Nodup := by
    apply List.pairwise_map.mpr
    apply List.Pairwise.imp_of_mem _ uniq
    intro a b ha hb hab e
    have ra := (memEdgeList a).mp ha
    have rb := (memEdgeList b).mp hb
    have no := (referenceOrientation k L a.1 a.2).2
    cases a; cases b
    simp only [direct] at e
    split at e <;> split at e <;> simp_all [Prod.swap] <;> grind
  have valid (p) (hp : p ∈ (edgeList k L).map direct) : p.1 ≠ p.2 ∧ D p.1 p.2 := by
    obtain ⟨⟨a,b⟩, hmem, rfl⟩ := List.mem_map.mp hp
    have hr := (memEdgeList _).mp hmem
    have hd := (hor a b).1.mp ((referenceOrientation k L a b).1.mpr (Or.inl hr))
    have hab : a ≠ b := by
      rintro rfl
      exact (referenceOrientation k L _ _).2 ⟨hr,hr⟩
    simp only [direct]
    split <;> simp_all [Prod.swap, Ne.symm]
  simpa using mixedScore hk D hor i j hf hb _ du valid

theorem pathBelow {k L} (hk : 3 ≤ k) (D : Arc (vertices k L).length)
    (hor : Orientation (graph k L) D) (low : wiener D < (edgeList k L).length + 2*L) :
    ∃ p : Fin (k+1) → Index k L, (∀ i j, p i = p j → i = j) ∧
      ∀ i : Fin k, D (p i.castSucc) (p i.succ) := by
  classical
  let s := fun i : Fin (k+1) => encode (L := L) (spine i)
  have inj (i j) (h : s i = s j) : i = j := by
    have e := congrArg decode h
    simpa [s] using e
  by_cases forward : ∀ i : Fin k, D (s i.castSucc) (s i.succ)
  · exact ⟨s, inj, forward⟩
  obtain ⟨j,hj⟩ := Classical.not_forall.mp forward
  have dirs (i : Fin k) : D (s i.castSucc) (s i.succ) ∨ D (s i.succ) (s i.castSucc) := by
    apply (hor _ _).1.mp
    simp [s, graph, adjacent, comparison]
  have back := (dirs j).resolve_left hj
  refine ⟨fun i => s i.rev, fun i j h => Fin.rev_inj.mp (inj _ _ h), ?_⟩
  intro i
  change D (s i.castSucc.rev) (s i.succ.rev)
  rw [Fin.rev_succ, Fin.rev_castSucc]
  apply (dirs i.rev).resolve_left
  intro h
  exact Nat.not_le_of_gt low (mixedEdgeBound hk D hor i.rev j h back)

theorem targetFromUpper
    (upper : ∀ k : Nat, 3 ≤ k → ∃ L,
      wiener (reference k L) < (edgeList k L).length + 2*L) : Target := by
  intro k hk
  obtain ⟨L, h⟩ := upper k hk
  refine ⟨_, graph k L, ?_, ?_, coloredGraph k L, ?_⟩
  · intro x hx
    have c := colored hx
    exact c rfl
  · intro x y hxy
    exact Or.symm hxy
  · intro D hor hmin
    exact pathBelow hk D hor (Nat.lt_of_le_of_lt (hmin _ (referenceOrientation k L)) h)

private def walkShape {k L} (x z : Vertex k (Fin L)) (m : Nat) : Prop :=
  match x, z with
  | .spine i, .spine j => j.val = i.val + m
  | .anchor _ _, _ => comparison x z
  | _, _ => False

private theorem referenceWalk {k L m} {x z : Index k L} (w : Walk (reference k L) m x z) :
    m = 0 ∧ x = z ∨ walkShape (decode x) (decode z) m := by
  induction w with
  | nil => exact Or.inl ⟨rfl,rfl⟩
  | @step m x y z he _ ih =>
    right
    change comparison (decode x) (decode y) at he
    rcases ih with ⟨rfl,rfl⟩ | h
    · generalize decode x = a at *
      generalize decode y = b at *
      cases a <;> cases b <;> simp_all [walkShape, comparison]
    · generalize decode x = a at *
      generalize decode y = b at *
      generalize decode z = c at *
      cases a <;> cases b <;> cases c <;> simp_all [walkShape, comparison] <;> omega

private def onSpine {k T} : Vertex k T → Bool
  | .spine _ => true
  | _ => false

private theorem distanceBudget {k L} (hn : 2 ≤ (vertices k L).length) (x z : Index k L) :
    distance (reference k L) x z ≤
      (if @decide (reference k L x z) (Classical.propDecidable _) then 1 else 0) +
      (if onSpine (decode x) && onSpine (decode z) then k else 0) := by
  classical
  by_cases h : reference k L x z
  · have ne : x ≠ z := by
      rintro rfl
      exact (referenceOrientation k L x x).2 ⟨h,h⟩
    simp [h, distanceArc hn ne h]
  · simp only [h, decide_false, Bool.false_eq_true, ite_false, Nat.zero_add]
    unfold distance
    cases hf : (List.range (vertices k L).length).find? (fun m => decide (Walk (reference k L) m x z)) with
    | none => simp
    | some m =>
      have hit := List.find?_some hf
      have hw : Walk (reference k L) m x z := of_decide_eq_true hit
      obtain ⟨rfl,_⟩ | hs := referenceWalk hw
      · simp
      · change ¬ comparison (decode x) (decode z) at h
        generalize decode x = a at *
        generalize decode z = b at *
        cases a <;> cases b <;> simp_all [walkShape, comparison, onSpine] <;> omega

private theorem lengthFilterMap {α β} (s : List α) (f : α → β) (p : β → Bool) :
    ((s.map f).filter p).length = (s.filter (fun a => p (f a))).length := by
  induction s with
  | nil => rfl
  | cons a s ih => by_cases h : p (f a) <;> simp_all

private theorem spineCount (k L) :
    ((List.finRange (vertices k L).length).filter (fun i => onSpine (decode i))).length = k+1 := by
  have mapped : (List.finRange (vertices k L).length).map decode = vertices k L := by
    apply List.ext_getElem (by simp)
    intro i h₁ h₂
    simp [List.getElem_finRange, decode]
  rw [← lengthFilterMap, mapped]
  have aux (ts : List (Fin L)) : ((ts.flatMap fun t =>
      hub t :: (List.finRange k).map (anchor t)).filter onSpine) = [] := by
    induction ts with
    | nil => rfl
    | cons t ts ih =>
      simp [List.filter_append, onSpine, ih, List.filter_eq_nil_iff, List.mem_map]
  simp [vertices, List.filter_append, aux, lengthFilterMap, onSpine]
  rw [List.filter_eq_self.mpr (by simp), List.length_finRange]

private theorem squareFilter {α} (rows cols : List α) (p : α → Bool) :
    ((rows.flatMap fun x => cols.map (x, ·)).filter
      (fun q => p q.1 && p q.2)).length = (rows.filter p).length * (cols.filter p).length := by
  induction rows with
  | nil => simp
  | cons x xs ih =>
    simp only [List.flatMap_cons, List.filter_append, List.length_append, lengthFilterMap, ih]
    by_cases h : p x <;> simp [h, Nat.add_mul, Nat.add_comm]

private theorem sumBudget {α} (s : List α) (f : α → Nat) (p q : α → Bool) (k : Nat)
    (hb : ∀ a, f a ≤ (if p a then 1 else 0) + (if q a then k else 0)) :
    (s.map f).sum ≤ (s.filter p).length + (s.filter q).length*k := by
  induction s with
  | nil => simp
  | cons a s ih =>
    have := hb a
    by_cases hp : p a <;> by_cases hq : q a <;> simp_all [Nat.add_mul] <;> omega

theorem referenceUpper {k L} (hk : 3 ≤ k) :
    wiener (reference k L) ≤ (edgeList k L).length + (k+1)*(k+1)*k := by
  classical
  have hn : 2 ≤ (vertices k L).length := by
    simp only [vertices, List.length_append, List.length_map, List.length_finRange]
    omega
  let r := List.finRange (vertices k L).length
  have h := sumBudget (cells r) (fun p => distance (reference k L) p.1 p.2)
    (fun p => decide (reference k L p.1 p.2))
    (fun p => onSpine (decode p.1) && onSpine (decode p.2)) k
    (fun p => distanceBudget hn p.1 p.2)
  rw [cellsSum] at h
  have sq := squareFilter r r (fun i => onSpine (decode i))
  change ((cells r).filter _).length = _ at sq
  rw [sq] at h
  simpa [r, spineCount, edgeList, wiener] using h

theorem forcedPath : Target := by
  apply targetFromUpper
  intro k hk
  refine ⟨(k+1)*(k+1)*k + 1, ?_⟩
  have h := referenceUpper (L := (k+1)*(k+1)*k + 1) hk
  omega

end Vertex
end ForcedPath
