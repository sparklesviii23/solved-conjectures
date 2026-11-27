import Refinement

namespace ParsimonyDistance
open ExactScore ConvexAdjacency CommonTaxa

-- Delete a distinguished edge. Each component is a rooted full binary tree,
-- possibly a single leaf. The order of the halves and children is arbitrary.
structure XTree (X : Type) where
  left : Tree X
  right : Tree X
  once : (leaves (Tree.fork left right)).Nodup
  allTaxa : ∀ x, x ∈ leaves (Tree.fork left right)

def rooted (t : XTree X) := Tree.fork t.left t.right

noncomputable def lengthOn (t : XTree X) (c : X → σ) := score (rooted t) c

theorem unrootedMinimum (t : XTree X) (c : X → σ) :
    (∀ (a : Extension (t.left.map c)) (b : Extension (t.right.map c)),
      lengthOn t c ≤ edgeCost a b) ∧
    ∃ (a : Extension (t.left.map c)) (b : Extension (t.right.map c)),
      edgeCost a b = lengthOn t c := edgeMinimum _ _

noncomputable def gap (t u : XTree X) (a : Used X) :=
  (lengthOn u a.c - lengthOn t a.c).natAbs

def IsDistance (t u : XTree X) (k : Nat) :=
  (∃ a, gap t u a = k) ∧ ∀ a, gap t u a ≤ k

private theorem scoreBounds (v : Tree X) (c : X → σ) :
    0 ≤ score v c ∧ score v c < (leaves v).length := by
  induction v with
  | leaf x => simp [score,Tree.map,fitch,leaves]
  | fork l r il ir =>
    simp only [score] at *
    simp only [Tree.map,fitch,combine,leaves,List.length_append,Int.natCast_add]
    unfold bit
    split <;> omega

private theorem boundedMax (P : Nat → Prop) (b : Nat) (nonempty : ∃ n, P n)
    (bound : ∀ n, P n → n ≤ b) : ∃ k, P k ∧ ∀ n, P n → n ≤ k := by
  classical
  induction b with
  | zero =>
    obtain ⟨n,h⟩ := nonempty
    exact ⟨n,h,fun i hi => by have := bound i hi; omega⟩
  | succ b ih =>
    by_cases h : P (b+1)
    · exact ⟨_,h,bound⟩
    · exact ih (fun n hn => by have := bound n hn; by_cases eq : n=b+1 <;> grind)

theorem existsDistance (t u : XTree X) : ∃ k, IsDistance t u k := by
  obtain ⟨a,_⟩ := restrictImage _ t.allTaxa (fun _ => ())
  have m := boundedMax (fun n => ∃ a, gap t u a = n)
    ((leaves (rooted t)).length + (leaves (rooted u)).length) ⟨_,a,rfl⟩ (by
      intro n ⟨a,h⟩
      have ht := scoreBounds (rooted t) a.c
      have hu := scoreBounds (rooted u) a.c
      unfold gap lengthOn at h
      omega)
  obtain ⟨k,w,b⟩ := m
  exact ⟨k,w,fun a => b _ ⟨a,rfl⟩⟩

noncomputable def distance (t u : XTree X) := Classical.choose (existsDistance t u)

theorem distanceSpec (t u : XTree X) : IsDistance t u (distance t u) :=
  Classical.choose_spec (existsDistance t u)

private theorem oriented (t u : XTree X) (k : Nat) (c : Used X)
    (attain : lengthOn u c.c - lengthOn t c.c = k)
    (bound : ∀ a : Used X, lengthOn u a.c - lengthOn t a.c ≤ k) :
    ∃ a : Used X, lengthOn t a.c = (a.names.length : Int)-1 ∧
      lengthOn u a.c - lengthOn t a.c = k ∧ a.names.length ≤ k+1 := by
  obtain ⟨a,conv,same,up⟩ := convexRefine (rooted t) (rooted u) t.allTaxa t.once c.c
  have upper := bound a
  unfold lengthOn at attain upper
  have opt : Opt (rooted t) (rooted u) k a := ⟨conv,by omega⟩
  obtain ⟨b,⟨lo,hi⟩,len⟩ := descend (rooted t) (rooted u) t.allTaxa k
    (observedBound _ _ t.allTaxa k bound) a opt
  exact ⟨b,lo,hi,by omega⟩

theorem sharpStateBound (t u : XTree X) :
    ∃ a : Used X, gap t u a = distance t u ∧
      (lengthOn t a.c = (a.names.length : Int)-1 ∨ lengthOn u a.c = (a.names.length : Int)-1) ∧
      a.names.length ≤ distance t u + 1 := by
  obtain ⟨⟨c,hc⟩,ub⟩ := distanceSpec t u
  unfold gap at hc ub
  by_cases h : lengthOn t c.c ≤ lengthOn u c.c
  · obtain ⟨a,lo,hi,sz⟩ := oriented t u (distance t u) c (by omega) (by intro a; have := ub a; omega)
    exact ⟨a,by unfold gap; omega,Or.inl lo,sz⟩
  · obtain ⟨a,lo,hi,sz⟩ := oriented u t (distance t u) c (by omega) (by intro a; have := ub a; omega)
    exact ⟨a,by unfold gap; omega,Or.inr lo,sz⟩

theorem fourStates (t u : XTree X) (h : distance t u = 3) :
    ∃ a : Used X, gap t u a = 3 ∧
      (lengthOn t a.c = (a.names.length : Int)-1 ∨ lengthOn u a.c = (a.names.length : Int)-1) ∧
      a.names.length ≤ 4 := by
  simpa [h] using sharpStateBound t u

end ParsimonyDistance
