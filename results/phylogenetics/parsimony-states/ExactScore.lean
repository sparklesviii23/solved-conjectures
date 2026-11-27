import MergerBound

namespace ExactScore
open MergerBound

inductive Tree (σ : Type) where
  | leaf (x : σ)
  | fork (l r : Tree σ)

def Tree.map (f : σ → τ) : Tree σ → Tree τ
  | .leaf x => .leaf (f x)
  | .fork l r => .fork (l.map f) (r.map f)

structure Summary (σ : Type) where
  active : σ → Prop
  score : Int

noncomputable def bit (p : Prop) : Int := by classical exact if p then 1 else 0

noncomputable def combine (l r : Summary σ) : Summary σ := by
  classical
  let i := ∃ x, l.active x ∧ r.active x
  exact ⟨fun x => if i then l.active x ∧ r.active x else l.active x ∨ r.active x,
    l.score + r.score + bit (¬i)⟩

noncomputable def fitch : Tree σ → Summary σ
  | .leaf x => ⟨fun z => x=z, 0⟩
  | .fork l r => combine (fitch l) (fitch r)

theorem active_exists (t : Tree σ) : ∃ x, (fitch t).active x := by
  induction t with
  | leaf x => exact ⟨x,rfl⟩
  | fork l r ih _ =>
    classical
    by_cases h : ∃ x, (fitch l).active x ∧ (fitch r).active x
    · obtain ⟨x,hx⟩ := h
      exact ⟨x, by simp [fitch,combine,show ∃ x, (fitch l).active x ∧ (fitch r).active x from ⟨x,hx⟩,hx]⟩
    · obtain ⟨x,hx⟩ := ih
      exact ⟨x, by simp [fitch,combine,h,hx]⟩

-- A labeling of every fork, with the leaf states fixed by the indexed tree.
inductive Extension {σ : Type} : Tree σ → Type where
  | leaf (x : σ) : Extension (.leaf x)
  | fork {l r : Tree σ} (z : σ) (left : Extension l) (right : Extension r) :
      Extension (.fork l r)

def label {t : Tree σ} : Extension t → σ
  | .leaf x => x
  | .fork z _ _ => z

noncomputable def costAt {t : Tree σ} : Extension t → σ → Int
  | .leaf x, y => bit (x ≠ y)
  | .fork z l r, y => costAt l z + costAt r z + bit (z ≠ y)

noncomputable def msg (t : Tree σ) (y : σ) := (fitch t).score + bit (¬(fitch t).active y)

private theorem localMin (a b : Summary σ) (ha : ∃ x, a.active x) (y : σ) :
    let q := combine a b
    let value := fun z => bit (¬a.active z) + bit (¬b.active z) + bit (z ≠ y)
    (∀ z, bit (¬∃ x, a.active x ∧ b.active x) + bit (¬q.active y) ≤ value z) ∧
    (∃ z, bit (¬∃ x, a.active x ∧ b.active x) + bit (¬q.active y) = value z) := by
  classical
  dsimp only
  by_cases i : ∃ x, a.active x ∧ b.active x
  · obtain ⟨w,aw,bw⟩ := i
    have i : ∃ x, a.active x ∧ b.active x := ⟨w,aw,bw⟩
    constructor
    · intro z
      by_cases e : z=y
      · subst z; by_cases ay : a.active y <;> by_cases bY : b.active y <;> simp [combine,bit,i,ay,bY]
      · by_cases ay : a.active y <;> by_cases bY : b.active y <;>
          by_cases az : a.active z <;> by_cases bz : b.active z <;> simp [combine,bit,i,e,ay,bY,az,bz]
    · by_cases h : a.active y ∧ b.active y
      · exact ⟨y,by simp [combine,bit,i,h.1,h.2]⟩
      · have e : w≠y := fun e => h (e ▸ And.intro aw bw)
        exact ⟨w,by simp [combine,bit,i,h,aw,bw,e]⟩
  · have dis (z : σ) : ¬(a.active z ∧ b.active z) := fun h => i ⟨z,h⟩
    constructor
    · intro z
      have d := dis z
      by_cases e : z=y
      · subst z; by_cases ay : a.active y <;> by_cases bY : b.active y <;> simp_all [combine,bit]
      · by_cases ay : a.active y <;> by_cases bY : b.active y <;>
          by_cases az : a.active z <;> by_cases bz : b.active z <;> simp_all [combine,bit]
    · by_cases ay : a.active y
      · have by' : ¬b.active y := fun h => dis y ⟨ay,h⟩
        exact ⟨y,by simp [combine,bit,i,ay,by']⟩
      · by_cases by' : b.active y
        · exact ⟨y,by simp [combine,bit,i,ay,by']⟩
        · obtain ⟨w,aw⟩ := ha
          have e : w≠y := fun e => ay (e ▸ aw)
          have bw : ¬ b.active w := fun h => dis w ⟨aw,h⟩
          exact ⟨w,by simp [combine,bit,i,ay,by',aw,bw,e]⟩

theorem exactMessage (t : Tree σ) (y : σ) :
    (∀ e : Extension t, msg t y ≤ costAt e y) ∧
    (∃ e : Extension t, msg t y = costAt e y) := by
  induction t generalizing y with
  | leaf x =>
    constructor
    · intro e; cases e; simp [msg, fitch, costAt]
    · exact ⟨.leaf x,by simp [msg,fitch,costAt]⟩
  | fork l r il ir =>
    obtain ⟨lb,wit⟩ := localMin (fitch l) (fitch r) (active_exists l) y
    constructor
    · intro e; cases e with
      | fork z le re =>
        have h := lb z
        have hl := (il z).1 le
        have hr := (ir z).1 re
        unfold msg at *
        simp only [fitch,combine,costAt] at *
        omega
    · obtain ⟨z,h⟩ := wit
      obtain ⟨le,hl⟩ := (il z).2
      obtain ⟨re,hr⟩ := (ir z).2
      refine ⟨.fork z le re, ?_⟩
      unfold msg at *
      simp only [fitch,combine,costAt] at *
      omega

theorem exactScore (t : Tree σ) :
    (∀ e : Extension t, (fitch t).score ≤ costAt e (label e)) ∧
    (∃ e : Extension t, (fitch t).score = costAt e (label e)) := by
  classical
  have lb (e : Extension t) := (exactMessage t (label e)).1 e
  have lower (e : Extension t) : (fitch t).score ≤ costAt e (label e) := by
    have h := lb e
    unfold msg bit at h
    split at h <;> omega
  refine ⟨lower, ?_⟩
  obtain ⟨y,hy⟩ := active_exists t
  obtain ⟨e,h⟩ := (exactMessage t y).2
  have le : costAt e (label e) ≤ costAt e y := by
    cases e <;> simp [costAt,label,bit] <;> split <;> omega
  simp [msg,hy,bit] at h
  exact ⟨e,by have := lower e; omega⟩

def raw : Assigned α → Tree (Sum Bool α)
  | .leaf x => .leaf x
  | .fork _ l r => .fork (raw l) (raw r)

def belongs (p : Palette α) : Sum Bool α → Prop
  | .inl false => p.a = true
  | .inl true => p.b = true
  | .inr x => p.other x = true

private theorem overlap_iff (p q : Palette α) :
    overlaps p q = true ↔ ∃ x, belongs p x ∧ belongs q x := by
  classical
  simp only [overlaps, Bool.or_eq_true, Bool.and_eq_true, commonOther, decide_eq_true_eq]
  constructor
  · rintro ((h|h)|⟨x,h⟩)
    · exact ⟨.inl false,h⟩
    · exact ⟨.inl true,h⟩
    · exact ⟨.inr x,h⟩
  · rintro ⟨(b|x),h⟩
    · cases b
      · exact Or.inl (Or.inl h)
      · exact Or.inl (Or.inr h)
    · exact Or.inr ⟨x,h⟩

private theorem join_mem (p q : Palette α) (i : Bool) (x : Sum Bool α) :
    belongs (joinPalette i p q) x ↔
    (if i then belongs p x ∧ belongs q x else belongs p x ∨ belongs q x) := by
  cases x with
  | inl b => cases b <;> cases i <;> simp [belongs, joinPalette,joinBit]
  | inr x => cases i <;> simp [belongs,joinPalette,joinBit]

theorem entry_agrees [DecidableEq α] (t : Assigned α) :
    fitch (raw t) = ⟨belongs (entry t).palette,(entry t).score⟩ := by
  classical
  induction t with
  | leaf x =>
    simp only [raw, fitch, entry, Summary.mk.injEq, and_true]
    funext y
    cases x with
    | inl b => cases b <;> cases y with
      | inl c => cases c <;> simp [MergerBound.singleton,belongs]
      | inr a => simp [MergerBound.singleton,belongs]
    | inr a => cases y with
      | inl c => cases c <;> simp [MergerBound.singleton,belongs]
      | inr b => simp [MergerBound.singleton,belongs]
  | fork z l r il ir =>
    simp only [raw,fitch,il,ir,entry,combine,Summary.mk.injEq]
    let p := (entry l).palette
    let q := (entry r).palette
    change (_ = belongs (joinPalette (overlaps p q) p q)) ∧ _
    have iff := overlap_iff p q
    constructor
    · funext x
      apply propext
      rw [join_mem]
      change (if ∃ w, belongs p w ∧ belongs q w then _ else _) ↔ _
      by_cases h : overlaps p q = true
      · simp [h,iff.mp h]; rfl
      · have hn := mt iff.mpr h
        simp [h,hn]; rfl
    · change _ + bit (¬∃ w, belongs p w ∧ belongs q w) = _ + ni (!(overlaps p q))
      by_cases h : overlaps p q = true
      · simp [bit,ni,h,iff.mp h]
      · have hn := mt iff.mpr h
        simp [bit,ni,h,hn]

-- Decorate a copy of the original tree with any proposed merged extension.
def decorate (t : Tree (Sum Bool α)) (e : Extension (t.map project)) : Assigned α :=
  match t with
  | .leaf x => .leaf x
  | .fork l r => match e with
    | .fork z a b => .fork z (decorate l a) (decorate r b)

theorem raw_decorate (t : Tree (Sum Bool α)) (e : Extension (t.map project)) :
    raw (decorate t e) = t := by
  induction t with
  | leaf x => rfl
  | fork l r il ir => cases e; simp [decorate,raw,il,ir]

theorem cost_decorate [DecidableEq α] (t : Tree (Sum Bool α))
    (e : Extension (t.map project)) (y : Option α) :
    cost (decorate t e) y = costAt e y := by
  induction t generalizing y with
  | leaf x => cases e; simp [decorate,cost,costAt,bit,ni]
  | fork l r il ir => cases e; simp [decorate,cost,costAt,il,ir,bit,ni]

theorem label_decorate (t : Tree (Sum Bool α)) (e : Extension (t.map project)) :
    rootLabel (decorate t e) = label e := by
  cases t <;> cases e <;> rfl

-- Compute the collision budget from a fixed dummy labeling of the original tree.
def dummy : Tree (Sum Bool α) → Assigned α
  | .leaf x => .leaf x
  | .fork l r => .fork none (dummy l) (dummy r)

theorem entry_decorate [DecidableEq α] (t : Tree (Sum Bool α)) (e : Extension (t.map project)) :
    entry (decorate t e) = entry (dummy t) := by
  induction t with
  | leaf x => rfl
  | fork l r il ir => cases e; simp [decorate,dummy,entry,il,ir]

theorem mergerScoreDrop [DecidableEq α] (t : Tree (Sum Bool α)) :
    (fitch t).score - (fitch (t.map project)).score ≤
      (entry (dummy t)).completed + collision (entry (dummy t)).palette := by
  obtain ⟨e,he⟩ := (exactScore (t.map project)).2
  have h := rootBound (decorate t e)
  have hs := congrArg Summary.score (entry_agrees (decorate t e))
  rw [raw_decorate] at hs
  change (fitch t).score = (entry (decorate t e)).score at hs
  rw [← hs, label_decorate, cost_decorate, ← he, entry_decorate] at h
  exact h

end ExactScore
