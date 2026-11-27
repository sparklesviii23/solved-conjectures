import ColoringGap

namespace ColoringGap

-- The list stores every visited vertex after the starting vertex.
inductive SimplePath (D : V → V → Prop) : V → V → List V → Prop where
  | nil (x) : SimplePath D x x []
  | step {x u y tail} : D x u → x ∉ u :: tail → SimplePath D u y tail →
      SimplePath D x y (u :: tail)

namespace SimplePath

theorem verticesNodup {D : V → V → Prop} (p : SimplePath D x y tail) :
    (x :: tail).Nodup := by
  induction p with
  | nil => simp
  | step _ fresh _ ih => exact List.nodup_cons.mpr ⟨fresh,ih⟩

theorem toWalk {D : V → V → Prop} (p : SimplePath D x y tail) :
    Walk D x y tail.length := by
  induction p with
  | nil => exact .nil _
  | step h _ _ ih => exact .step h ih

theorem suffixAt {D : V → V → Prop} (p : SimplePath D u y tail) (mem : x ∈ tail) :
    ∃ rest, SimplePath D x y rest ∧ rest.length < tail.length := by
  induction p with
  | nil => simp at mem
  | step _ _ p ih =>
    rcases List.mem_cons.mp mem with rfl | hm
    · exact ⟨_, p, by simp⟩
    · obtain ⟨r,hr,lt⟩ := ih hm
      exact ⟨r,hr,by simp; omega⟩

end SimplePath

theorem eraseLoops {D : V → V → Prop} (w : Walk D x y n) :
    ∃ tail, SimplePath D x y tail ∧ tail.length ≤ n := by
  classical
  induction w with
  | nil => exact ⟨[], .nil _, Nat.le_refl 0⟩
  | @step x u y n edge _ ih =>
    obtain ⟨tail,p,bound⟩ := ih
    by_cases h : x ∈ u :: tail
    · rcases List.mem_cons.mp h with rfl | hm
      · exact ⟨tail,p,by omega⟩
      · obtain ⟨r,q,lt⟩ := p.suffixAt hm
        exact ⟨r,q,by omega⟩
    · exact ⟨_, .step edge h p, by simp; omega⟩

theorem distanceAsSimplePath (D : V → V → Prop) (x y : V) :
    ((¬∃ t, SimplePath D x y t) ∧ distance D x y = 0) ∨
    (∃ t, SimplePath D x y t ∧ distance D x y = t.length ∧
      ∀ s, SimplePath D x y s → t.length ≤ s.length) := by
  classical
  by_cases h : ∃ n, Walk D x y n
  · obtain ⟨t,p,le⟩ := eraseLoops (distanceSpec D h.choose_spec).1
    have eq := Nat.le_antisymm (distanceSpec D p.toWalk).2 le
    exact Or.inr ⟨t,p,eq,fun s q => eq ▸ (distanceSpec D q.toWalk).2⟩
  · exact Or.inl ⟨fun ⟨t,p⟩ => h ⟨_,p.toWalk⟩, by simp [distance,h]⟩

theorem inducedOrientation (hc : Proper (k := k) (M := M) c) : IsOrientation Adj (induced c) := by
  intro x y
  constructor
  · constructor
    · intro h
      have ne := hc x y h
      by_cases lt : c y < c x
      · exact Or.inl ⟨h,lt⟩
      · exact Or.inr ⟨adjSymm h, by omega⟩
    · rintro (h | h)
      · exact h.1
      · exact adjSymm h.1
  · rintro ⟨⟨_,lt⟩,⟨_,gt⟩⟩
    omega

theorem hasProperPalette (k M : Nat) (hk : 3 ≤ k) :
    ∃ c : Vertex k M → Fin k, Proper c := by
  refine ⟨fun x => Fin.castLE hk (threeColor x), ?_⟩
  intro x y edge eq
  exact threeProper x y edge (Fin.ext (congrArg (fun a : Fin k => a.val) eq))

-- The minimizing orientation is chosen once, before the coloring.
theorem attainedGap (k : Nat) (hk : 3 ≤ k) :
    ∃ D : Vertex k (copies k) → Vertex k (copies k) → Prop,
      IsOrientation Adj D ∧ (∀ E : Vertex k (copies k) → Vertex k (copies k) → Prop, IsOrientation Adj E → W D ≤ W E) ∧
      ∀ c : Vertex k (copies k) → Fin k, Proper c → W D < W (induced c) := by
  let P (n : Nat) := ∃ E : Vertex k (copies k) → Vertex k (copies k) → Prop,
    IsOrientation Adj E ∧ W E = n
  have seed : P (W (@forward k (copies k))) := ⟨forward, forwardOrientation, rfl⟩
  obtain ⟨_,⟨D,hD,rfl⟩,lower⟩ := leastWitness P seed
  exact ⟨D,hD,fun E hE => lower _ ⟨E,hE,rfl⟩,
    fun c hc => Nat.lt_of_le_of_lt (lower _ seed) (strictGap (by omega) c hc)⟩

end ColoringGap
