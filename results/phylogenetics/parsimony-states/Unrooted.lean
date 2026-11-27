import ParsimonyDistance

namespace Unrooted
open ExactScore ConvexAdjacency CommonTaxa ParsimonyDistance

inductive OrderChange : Tree X → Tree X → Prop where
  | leaf (x : X) : OrderChange (.leaf x) (.leaf x)
  | keep : OrderChange a b → OrderChange c d → OrderChange (.fork a c) (.fork b d)
  | swap : OrderChange a b → OrderChange c d → OrderChange (.fork a c) (.fork d b)

private theorem combineComm (a b : Summary σ) : combine a b = combine b a := by
  classical
  unfold combine
  simp only [and_comm, or_comm, Int.add_comm a.score b.score]

private theorem orderSummary {v w : Tree X} (h : OrderChange v w) (c : X → σ) : fitch (v.map c) = fitch (w.map c) := by
  induction h with
  | leaf => rfl
  | keep _ _ il ir => simp only [Tree.map,fitch]; rw [il,ir]
  | swap _ _ il ir => simp only [Tree.map,fitch]; rw [il,ir]; exact combineComm _ _

-- The same three branches meet the same central vertex, whichever incident
-- edge is distinguished. Its assigned state z is retained by the move.
private theorem joinCost {l m r : Tree σ} (a : Extension l) (b : Extension m) (c : Extension r) (z : σ) :
    edgeCost (.fork z a b) c = edgeCost a (.fork z b c) := by
  change costAt a z + costAt b z + bit (z ≠ z) + costAt c (label c) + bit (z ≠ label c) =
    costAt a (label a) + (costAt b z + costAt c z + bit (z ≠ z)) + bit (label a ≠ z)
  rw [shiftCost a z,shiftCost c z]
  have sym : bit (z ≠ label c) = bit (label c ≠ z) := by rw [ne_comm]
  omega

theorem rotateScore (l m r : Tree σ) :
    (fitch (.fork (.fork l m) r)).score = (fitch (.fork l (.fork m r))).score := by
  obtain ⟨ab,c,h₁⟩ := (edgeMinimum (.fork l m) r).2
  obtain ⟨a,bc,h₂⟩ := (edgeMinimum l (.fork m r)).2
  cases ab with | fork z p q =>
    cases bc with | fork y s t =>
      have le := (edgeMinimum (.fork l m) r).1 (.fork y a s) t
      have ge := (edgeMinimum l (.fork m r)).1 p (.fork z q c)
      rw [joinCost a s t y,h₂] at le
      rw [←joinCost p q c z,h₁] at ge
      omega

inductive Move (t u : XTree X) : Prop where
  | order : OrderChange t.left u.left → OrderChange t.right u.right → Move t u
  | reverseEdge : t.left = u.right → t.right = u.left → Move t u
  | rotate (a b c : Tree X) : t.left = .fork a b → t.right = c →
      u.left = a → u.right = .fork b c → Move t u

theorem moveLength {t u : XTree X} (h : Move t u) (c : X → σ) :
    lengthOn t c = lengthOn u c := by
  unfold lengthOn score rooted
  cases h with
  | order l r =>
    simp only [Tree.map,fitch]; rw [orderSummary l c,orderSummary r c]
  | reverseEdge l r =>
    simp only [Tree.map,fitch,l,r]; rw [combineComm]
  | rotate a b d h₁ h₂ h₃ h₄ =>
    simp only [h₁,h₂,h₃,h₄,Tree.map]
    exact rotateScore _ _ _

abbrev Phylogeny (X : Type) := Quot (@Move X)

noncomputable def lengthOnTree (t : Phylogeny X) (c : X → σ) : Int :=
  Quot.lift (fun v => lengthOn v c) (fun _ _ h => moveLength h c) t

noncomputable def treeGap (t u : Phylogeny X) (a : Used X) :=
  (lengthOnTree u a.c - lengthOnTree t a.c).natAbs

def Maximum (t u : Phylogeny X) (k : Nat) :=
  (∃ a, treeGap t u a = k) ∧ ∀ a, treeGap t u a ≤ k

theorem sharpStateBound (t u : Phylogeny X) :
    ∃ (k : Nat) (a : Used X), Maximum t u k ∧ treeGap t u a = k ∧
      (lengthOnTree t a.c = (a.names.length : Int)-1 ∨
       lengthOnTree u a.c = (a.names.length : Int)-1) ∧ a.names.length ≤ k+1 := by
  induction t using Quot.ind with | _ t =>
    induction u using Quot.ind with | _ u =>
      obtain ⟨a,g,cv,sz⟩ := ParsimonyDistance.sharpStateBound t u
      exact ⟨distance t u,a,distanceSpec t u,g,cv,sz⟩

theorem atDistance (t u : Phylogeny X) (k : Nat) (hk : Maximum t u k) :
    ∃ a : Used X, treeGap t u a = k ∧
      (lengthOnTree t a.c = (a.names.length : Int)-1 ∨
       lengthOnTree u a.c = (a.names.length : Int)-1) ∧ a.names.length ≤ k+1 := by
  obtain ⟨m,a,hm,g,cv,sz⟩ := sharpStateBound t u
  obtain ⟨b,hb⟩ := hk.1
  have lo := hk.2 a
  have hi := hm.2 b
  have eq : m = k := by omega
  exact eq ▸ ⟨a,g,cv,sz⟩

end Unrooted
