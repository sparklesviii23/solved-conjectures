import Std

namespace ColoringGap

variable {V : Type} (arc : V → V → Prop)

inductive Walk : V → V → Nat → Prop where
  | nil (x) : Walk x x 0
  | step {x y z n} : arc x y → Walk y z n → Walk x z (n+1)

theorem leastWitness (p : Nat → Prop) {n} (h : p n) :
    ∃ m, p m ∧ ∀ j, p j → m ≤ j := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases earlier : ∃ j, j < n ∧ p j
    · obtain ⟨j, hj, hp⟩ := earlier
      exact ih j hj hp
    · exact ⟨n, h, fun j hp => by
        have hn : ¬ j < n := fun hj => earlier ⟨j, hj, hp⟩
        omega⟩

noncomputable def distance (x y : V) : Nat := by
  classical
  exact if h : ∃ n, Walk arc x y n then
    Classical.choose (leastWitness _ h.choose_spec)
  else 0

theorem distanceSpec {x y : V} {n} (walk : Walk arc x y n) :
    Walk arc x y (distance arc x y) ∧ distance arc x y ≤ n := by
  classical
  have h : ∃ n, Walk arc x y n := ⟨n, walk⟩
  simp [distance, h]
  exact ⟨(Classical.choose_spec (leastWitness _ h.choose_spec)).1,
    (Classical.choose_spec (leastWitness _ h.choose_spec)).2 _ walk⟩

private theorem arcDistance {x y : V} (hne : x ≠ y) (h : arc x y) :
    distance arc x y = 1 := by
  have ⟨w, hb⟩ := distanceSpec arc (.step h (.nil y))
  cases hd : distance arc x y with
  | zero => rw [hd] at w; cases w; contradiction
  | succ n => omega

theorem twoStepDistance {x y z : V} (hne : x ≠ z) (missing : ¬arc x z)
    (xy : arc x y) (yz : arc y z) : distance arc x z = 2 := by
  have ⟨w, hb⟩ := distanceSpec arc (.step xy (.step yz (.nil z)))
  cases hd : distance arc x z with
  | zero => rw [hd] at w; cases w; contradiction
  | succ n =>
    cases n with
    | zero =>
      rw [hd] at w
      cases w with
      | step h tail => cases tail; contradiction
    | succ n => omega

private theorem subsetWeight {T : Type} (f : T → Nat) (xs ys : List T)
    (nd : xs.Nodup) (sub : xs ⊆ ys) : (xs.map f).sum ≤ (ys.map f).sum := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp nd
    have perm := List.perm_cons_erase (sub (by simp : x ∈ x :: xs))
    have hs : xs ⊆ ys.erase x := by
      intro a ha
      have hm := perm.mem_iff.mp (sub (List.mem_cons_of_mem _ ha))
      rcases List.mem_cons.mp hm with he | hr
      · exact False.elim (fresh (he ▸ ha))
      · exact hr
    have bound := ih _ tail hs
    rw [(perm.map f).sum_nat]
    simp only [List.map_cons, List.sum_cons]
    omega

-- Pass the enumeration of all ordered pairs as 'pairs', all arcs as 'edges',
-- and one distinct directed two-step nonedge from each copy as 'extra'.
theorem wienerLower (pairs edges extra : List (V × V))
    (covers : edges ++ extra ⊆ pairs)
    (en : edges.Nodup) (xn : extra.Nodup)
    (edgeOK : ∀ e ∈ edges, e.1 ≠ e.2 ∧ arc e.1 e.2)
    (extraOK : ∀ e ∈ extra, e.1 ≠ e.2 ∧ ¬arc e.1 e.2 ∧
        ∃ y, arc e.1 y ∧ arc y e.2) :
    edges.length + 2 * extra.length ≤
      (pairs.map (fun e => distance arc e.1 e.2)).sum := by
  let f (e : V × V) := distance arc e.1 e.2
  have nd : (edges ++ extra).Nodup := List.nodup_append.mpr
    ⟨en, xn, fun e he q hq eq => (extraOK q hq).2.1 (eq ▸ (edgeOK e he).2)⟩
  have bound := subsetWeight f _ _ nd covers
  have es : ∀ e ∈ edges, f e = 1 := fun e he =>
    arcDistance arc (edgeOK e he).1 (edgeOK e he).2
  have xs : ∀ e ∈ extra, f e = 2 := by
    intro e he
    obtain ⟨ne, miss, y, h, h'⟩ := extraOK e he
    exact twoStepDistance arc ne miss h h'
  rw [List.map_append, List.sum_append, List.map_eq_replicate_iff.mpr es,
    List.map_eq_replicate_iff.mpr xs] at bound
  have rep (n c : Nat) : (List.replicate n c).sum = c*n := by
    induction n with
    | zero => simp
    | succ n ih => simp [List.replicate_succ, ih, Nat.mul_succ, Nat.add_comm]
  simpa [rep, f] using bound

end ColoringGap
