import Competitor

namespace ColoringGap

private def cart (xs : List α) (ys : List β) := xs.flatMap (fun x => ys.map (Prod.mk x))

private theorem inCart {x : α} {y : β} {xs ys} (hx : x ∈ xs) (hy : y ∈ ys) :
    (x,y) ∈ cart xs ys := List.mem_flatMap.mpr ⟨x,hx,List.mem_map.mpr ⟨y,hy,rfl⟩⟩

private theorem cartNodup {xs : List α} {ys : List β} (hx : xs.Nodup) (hy : ys.Nodup) :
    (cart xs ys).Nodup := by
  apply List.pairwise_flatMap.mpr
  constructor
  · intro a _
    exact hy.map _ (fun _ _ ne eq => ne (congrArg Prod.snd eq))
  · apply hx.imp
    intro a b ne x h y g eq
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp h
    obtain ⟨_,_,rfl⟩ := List.mem_map.mp g
    exact ne (congrArg Prod.fst eq)

def vertices (k M : Nat) : List (Vertex k M) :=
  (List.finRange (k+1)).map Vertex.path ++
  ((cart (List.finRange k) (List.finRange M)).map (fun p => Vertex.anchor p.1 p.2) ++
  (List.finRange M).map Vertex.hub)

private theorem verticesAll (x : Vertex k M) : x ∈ vertices k M := by
  cases x with
  | path j => exact List.mem_append_left _ (List.mem_map.mpr ⟨j,List.mem_finRange _,rfl⟩)
  | hub t => apply List.mem_append_right; apply List.mem_append_right
             exact List.mem_map.mpr ⟨t,List.mem_finRange _,rfl⟩
  | anchor i t => apply List.mem_append_right; apply List.mem_append_left
                  exact List.mem_map.mpr ⟨(i,t),inCart (List.mem_finRange _) (List.mem_finRange _),rfl⟩

private theorem verticesNodup (k M : Nat) : (vertices k M).Nodup := by
  unfold vertices
  apply List.nodup_append.mpr
  refine ⟨(List.nodup_finRange _).map _ (by simp), ?_, ?_⟩
  · apply List.nodup_append.mpr
    refine ⟨(cartNodup (List.nodup_finRange _) (List.nodup_finRange _)).map _ ?_,
      (List.nodup_finRange _).map _ (by simp), ?_⟩
    · rintro ⟨a,b⟩ ⟨c,d⟩
      simp
    · simp
      rintro _ _ _ _ rfl _; simp
  · simp
    intro a b hb
    rcases hb with ⟨_,_,_,rfl⟩ | ⟨_,rfl⟩ <;> simp

def orderedPairs (k M : Nat) := cart (vertices k M) (vertices k M)
noncomputable def W (D : Vertex k M → Vertex k M → Prop) :=
  ((orderedPairs k M).map (fun e => distance D e.1 e.2)).sum

private def isArc (e : Vertex k M × Vertex k M) := decide (forward e.1 e.2)
private def isCore (e : Vertex k M × Vertex k M) := corePair e.1 e.2

private theorem sumUpper (ps : List (Vertex k M × Vertex k M)) :
    (ps.map (fun e => distance forward e.1 e.2)).sum ≤
      (ps.filter isArc).length + (ps.filter isCore).length * k := by
  induction ps with
  | nil => simp
  | cons e es ih =>
    have b := forwardDistanceBound e.1 e.2
    by_cases h : forward e.1 e.2 <;> cases g : corePair e.1 e.2 <;>
      simp [isArc, isCore, h, g, Nat.succ_mul] at * <;> omega

private def indexPairs (k : Nat) := cart (List.finRange (k+1)) (List.finRange (k+1))

private theorem countCore (k M : Nat) :
    ((orderedPairs k M).filter isCore).length ≤ (indexPairs k).length := by
  let lift (p : Fin (k+1) × Fin (k+1)) : Vertex k M × Vertex k M := (.path p.1,.path p.2)
  have nd := (cartNodup (verticesNodup k M) (verticesNodup k M)).filter isCore
  have sub : (orderedPairs k M).filter isCore ⊆ (indexPairs k).map lift := by
    rintro ⟨x,y⟩ h
    have core := (List.mem_filter.mp h).2
    cases x <;> cases y <;> simp [isCore,corePair] at core
    exact List.mem_map.mpr ⟨(_,_),inCart (List.mem_finRange _) (List.mem_finRange _),rfl⟩
  simpa [orderedPairs] using List.Nodup.length_le_of_subset nd sub

theorem forwardOrientation (x y : Vertex k M) :
    (Adj x y ↔ forward x y ∨ forward y x) ∧ ¬ (forward x y ∧ forward y x) := by
  cases x <;> cases y <;> simp [Adj,site,adjacent,forward] <;> omega

private def orient (c : Vertex k M → Fin k) (e : Vertex k M × Vertex k M) :=
  if c e.2 < c e.1 then e else e.swap

private theorem orientedEdge (c : Vertex k M → Fin k) (hc : Proper c)
    (e : Vertex k M × Vertex k M) (he : forward e.1 e.2) :
    (orient c e).1 ≠ (orient c e).2 ∧ induced c (orient c e).1 (orient c e).2 := by
  have adj := (forwardOrientation _ _).1.mpr (Or.inl he)
  have ne := hc _ _ adj
  have flip : Adj e.2 e.1 := adjSymm adj
  by_cases h : c e.2 < c e.1
  · exact (by simpa [orient,h,induced] using And.intro (fun eq => ne (congrArg c eq)) (And.intro adj h))
  · have rank : c e.1 < c e.2 := by omega
    simpa [orient,h,induced] using And.intro (fun eq => ne (congrArg c eq.symm)) (And.intro flip rank)

private theorem orientedInject (c : Vertex k M → Fin k) {e f : Vertex k M × Vertex k M}
    (he : forward e.1 e.2) (hf : forward f.1 f.2) (eq : orient c e = orient c f) : e = f := by
  by_cases h : c e.2 < c e.1 <;> by_cases g : c f.2 < c f.1 <;> simp [orient,h,g] at eq
  · exact eq
  · subst e
    exact False.elim ((forwardOrientation _ _).2 ⟨hf,he⟩)
  · subst f
    exact False.elim ((forwardOrientation _ _).2 ⟨he,hf⟩)
  · exact eq

def copies (k : Nat) := (indexPairs k).length * k + 1

theorem strictGap (hk : 0 < k) (c : Vertex k (copies k) → Fin k) (hc : Proper c) :
    W (@forward k (copies k)) < W (induced c) := by
  let ps := orderedPairs k (copies k)
  let fs := ps.filter isArc
  have nd : fs.Nodup := (cartNodup (verticesNodup _ _) (verticesNodup _ _)).filter _
  have arc {e} (h : e ∈ fs) : forward e.1 e.2 := of_decide_eq_true (List.mem_filter.mp h).2
  have mapped : (fs.map (orient c)).Nodup := by
    apply List.pairwise_map.mpr
    exact nd.imp_of_mem (fun h g ne eq => ne (orientedInject c (arc h) (arc g) eq))
  have lo := expandedLower hk c hc ps (fs.map (orient c))
    (fun e => inCart (verticesAll e.1) (verticesAll e.2)) mapped (by
      intro e h
      obtain ⟨p,hm,rfl⟩ := List.mem_map.mp h
      exact orientedEdge c hc p (arc hm))
  have up := sumUpper ps
  have bound := Nat.mul_le_mul_right k (countCore k (copies k))
  change (ps.filter isCore).length * k ≤ _ at bound
  simp only [List.length_map] at lo
  change fs.length + 2 * copies k ≤ W (induced c) at lo
  change W (@forward k (copies k)) ≤ fs.length + _ at up
  have size : copies k = (indexPairs k).length * k + 1 := rfl
  omega

def threeColor : Vertex k M → Fin 3
  | .path j => ⟨j.val % 2, by omega⟩
  | .anchor _ _ => 2
  | .hub _ => 0

theorem threeProper (x y : Vertex k M) (h : Adj x y) : threeColor x ≠ threeColor y := by
  intro eq
  have same := congrArg Fin.val eq
  cases x <;> cases y <;> simp_all [Adj,site,adjacent,threeColor] <;> try omega
  case path.anchor j _ _ =>
    have h : j.val % 2 = 2 := congrArg Fin.val eq
    omega
  case anchor.path _ _ j =>
    have h : 2 = j.val % 2 := congrArg Fin.val eq
    omega

def IsOrientation {V : Type} (G D : V → V → Prop) :=
  ∀ x y, (G x y ↔ D x y ∨ D y x) ∧ ¬(D x y ∧ D y x)

noncomputable def directedW {V : Type} (vs : List V) (D : V → V → Prop) :=
  ((cart vs vs).map (fun e => distance D e.1 e.2)).sum

-- The finite graph is supplied by its vertex type, duplicate-free exhaustive
-- enumeration and symmetric irreflexive adjacency relation.
theorem conjecture20 (k : Nat) (hk : 3 ≤ k) :
    ∃ (V : Type) (vs : List V) (G : V → V → Prop),
      vs.Nodup ∧ (∀ v, v ∈ vs) ∧ (∀ v, ¬G v v) ∧ (∀ x y, G x y → G y x) ∧
      (∃ f : V → Fin 3, ∀ x y, G x y → f x ≠ f y) ∧
      ∀ c : V → Fin k, (∀ x y, G x y → c x ≠ c y) →
        ¬ (∀ D, IsOrientation G D →
            directedW vs (fun x y => G x y ∧ c y < c x) ≤ directedW vs D) := by
  refine ⟨Vertex k (copies k), vertices k (copies k), Adj, verticesNodup _ _,
    verticesAll, ?_, fun _ _ h => adjSymm h, ⟨threeColor, threeProper⟩, ?_⟩
  · intro v
    cases v <;> simp [Adj, site, adjacent]
  · intro c hc minimal
    exact Nat.not_le_of_gt (strictGap (by omega) c hc) (minimal forward forwardOrientation)

end ColoringGap
