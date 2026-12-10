import Std

/-! Erdős–Fajtlowicz: formal reduction to the Ramsey seed and the
finite extension-host input. Neither input is declared as an axiom. -/
namespace ErdosFajtlowicz

def Injective {α β : Type} (f : α → β) : Prop :=
  ∀ ⦃x y⦄, f x = f y → x = y

structure Graph (V : Type) where
  adj : V → V → Prop
  symm : ∀ {x y}, adj x y → adj y x
  loopless : ∀ x, ¬ adj x x
  triangleFree : ∀ {x y z}, adj x y → adj x z → ¬ adj y z

def Independent {V : Type} (G : Graph V) (P : V → Prop) : Prop :=
  ∀ ⦃x y⦄, P x → P y → ¬ G.adj x y

def Common {V : Type} (G : Graph V) (r : Nat) : Prop :=
  ∀ l : List V, l.length ≤ r → Independent G (fun x => x ∈ l) →
    ∃ z, ∀ x ∈ l, G.adj z x

def DegreeAtMost {V : Type} (G : Graph V) (b : Nat) : Prop :=
  ∀ z, ∃ f : {x // G.adj z x} → Fin b, Injective f

def SmallIndependent {m : Nat} (F : Graph (Fin m)) (a : Nat) : Prop :=
  ∀ P : Fin m → Prop, Independent F P →
    ∃ f : {x // P x} → Fin a, Injective f

def pullback {V W : Type} (G : Graph W) (p : V → W) : Graph V where
  adj x y := G.adj (p x) (p y)
  symm := G.symm
  loopless x := G.loopless (p x)
  triangleFree := G.triangleFree

theorem common_pullback {V W : Type} (G : Graph W) (p : V → W)
    (onto : ∀ y, ∃ x, p x = y) {r : Nat} (h : Common G r) :
    Common (pullback G p) r := by
  intro l hl hi
  have hp : Independent G (fun y => y ∈ l.map p) := by
    intro x y hx hy
    obtain ⟨x', hx', rfl⟩ := List.mem_map.mp hx
    obtain ⟨y', hy', rfl⟩ := List.mem_map.mp hy
    exact hi hx' hy'
  obtain ⟨z, hz⟩ := h (l.map p) (by simpa using hl) hp
  obtain ⟨v, hv⟩ := onto z
  exact ⟨v, fun x hx => by
    change G.adj (p v) (p x)
    rw [hv]
    exact hz (p x) (List.mem_map.mpr ⟨x, hx, rfl⟩)⟩

def project {n m h : Nat} (hm : 0 < m) (hh : h ≤ n)
    (i : Fin n) : Sum (Fin m) (Fin h) :=
  if hi : i.val < n - h then
    .inl ⟨i.val % m, Nat.mod_lt _ hm⟩
  else
    .inr ⟨i.val - (n-h), by have := i.isLt; omega⟩

theorem project_onto {n m h : Nat} (hm : 0 < m) (hh : h ≤ n)
    (hn : m ≤ n-h) : ∀ y, ∃ i, project hm hh i = y := by
  intro y
  cases y with
  | inl x =>
    refine ⟨⟨x.val, by have := x.isLt; omega⟩, ?_⟩
    have hx : x.val < n-h := by have := x.isLt; omega
    unfold project
    rw [dif_pos hx]
    congr 1
    exact Fin.ext (Nat.mod_eq_of_lt x.isLt)
  | inr x =>
    let i : Fin n := ⟨n-h+x.val, by have := x.isLt; omega⟩
    refine ⟨i, ?_⟩
    have hx : ¬ i.val < n-h := by change ¬ n-h+x.val < n-h; omega
    unfold project
    rw [dif_neg hx]
    congr 1
    exact Fin.ext (by change n-h+x.val-(n-h) = x.val; omega)

theorem capped_pullback {n m h a T : Nat}
    (hm : 0 < m) (hh : h ≤ n) (cap : n-h ≤ m*T)
    (H : Graph (Sum (Fin m) (Fin h)))
    (rank : ∀ z, ∃ f : {x : Fin m // H.adj z (.inl x)} → Fin a, Injective f) :
    DegreeAtMost (pullback H (project hm hh)) (a*T+h) := by
  intro z
  obtain ⟨f, hf⟩ := rank (project hm hh z)
  classical
  let core (x : {x // (pullback H (project hm hh)).adj z x})
      (hx : x.val.val < n-h) : {i : Fin m // H.adj (project hm hh z) (.inl i)} :=
    ⟨⟨x.val.val % m, Nat.mod_lt _ hm⟩, by
      have ha := x.property
      change H.adj (project hm hh z) (project hm hh x.val) at ha
      unfold project at ha
      simpa only [dif_pos hx] using ha⟩
  let b (x : {x // (pullback H (project hm hh)).adj z x})
      (hx : x.val.val < n-h) : Nat := (f (core x hx)).val + a*(x.val.val/m)
  have hb (x) (hx : x.val.val < n-h) : b x hx < a*T := by
    have hq : x.val.val / m < T := Nat.div_lt_of_lt_mul (Nat.lt_of_lt_of_le hx cap)
    have hr := (f (core x hx)).isLt
    have hmul := Nat.mul_le_mul_left a (show x.val.val/m+1 ≤ T by omega)
    rw [Nat.mul_add, Nat.mul_one] at hmul
    dsimp [b]
    omega
  let enc (x : {x // (pullback H (project hm hh)).adj z x}) : Fin (a*T+h) :=
    if hx : x.val.val < n-h then ⟨b x hx, by have := hb x hx; omega⟩
    else ⟨a*T+(x.val.val-(n-h)), by have := x.val.isLt; omega⟩
  refine ⟨enc, ?_⟩
  intro x y he
  have he' := congrArg Fin.val he
  apply Subtype.ext
  apply Fin.ext
  unfold enc at he'
  by_cases hx : x.val.val < n-h <;> by_cases hy : y.val.val < n-h
  · simp only [dif_pos hx, dif_pos hy] at he'
    change b x hx = b y hy at he'
    have hm' := congrArg (fun j : Nat => j % a) he'
    change ((f (core x hx)).val + a*(x.val.val/m)) % a =
      ((f (core y hy)).val + a*(y.val.val/m)) % a at hm'
    rw [Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt (f (core x hx)).isLt,
      Nat.mod_eq_of_lt (f (core y hy)).isLt] at hm'
    have hc := hf (Fin.ext hm')
    have hr : x.val.val % m = y.val.val % m :=
      congrArg (fun t => t.val.val) hc
    have hpos : 0 < a := Nat.zero_lt_of_lt (f (core x hx)).isLt
    dsimp [b] at he'
    have hq' : a * (x.val.val/m) = a * (y.val.val/m) := by omega
    have hq := Nat.mul_left_cancel hpos hq'
    calc
      x.val.val = m*(x.val.val/m) + x.val.val % m := (Nat.div_add_mod _ _).symm
      _ = m*(y.val.val/m) + y.val.val % m := by rw [hq, hr]
      _ = y.val.val := Nat.div_add_mod _ _
  · simp only [dif_pos hx, dif_neg hy] at he'
    have := hb x hx
    omega
  · simp only [dif_neg hx, dif_pos hy] at he'
    have := hb y hy
    omega
  · simp only [dif_neg hx, dif_neg hy] at he'
    omega


def RamseyInput : Prop :=
  ∀ q : Nat, ∃ m a : Nat, q*a < m ∧ ∃ F : Graph (Fin m), SmallIndependent F a

def HostInput : Prop :=
  ∀ (m : Nat) (F : Graph (Fin m)) (r : Nat),
    ∃ h : Nat, ∃ H : Graph (Sum (Fin m) (Fin h)),
      Common H r ∧ ∀ x y, H.adj (.inl x) (.inl y) ↔ F.adj x y

/-- At every large enough order, maximum degree is less than n/q
in the real-valued sense (q*b < n). All quantifiers over input
theorems are explicit. -/
theorem sparse_at_every_large_order (seed : RamseyInput) (host : HostInput)
    (r q : Nat) : ∃ n₀, ∀ n ≥ n₀, ∃ G : Graph (Fin n),
      Common G r ∧ ∃ b, DegreeAtMost G b ∧ q*b < n := by
  obtain ⟨m, a, hma, F, hF⟩ := seed q
  obtain ⟨h, H, hc, hInd⟩ := host m F r
  have hm : 0 < m := by omega
  have rank (z) :
      ∃ f : {x : Fin m // H.adj z (.inl x)} → Fin a, Injective f := by
    apply hF
    intro x y hx hy ha
    exact H.triangleFree hx hy ((hInd x y).mpr ha)
  let Q := q*(a+h)+1
  refine ⟨h + Q*m, ?_⟩
  intro n hn
  have hh : h ≤ n := by omega
  let L := (n-h)/m
  have hQL : Q ≤ L := (Nat.le_div_iff_mul_le hm).mpr (by omega)
  have hnm : m ≤ n-h := by
    have hQ : 1 ≤ Q := by dsimp [Q]; omega
    have hmono := Nat.mul_le_mul_right m hQ
    rw [Nat.one_mul] at hmono
    omega
  have hcap : n-h ≤ m*(L+1) := by
    have he := Nat.div_add_mod (n-h) m
    have hs := Nat.mod_lt (n-h) hm
    rw [Nat.mul_add, Nat.mul_one]
    dsimp [L]
    omega
  refine ⟨pullback H (project hm hh), common_pullback H _ (project_onto hm hh hnm) hc,
    a*(L+1)+h, capped_pullback hm hh hcap H rank, ?_⟩
  have hle : (q*a+1)*L ≤ m*L := Nat.mul_le_mul_right L (by omega)
  rw [Nat.add_mul, Nat.one_mul] at hle
  have he : m*L ≤ n-h := by
    have := Nat.div_add_mod (n-h) m
    dsimp [L]
    omega
  have hsmall : q*(a+h) < L := by dsimp [Q] at hQL; omega
  rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_add, Nat.mul_one]
  rw [Nat.mul_add] at hsmall
  omega

#print axioms common_pullback
#print axioms capped_pullback
#print axioms sparse_at_every_large_order

end ErdosFajtlowicz
