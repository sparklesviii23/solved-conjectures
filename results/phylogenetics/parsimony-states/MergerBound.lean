import Std

/- The unmerged alphabet is Sum Bool α. The two Bool states merge to none.
   Every other state keeps its identity as some x. -/
namespace MergerBound

structure Palette (α : Type) where
  a : Bool
  b : Bool
  other : α → Bool

def ni (b : Bool) : Int := if b then 1 else 0

def collision (p : Palette α) : Int := ni (p.a && p.b)

def projects (p : Palette α) : Option α → Bool
  | none => p.a || p.b
  | some x => p.other x

def joinBit (inter x y : Bool) := if inter then x && y else x || y

def joinPalette (inter : Bool) (p q : Palette α) : Palette α :=
  ⟨joinBit inter p.a q.a, joinBit inter p.b q.b,
   fun x => joinBit inter (p.other x) (q.other x)⟩

noncomputable def commonOther (p q : Palette α) : Bool := by
  classical
  exact decide (∃ x, p.other x = true ∧ q.other x = true)

noncomputable def overlaps (p q : Palette α) : Bool :=
  (p.a && q.a) || (p.b && q.b) || commonOther p q

def finished (inter : Bool) (p q : Palette α) : Int :=
  if inter then ni ((p.a || q.a) && (p.b || q.b)) else 0

-- x,y are memberships of the queried unmerged ordinary state, if any.
-- h records whether any ordinary state occurs in both child palettes.
private theorem truthTable : ∀ (a b c d h fused x y : Bool),
    ((x && y) = true → h = true) →
    let inter := (a && c) || (b && d) || h
    let u := joinBit inter a c
    let v := joinBit inter b d
    ni (!inter) + ni (!(if fused then u || v else joinBit inter x y)) +
        ni (a && b) + ni (c && d) ≤
      ni (!(if fused then a || b else x)) + ni (!(if fused then c || d else y)) +
        ni (u && v) + (if inter then ni ((a || c) && (b || d)) else 0) := by
  decide

theorem localStep (p q : Palette α) (z : Option α) :
    let inter := overlaps p q
    let f := joinPalette inter p q
    ni (!inter) + ni (!(projects f z)) + collision p + collision q ≤
      ni (!(projects p z)) + ni (!(projects q z)) + collision f + finished inter p q := by
  cases z with
  | none =>
    exact truthTable p.a p.b q.a q.b (commonOther p q) true false false (by simp)
  | some x =>
    apply truthTable p.a p.b q.a q.b (commonOther p q) false (p.other x) (q.other x)
    intro h
    simp only [Bool.and_eq_true] at h
    classical
    exact decide_eq_true ⟨x,h⟩

inductive Assigned (α : Type) where
  | leaf (state : Sum Bool α)
  | fork (mergedLabel : Option α) (left right : Assigned α)

def project : Sum Bool α → Option α
  | .inl _ => none
  | .inr x => some x

def singleton [DecidableEq α] : Sum Bool α → Palette α
  | .inl false => ⟨true, false, fun _ => false⟩
  | .inl true => ⟨false, true, fun _ => false⟩
  | .inr x => ⟨false, false, fun y => decide (x = y)⟩

structure Entry (α : Type) where
  palette : Palette α
  score : Int
  completed : Int

noncomputable def entry [DecidableEq α] : Assigned α → Entry α
  | .leaf x => ⟨singleton x, 0, 0⟩
  | .fork _ l r =>
    let a := entry l
    let b := entry r
    let i := overlaps a.palette b.palette
    ⟨joinPalette i a.palette b.palette, a.score+b.score+ni (!i),
     a.completed+b.completed+finished i a.palette b.palette⟩

def cost [DecidableEq α] : Assigned α → Option α → Int
  | .leaf x, y => ni (decide (project x ≠ y))
  | .fork z l r, y => cost l z + cost r z + ni (decide (z ≠ y))

private theorem shift [DecidableEq α] (p : Palette α) (z y : Option α) :
    ni (!(projects p y)) ≤ ni (!(projects p z)) + ni (decide (z ≠ y)) := by
  by_cases e : z=y
  · subst y; simp [ni]
  · cases projects p y <;> cases projects p z <;> simp [ni,e]

-- This holds for every assignment of internal merged states.
theorem message [DecidableEq α] (t : Assigned α) (y : Option α) :
    (entry t).score + ni (!(projects (entry t).palette y)) ≤
    cost t y + (entry t).completed + collision (entry t).palette := by
  induction t generalizing y with
  | leaf x =>
    cases x with
    | inl b => cases b <;> cases y <;> simp [entry, singleton, project, cost, projects, ni, collision]
    | inr x =>
      cases y with
      | none => simp [entry, singleton, project, cost, projects, ni, collision]
      | some w =>
        by_cases e : x=w <;> simp [entry, singleton, project, cost, projects, ni, collision,e]
  | fork z l r il ir =>
    have hl := il z
    have hr := ir z
    have h := localStep (entry l).palette (entry r).palette z
    have hs := shift (joinPalette (overlaps (entry l).palette (entry r).palette)
      (entry l).palette (entry r).palette) z y
    dsimp only at h
    simp only [entry, cost]
    omega

def rootLabel : Assigned α → Option α
  | .leaf x => project x
  | .fork z _ _ => z

-- The parent equals the assigned root label, so the extra edge costs zero.
theorem rootBound [DecidableEq α] (t : Assigned α) :
    (entry t).score - cost t (rootLabel t) ≤
      (entry t).completed + collision (entry t).palette := by
  have h := message t (rootLabel t)
  have nonneg (b : Bool) : 0 ≤ ni b := by cases b <;> decide
  have h0 := nonneg (!(projects (entry t).palette (rootLabel t)))
  omega

end MergerBound
