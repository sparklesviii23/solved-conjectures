import BranchWalks

namespace ChordalMaximum.Counterexample
open ChordalMaximum.BranchWalks

-- Chronological numbering: 0=w, 1=u, 2..17=p16,...,p1.
-- From vertex 18 onward the labels agree with counterexample.py.
abbrev V := Fin 8132

def gates (v : Nat) : Nat × Nat :=
  if v ≤ 17 then (0,v-1)
  else if v ≤ 19 then (0,1)
  else if v = 20 then (18,19)
  else if v = 21 then (18,20)
  else if v ≤ 26 then (20,v-1)
  else if v = 27 then (18,21)
  else if v ≤ 31 then (v-7,v-6)
  else if v ≤ 131 then (25,26)
  else (0,1)

def parent (u v : Nat) : Prop :=
  u<v ∧ (u=(gates v).1 ∨ u=(gates v).2 ∨ (v=19 ∧ u=18))

instance (u v : Nat) : Decidable (parent u v) := by unfold parent; infer_instance

def graph (u v : V) : Prop := parent u.val v.val ∨ parent v.val u.val

theorem symmetric {u v} (e : graph u v) : graph v u := e.symm

theorem loopless (v) : ¬graph v v := by
  simp [graph,parent]

private theorem pair_ok (v : Nat) (hv : 2 ≤ v) :
    (gates v).1 < (gates v).2 ∧ (gates v).2 < v ∧ parent (gates v).1 (gates v).2 := by
  by_cases h : v<132
  · have table : ∀ i : Fin 132, 2 ≤ i.val →
        (gates i.val).1 < (gates i.val).2 ∧ (gates i.val).2 < i.val ∧
        parent (gates i.val).1 (gates i.val).2 := by decide
    exact table ⟨v,h⟩ hv
  · have hg : gates v = (0,1) := by
      simp [gates,show ¬v≤17 by omega,show ¬v≤19 by omega,show v≠20 by omega,
        show v≠21 by omega,show ¬v≤26 by omega,show v≠27 by omega,
        show ¬v≤31 by omega,show ¬v≤131 by omega]
    rw [hg]
    exact ⟨by decide,by change 1<v; omega,by decide⟩

private theorem clique {x y v : Nat} (p : parent x v) (q : parent y v) (ne : x≠y) :
    parent x y ∨ parent y x := by
  have big : 2≤v := by have := p.1; have := q.1; omega
  have edge := (pair_ok v big).2.2
  by_cases hv : v=19
  · subst v
    have hx : x=0 ∨ x=1 ∨ x=18 := by simpa [parent,gates] using p.2
    have hy : y=0 ∨ y=1 ∨ y=18 := by simpa [parent,gates] using q.2
    rcases hx with rfl|rfl|rfl <;> rcases hy with rfl|rfl|rfl <;> first | contradiction | decide
  · rcases p.2 with px|px|px <;> rcases q.2 with qy|qy|qy <;> simp_all

theorem isChordal : Chordal graph := by
  refine ⟨Fin.rev,fun _ _ h => Fin.rev_inj.mp h,?_⟩
  intro v x y ne hx hy px py
  have xv : x.val < v.val := Fin.rev_lt_rev.mp hx
  have yv : y.val < v.val := Fin.rev_lt_rev.mp hy
  exact clique (px.resolve_left (fun e => by have := e.1; omega))
    (py.resolve_left (fun e => by have := e.1; omega)) (fun h => ne (Fin.ext h))

private theorem earlier (v z : V) (hv : 2 ≤ v.val) :
    ∃ x : V, x.val<v.val ∧ x≠z ∧ graph x v := by
  obtain ⟨h,hv',_⟩ := pair_ok v.val hv
  let a : V := ⟨(gates v.val).1,by have := v.isLt; omega⟩
  let b : V := ⟨(gates v.val).2,by have := v.isLt; omega⟩
  by_cases hz : a=z
  · refine ⟨b,hv',?_,Or.inl ⟨hv',Or.inr (Or.inl rfl)⟩⟩
    intro he
    have eq := congrArg Fin.val (hz.trans he.symm)
    change (gates v.val).1=(gates v.val).2 at eq
    omega
  · have lt : a.val < v.val := Nat.lt_trans h hv'
    exact ⟨a,lt,hz,Or.inl ⟨lt,Or.inl rfl⟩⟩

private abbrev deleted (z : V) (x y : V) := x≠z ∧ y≠z ∧ graph x y

private theorem connect (z x y : V) (hx : x≠z) (hy : y≠z) :
    ∃ k, Steps (deleted z) x y k := by
  by_cases hxy : x=y
  · subst y
    exact ⟨0,.nil⟩
  by_cases bx : 2≤x.val
  · obtain ⟨v,lt,hv,e⟩ := earlier x z bx
    obtain ⟨k,path⟩ := connect z v y hv hy
    have step : Steps (deleted z) x v 1 := Steps.nil.snoc ⟨hx,hv,symmetric e⟩
    exact ⟨_,step.concat path⟩
  by_cases by' : 2≤y.val
  · obtain ⟨v,lt,hv,e⟩ := earlier y z by'
    obtain ⟨k,path⟩ := connect z x v hx hv
    exact ⟨_,path.snoc ⟨hv,hy,e⟩⟩
  have neq : x.val≠y.val := fun h => hxy (Fin.ext h)
  have cases' : (x.val=0 ∧ y.val=1) ∨ (x.val=1 ∧ y.val=0) := by omega
  have edge : graph x y := by rcases cases' with h|h <;> simp [graph,parent,gates,h.1,h.2]
  exact ⟨1,Steps.nil.snoc ⟨hx,hy,edge⟩⟩
termination_by x.val + y.val
decreasing_by all_goals omega

theorem isTwoConnected : TwoConnected graph := by
  refine ⟨by decide,?_⟩
  intro z x y hx hy
  obtain ⟨k,p⟩ := connect z x y hx hy
  exact ⟨k,walk_iff_steps.mpr p⟩

-- Numerical conclusion from the two score bounds certified by enumeration.
theorem strictSeparation {w : Nat}
    (bound : w ≤ 19*8000*7999 + 8000*6586 + 35*132*131 ∨
             w ≤ 18*8000*7999 + 2*132*8000*35 + 35*132*131) :
    w < 19*8000*7999 + 8000*6663 + 134885 := by omega

end ChordalMaximum.Counterexample
