import ExactScore

namespace FitchRecords
open ExactScore MergerBound

abbrev Bag (σ : Type) := σ → Prop
def cup (a b : Bag σ) : Bag σ := fun x => a x ∨ b x
def cap (a b : Bag σ) : Bag σ := fun x => a x ∧ b x
def meet (a b : Bag σ) := ∃ x, a x ∧ b x

noncomputable def completed : Tree σ → List (Bag σ)
  | .leaf _ => []
  | .fork l r => by
    classical
    let a := (fitch l).active
    let b := (fitch r).active
    exact completed l ++ completed r ++ (if meet a b then [cup a b] else [])

noncomputable def records (t : Tree σ) := (fitch t).active :: completed t

def total (w : β → Int) : List β → Int
  | [] => 0
  | x::xs => w x + total w xs

theorem total_append (w : β → Int) (xs ys : List β) :
    total w (xs ++ ys) = total w xs + total w ys := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp [total,ih,Int.add_assoc]

noncomputable def size (xs : List σ) (a : Bag σ) := total (fun x => bit (a x)) xs
noncomputable def rank (xs : List σ) (a : Bag σ) := size xs a - 1

private theorem sizes (xs : List σ) (a b : Bag σ) :
    size xs (cup a b) + size xs (cap a b) = size xs a + size xs b := by
  induction xs with
  | nil => simp [size,total]
  | cons x xs ih =>
    simp only [size,total] at *
    by_cases ha : a x <;> by_cases hb : b x <;>
      simp only [cup,cap] at * <;>
      simp [bit,ha,hb] at * <;> omega

private theorem empty_cap (xs : List σ) (a b : Bag σ) (h : ¬meet a b) :
    size xs (cap a b) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have hn : ¬cap a b x := fun hx => h ⟨x,hx⟩
    change bit (cap a b x) + size xs (cap a b) = 0
    simp [bit,hn,ih]

private theorem singleton_size (xs : List σ) (x : σ) (nd : xs.Nodup) :
    size xs (fun y => x=y) = bit (x ∈ xs) := by
  classical
  induction xs with
  | nil => simp [size,total,bit]
  | cons z zs ih =>
    obtain ⟨hz,ht⟩ := List.nodup_cons.mp nd
    change bit (x=z) + size zs (fun y => x=y) = _
    rw [ih ht]
    by_cases e : x=z
    · subst x; simp [bit,hz]
    · simp [bit,e]

theorem rankTotal (t : Tree σ) (xs : List σ) (nd : xs.Nodup) (covers : ∀ x, x ∈ xs) :
    total (rank xs) (records t) = (fitch t).score := by
  classical
  induction t with
  | leaf x =>
    change (size xs (fun y => x=y) - 1) + 0 = 0
    rw [singleton_size xs x nd]; simp [bit,covers]
  | fork l r il ir =>
    let a := (fitch l).active
    let b := (fitch r).active
    have hs := sizes xs a b
    simp only [records,total] at il ir
    change rank xs (combine (fitch l) (fitch r)).active +
      total (rank xs) (completed l ++ completed r ++ (if meet a b then [cup a b] else [])) =
      (combine (fitch l) (fitch r)).score
    rw [total_append,total_append]
    by_cases h : meet a b
    · have act : (combine (fitch l) (fitch r)).active = cap a b := by
        funext x; change (if meet a b then _ else _) = _; simp [h,cap]; rfl
      rw [act]; simp only [h, ↓reduceIte]
      change _ = _ + _ + bit (¬meet a b)
      simp only [total,rank] at *
      change size xs a - 1 + _ = _ at il
      change size xs b - 1 + _ = _ at ir
      simp [bit,h]; omega
    · have act : (combine (fitch l) (fitch r)).active = cup a b := by
        funext x; change (if meet a b then _ else _) = _; simp [h,cup]; rfl
      rw [act]; simp only [h, ↓reduceIte]
      change _ = _ + _ + bit (¬meet a b)
      have hz := empty_cap xs a b h
      simp only [total,rank] at *
      change size xs a - 1 + _ = _ at il
      change size xs b - 1 + _ = _ at ir
      simp [bit,h]; omega



noncomputable def hit (u v : σ) (s : Bag σ) := bit (s u ∧ s v)

-- Identify the ordinary Fitch sets with the specialized palettes used by rootBound.
private theorem raw_dummy (t : Tree (Sum Bool α)) : raw (dummy t) = t := by
  induction t with
  | leaf => rfl
  | fork l r il ir => simp [raw,dummy,il,ir]

private theorem active_dummy [DecidableEq α] (t : Tree (Sum Bool α)) :
    (fitch t).active = belongs (entry (dummy t)).palette := by
  have h := congrArg Summary.active (entry_agrees (dummy t))
  simpa only [raw_dummy] using h

private theorem meets_dummy [DecidableEq α] (l r : Tree (Sum Bool α)) :
    meet (fitch l).active (fitch r).active ↔
    overlaps (entry (dummy l)).palette (entry (dummy r)).palette = true := by
  classical
  rw [active_dummy l,active_dummy r]
  simp only [meet,overlaps,Bool.or_eq_true,Bool.and_eq_true,commonOther,decide_eq_true_eq]
  constructor
  · rintro ⟨(b|x),h⟩
    · cases b
      · exact Or.inl (Or.inl h)
      · exact Or.inl (Or.inr h)
    · exact Or.inr ⟨x,h⟩
  · rintro ((h|h)|⟨x,h⟩)
    · exact ⟨.inl false,h⟩
    · exact ⟨.inl true,h⟩
    · exact ⟨.inr x,h⟩

private theorem closedHits [DecidableEq α] (t : Tree (Sum Bool α)) :
    total (hit (.inl false) (.inl true)) (completed t) = (entry (dummy t)).completed := by
  classical
  induction t with
  | leaf => rfl
  | fork l r il ir =>
    simp only [completed,total_append,dummy,entry]
    rw [il,ir]
    have h := meets_dummy l r
    by_cases hm : meet (fitch l).active (fitch r).active
    · simp only [hm, ↓reduceIte]
      simp [finished,h.mp hm,total,hit,cup,active_dummy,belongs,bit,ni,
        Bool.and_eq_true,Bool.or_eq_true] <;> rfl
    · have hf := Bool.eq_false_iff.mpr (mt h.mpr hm)
      simp [hm,finished,hf,total]

theorem recordBudget [DecidableEq α] (t : Tree (Sum Bool α)) :
    total (hit (.inl false) (.inl true)) (records t) =
    (entry (dummy t)).completed + collision (entry (dummy t)).palette := by
  simp [records,total,closedHits,hit,active_dummy,belongs,bit,ni,collision,
    Bool.and_eq_true,Int.add_comm]
  by_cases h : (entry (dummy t)).palette.a = true ∧ (entry (dummy t)).palette.b = true <;> simp [h]

theorem pairDrop [DecidableEq α] (t : Tree (Sum Bool α)) :
    (fitch t).score - (fitch (t.map project)).score ≤
      total (hit (.inl false) (.inl true)) (records t) := by
  rw [recordBudget]
  exact mergerScoreDrop t

def image (f : σ → τ) (a : Bag σ) : Bag τ := fun y => ∃ x, a x ∧ f x = y

private theorem image_meet (f : σ → τ) (inj : ∀ {x y}, f x = f y → x = y) (a b : Bag σ) :
    meet (image f a) (image f b) ↔ meet a b := by
  constructor
  · rintro ⟨_,⟨x,ax,rfl⟩,y,by',eq⟩
    exact ⟨x,ax,inj eq ▸ by'⟩
  · rintro ⟨x,ax,bx⟩
    exact ⟨f x,⟨x,ax,rfl⟩,x,bx,rfl⟩

private theorem image_cup (f : σ → τ) (a b : Bag σ) :
    cup (image f a) (image f b) = image f (cup a b) := by
  funext y; apply propext
  constructor
  · rintro (⟨x,ax,eq⟩|⟨x,bx,eq⟩)
    · exact ⟨x,Or.inl ax,eq⟩
    · exact ⟨x,Or.inr bx,eq⟩
  · rintro ⟨x,(ax|bx),eq⟩
    · exact Or.inl ⟨x,ax,eq⟩
    · exact Or.inr ⟨x,bx,eq⟩

theorem mapSummary (f : σ → τ) (inj : ∀ {x y}, f x = f y → x = y) (t : Tree σ) :
    fitch (t.map f) = ⟨image f (fitch t).active,(fitch t).score⟩ := by
  classical
  induction t with
  | leaf x =>
    simp only [Tree.map,fitch,Summary.mk.injEq,and_true]
    funext y; simp [image]
  | fork l r il ir =>
    simp only [Tree.map,fitch,il,ir,combine,Summary.mk.injEq]
    let a := (fitch l).active
    let b := (fitch r).active
    change ((fun x => if meet (image f a) (image f b) then cap (image f a) (image f b) x
      else cup (image f a) (image f b) x) =
      image f (fun x => if meet a b then cap a b x else cup a b x)) ∧
      _ + bit (¬meet (image f a) (image f b)) = _ + bit (¬meet a b)
    simp only [image_meet f inj]
    by_cases h : meet a b
    · simp only [h, ↓reduceIte, and_true]
      funext y; apply propext
      constructor
      · rintro ⟨⟨x,ax,rfl⟩,z,bz,eq⟩
        exact ⟨x,⟨ax,inj eq ▸ bz⟩,rfl⟩
      · rintro ⟨x,⟨ax,bx⟩,rfl⟩
        exact ⟨⟨x,ax,rfl⟩,x,bx,rfl⟩
    · simp only [h, ↓reduceIte, and_true]; exact image_cup f a b

private theorem mapCompleted (f : σ → τ) (inj : ∀ {x y}, f x = f y → x = y) (t : Tree σ) :
    completed (t.map f) = (completed t).map (image f) := by
  classical
  induction t with
  | leaf => rfl
  | fork l r il ir =>
    simp only [Tree.map,completed,mapSummary f inj,il,ir,List.map_append,image_meet f inj,image_cup]
    split <;> rfl

def encode [DecidableEq σ] (u v x : σ) : Sum Bool σ :=
  if x=u then .inl false else if x=v then .inl true else .inr x

private theorem encode_inj [DecidableEq σ] (u v : σ) {x y : σ} :
    encode u v x = encode u v y → x=y := by
  have inverse (x : σ) : Sum.elim (fun b => if b then v else u) id (encode u v x) = x := by
    unfold encode
    split <;> rename_i h
    · exact h.symm
    · split
      · rename_i hv; exact hv.symm
      · rfl
  intro eq
  rw [← inverse x,eq,inverse]

theorem mapMap (t : Tree σ) (f : σ → τ) (g : τ → υ) :
    (t.map f).map g = t.map (g ∘ f) := by
  induction t <;> simp_all [Tree.map]

theorem arbitraryPair [DecidableEq σ] (t : Tree σ) (u v : σ) (ne : u ≠ v) :
    (fitch t).score - (fitch (t.map (project ∘ encode u v))).score ≤
      total (hit u v) (records t) := by
  let f := encode u v
  have inj : ∀ {x y}, f x = f y → x=y := fun eq => encode_inj u v eq
  have h := pairDrop (t.map f)
  rw [mapMap,mapSummary f inj] at h
  have budget : ∀ (xs : List (Bag σ)),
      total (hit (.inl false) (.inl true)) (xs.map (image f)) = total (hit u v) xs := by
    intro xs
    have left : f u = .inl false := by simp [f,encode]
    have right : f v = .inl true := by simp [f,encode,Ne.symm ne]
    have mem (a : Bag σ) (x : σ) : image f a (f x) ↔ a x := by
      constructor
      · rintro ⟨z,az,eq⟩; exact inj eq ▸ az
      · intro ax; exact ⟨x,ax,rfl⟩
    induction xs with
    | nil => rfl
    | cons a xs ih =>
      simp only [List.map_cons,total]
      rw [ih]
      simp only [hit,←left,←right,mem]
  have recEq : records (t.map f) = (records t).map (image f) := by
    simp only [records,mapSummary f inj,mapCompleted f inj,List.map_cons]
  rw [recEq,budget] at h
  exact h


-- Build a tree on states from one vertex by attaching fresh vertices.
inductive StateTree (σ : Type) : List σ → List (σ × σ) → Prop where
  | root (x : σ) : StateTree σ [x] []
  | attach {vs es} (old : StateTree σ vs es) (p c : σ) (parent : p ∈ vs)
      (fresh : c ∉ vs) : StateTree σ (c::vs) ((c,p)::es)

private theorem stateNodup (h : StateTree σ vs es) : vs.Nodup := by
  induction h with
  | root => simp
  | attach _ _ _ _ fresh ih => exact List.nodup_cons.mpr ⟨fresh,ih⟩

private theorem edgeCapacity (h : StateTree σ vs es) (s : Bag σ) :
    total (fun e => hit e.1 e.2 s) es + bit (∃ x ∈ vs, s x) ≤ size vs s := by
  classical
  induction h with
  | root x => simp [total,size,bit]
  | @attach vs es old p c hp _ ih =>
    change hit c p s + total _ _ + bit (∃ x ∈ c :: _, s x) ≤ bit (s c) + size _ s
    have ex : (∃ x ∈ c :: vs, s x) ↔ s c ∨ ∃ x ∈ vs, s x := by
      simp only [List.mem_cons]
      constructor
      · rintro ⟨x,(rfl|hx),hs⟩
        · exact Or.inl hs
        · exact Or.inr ⟨x,hx,hs⟩
      · rintro (hc|⟨x,hx,hs⟩)
        · exact ⟨c,Or.inl rfl,hc⟩
        · exact ⟨x,Or.inr hx,hs⟩
    have implies : s p → ∃ x ∈ vs, s x := fun sp => ⟨p,hp,sp⟩
    rw [ex]
    by_cases hc : s c <;> by_cases sp : s p <;> by_cases he : ∃ x ∈ vs, s x <;>
      simp [hit,bit,hc,sp,he] at * <;> omega

private theorem completed_nonempty (t : Tree σ) : ∀ s ∈ completed t, ∃ x, s x := by
  classical
  induction t with
  | leaf => simp [completed]
  | fork l r il ir =>
    intro s hs
    simp only [completed,List.mem_append] at hs
    rcases hs with ((h|h)|h)
    · exact il s h
    · exact ir s h
    · split at h
      · simp only [List.mem_singleton] at h
        subst s
        obtain ⟨x,hx⟩ := active_exists l
        exact ⟨x,Or.inl hx⟩
      · simp at h

private theorem total_mono (xs : List β) (f g : β → Int) (h : ∀ x ∈ xs, f x ≤ g x) :
    total f xs ≤ total g xs := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have h1 := h x (by simp)
    have h2 := ih (fun y hy => h y (by simp [hy]))
    simp only [total]; omega

private theorem swap (xs : List β) (ys : List γ) (f : β → γ → Int) :
    total (fun x => total (f x) ys) xs = total (fun y => total (fun x => f x y) xs) ys := by
  have zero : total (fun _ : γ => (0:Int)) ys = 0 := by
    induction ys with
    | nil => rfl
    | cons y ys ih => simp [total,ih]
  have add (a b : γ → Int) : total a ys + total b ys = total (fun y => a y + b y) ys := by
    clear zero
    induction ys with
    | nil => rfl
    | cons y ys ih => simp only [total]; omega
  induction xs with
  | nil => exact zero.symm
  | cons x xs ih =>
    change total (f x) ys + _ = _
    rw [ih]
    exact add _ _

noncomputable def drop [DecidableEq σ] (t : Tree σ) (e : σ × σ) :=
  (fitch t).score - (fitch (t.map (project ∘ encode e.1 e.2))).score

theorem distinctEnds (h : StateTree σ vs es) : ∀ e ∈ es, e.1 ≠ e.2 := by
    induction h with
    | root => simp
    | attach old p c hp fresh ih =>
      intro e he
      rcases List.mem_cons.mp he with rfl|he
      · exact fun (eq : c=p) => fresh (eq.symm ▸ hp)
      · exact ih e he

private theorem recordCapacity (t : Tree σ) (h : StateTree σ vs es) (covers : ∀ x, x ∈ vs)
    (s : Bag σ) (hs : s ∈ records t) : total (fun e => hit e.1 e.2 s) es ≤ rank vs s := by
  classical
  have witness : ∃ x, s x := by
    rcases List.mem_cons.mp hs with rfl|hm
    · exact active_exists t
    · exact completed_nonempty t s hm
  obtain ⟨x,hx⟩ := witness
  have ex : ∃ x ∈ vs, s x := ⟨x,covers x,hx⟩
  have le := edgeCapacity h s
  simp [bit,ex] at le
  unfold rank; omega

theorem treeDrop [DecidableEq σ] (t : Tree σ) (h : StateTree σ vs es) (covers : ∀ x, x ∈ vs) :
    total (drop t) es ≤ (fitch t).score := by
  classical
  calc
    _ ≤ total (fun e => total (hit e.1 e.2) (records t)) es :=
      total_mono _ _ _ (fun e he => arbitraryPair t e.1 e.2 (distinctEnds h e he))
    _ = _ := swap es (records t) (fun e s => hit e.1 e.2 s)
    _ ≤ total (rank vs) (records t) := by
      apply total_mono
      intro s hs
      exact recordCapacity t h covers s hs
    _ = _ := rankTotal t vs (stateNodup h) covers

theorem smallDrop [DecidableEq σ] (t : Tree σ) (h : StateTree σ vs es)
    (covers : ∀ x, x ∈ vs) (margin : (fitch t).score < 2 * (es.length : Int)) :
    ∃ e ∈ es, drop t e ≤ 1 := by
  classical
  apply Classical.byContradiction
  intro hn
  have bad (e) (he : e ∈ es) : 1 < drop t e := by
    have neg : ¬drop t e ≤ 1 := fun le => hn ⟨e,he,le⟩
    omega
  have sumFloor (xs : List (σ × σ)) (hb : ∀ e ∈ xs, 1 < drop t e) :
      2 * (xs.length : Int) ≤ total (drop t) xs := by
    induction xs with
    | nil => simp [total]
    | cons e xs ih =>
      have he := hb e (by simp)
      have ht := ih (fun x hx => hb x (by simp [hx]))
      simp only [List.length_cons,Int.natCast_succ,total]
      omega
  have lo := sumFloor es bad
  have hi := treeDrop t h covers
  omega

private theorem tightTerms (xs : List α) (f g : α → Int) (le : ∀ x ∈ xs, f x ≤ g x)
    (eq : total f xs = total g xs) : ∀ x ∈ xs, f x = g x := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have head := le a (by simp)
    have tail (x) (hx : x ∈ xs) := le x (List.mem_cons_of_mem a hx)
    have sumLe := total_mono xs f g tail
    simp only [total] at eq
    intro x hx
    rcases List.mem_cons.mp hx with rfl|mem
    · omega
    · exact ih tail (by omega) x mem

-- At the strict-average boundary, an obstruction to every merger forces
-- equality in both the pair budgets and the induced-edge bounds.
theorem mergerEquality [DecidableEq σ] (t : Tree σ) (h : StateTree σ vs es)
    (covers : ∀ x, x ∈ vs) (boundary : (fitch t).score = 2 * (es.length : Int))
    (blocked : ∀ e ∈ es, 2 ≤ drop t e) :
    (∀ e ∈ es, drop t e = 2 ∧ total (hit e.1 e.2) (records t) = 2) ∧
    ∀ s ∈ records t, total (fun e => hit e.1 e.2 s) es = rank vs s := by
  let budget (e : σ × σ) := total (hit e.1 e.2) (records t)
  let induced (s : Bag σ) := total (fun e => hit e.1 e.2 s) es
  have two (xs : List (σ × σ)) : total (fun _ => (2:Int)) xs = 2 * (xs.length : Int) := by
    induction xs with
    | nil => rfl
    | cons _ _ ih => simp only [total,List.length_cons,Int.natCast_succ]; omega
  have pairLe (e) (he : e ∈ es) : drop t e ≤ budget e :=
    arbitraryPair t e.1 e.2 (distinctEnds h e he)
  have a := total_mono es _ _ blocked
  have b := total_mono es _ _ pairLe
  have c : total budget es = total induced (records t) :=
    swap es (records t) (fun e s => hit e.1 e.2 s)
  have recLe := recordCapacity t h covers
  have d := total_mono (records t) _ _ recLe
  have r := rankTotal t vs (stateNodup h) covers
  change total induced (records t) ≤ _ at d
  have base := two es
  have drops := tightTerms es _ _ blocked (by omega)
  have budgets := tightTerms es _ _ pairLe (by omega)
  exact ⟨fun e he => ⟨(drops e he).symm,(budgets e he).symm.trans (drops e he).symm⟩,
    tightTerms (records t) induced _ recLe (by omega)⟩

end FitchRecords
