import Std

/-! Exact fair-traversal minimum for the triangle expansion of the Petersen graph. -/
namespace FairPetersen

abbrev Edge := Nat × Nat
abbrev Path := List Nat

/-- The ten two-subsets of the five-symbol alphabet in lexicographic order. -/
def pairs : List Edge :=
  [(0,1),(0,2),(0,3),(0,4),(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)]

def disjoint (a b : Edge) : Bool :=
  a.1 != b.1 && a.1 != b.2 && a.2 != b.1 && a.2 != b.2

/-- Port uv is encoded by the natural number 10*u+v. -/
def ports : List Nat :=
  (List.range 100).filter fun w =>
    disjoint (pairs[w / 10]?.getD (0,0)) (pairs[w % 10]?.getD (0,0))

def reversePort (w : Nat) : Nat := (w % 10) * 10 + w / 10

def edge (u v : Nat) : Edge := (min u v, max u v)

/-- One edge for each unordered adjacent pair, with adjacency internal to a
    triangle or along a reversal matching. -/
def edges : List Edge :=
  ports.flatMap fun u =>
    (ports.filter fun v => u < v && (u / 10 == v / 10 || reversePort u == v)).map
      fun v => (u,v)

def pathEdges : Path → List Edge
  | [] => []
  | [_] => []
  | u :: v :: vs => edge u v :: pathEdges (v :: vs)

def Hamiltonian (p : Path) : Prop :=
  p.length = ports.length ∧ p.Nodup ∧
    (∀ v ∈ p, v ∈ ports) ∧ (∀ v ∈ ports, v ∈ p) ∧
    (∀ e ∈ pathEdges p, e ∈ edges)

instance (p : Path) : Decidable (Hamiltonian p) := by
  unfold Hamiltonian
  infer_instance

def p9 : Path :=
  [7,8,9,90,91,94,49,42,43,34,35,37,73,70,76,67,61,62,26,24,28,82,80,85,58,53,51,15,16,19]
def p10 : Path :=
  [7,8,9,90,91,94,49,42,43,34,35,37,73,70,76,67,61,16,19,15,51,53,58,85,80,82,28,24,26,62]

def permuteVertex (σ : List Nat) (i : Nat) : Nat :=
  let a := pairs[i]?.getD (0,0)
  let u := σ[a.1]?.getD 0
  let v := σ[a.2]?.getD 0
  pairs.idxOf (edge u v)

def permutePort (σ : List Nat) (w : Nat) : Nat :=
  10 * permuteVertex σ (w / 10) + permuteVertex σ (w % 10)

def seedPaths : List Path :=
  ([[4,1,2,3,0],[4,2,1,3,0],[4,3,1,0,2]].map
    fun s => p9.map (permutePort s)) ++
  ([[4,0,1,2,3],[4,3,2,0,1],[4,0,2,1,3],[4,0,2,3,1],[4,0,3,2,1],[4,2,0,1,3]].map
    fun s => p10.map (permutePort s))

def certificate : List Path :=
  seedPaths.flatMap fun p =>
    (List.range 5).map fun i =>
      p.map (permutePort ((List.range 5).map fun j => (j+i) % 5))

def uses (ps : List Path) : List Edge := ps.flatMap pathEdges

def Fair (ps : List Path) (c : Nat) : Prop :=
  (∀ p ∈ ps, Hamiltonian p) ∧ (∀ e ∈ edges, (uses ps).count e = c)

instance (ps : List Path) (c : Nat) : Decidable (Fair ps c) := by
  unfold Fair
  infer_instance

theorem port_count : ports.length = 30 := by decide
theorem edge_count : edges.length = 45 := by decide
theorem edges_nodup : edges.Nodup := by decide
theorem certificate_length : certificate.length = 45 := by
  simp [certificate, seedPaths, List.length_flatMap, List.length_map, List.length_range]

-- Expanded literals make kernel evaluation faster. The rfl proofs below ensure
-- they agree exactly with the definitions, not with an external trust oracle.
private def portTable : List Nat := [7, 8, 9, 15, 16, 19, 24, 26, 28, 34, 35, 37, 42, 43, 49, 51, 53, 58, 61, 62, 67, 70, 73, 76, 80, 82, 85, 90, 91, 94]
private def edgeTable : List Edge := [(7, 8), (7, 9), (7, 70), (8, 9), (8, 80), (9, 90), (15, 16), (15, 19), (15, 51), (16, 19), (16, 61), (19, 91), (24, 26), (24, 28), (24, 42), (26, 28), (26, 62), (28, 82), (34, 35), (34, 37), (34, 43), (35, 37), (35, 53), (37, 73), (42, 43), (42, 49), (43, 49), (49, 94), (51, 53), (51, 58), (53, 58), (58, 85), (61, 62), (61, 67), (62, 67), (67, 76), (70, 73), (70, 76), (73, 76), (80, 82), (80, 85), (82, 85), (90, 91), (90, 94), (91, 94)]
private def routeTable : List Path := [
  [67, 61, 62, 26, 28, 24, 42, 49, 43, 34, 35, 37, 73, 76, 70, 7, 8, 9, 90, 94, 91, 19, 16, 15, 51, 53, 58, 85, 80, 82],
  [19, 15, 16, 61, 62, 67, 76, 73, 70, 7, 8, 9, 90, 91, 94, 49, 42, 43, 34, 37, 35, 53, 51, 58, 85, 80, 82, 28, 24, 26],
  [53, 58, 51, 15, 16, 19, 91, 90, 94, 49, 42, 43, 34, 35, 37, 73, 76, 70, 7, 9, 8, 80, 85, 82, 28, 24, 26, 62, 67, 61],
  [80, 82, 85, 58, 51, 53, 35, 34, 37, 73, 76, 70, 7, 8, 9, 90, 91, 94, 49, 43, 42, 24, 28, 26, 62, 67, 61, 16, 19, 15],
  [24, 26, 28, 82, 85, 80, 8, 7, 9, 90, 91, 94, 49, 42, 43, 34, 35, 37, 73, 70, 76, 67, 62, 61, 16, 19, 15, 51, 53, 58],
  [85, 80, 82, 28, 26, 24, 42, 49, 43, 34, 37, 35, 53, 58, 51, 15, 16, 19, 91, 94, 90, 9, 8, 7, 70, 73, 76, 67, 61, 62],
  [28, 24, 26, 62, 61, 67, 76, 73, 70, 7, 9, 8, 80, 82, 85, 58, 51, 53, 35, 37, 34, 43, 42, 49, 94, 90, 91, 19, 15, 16],
  [62, 67, 61, 16, 15, 19, 91, 90, 94, 49, 43, 42, 24, 26, 28, 82, 85, 80, 8, 9, 7, 70, 76, 73, 37, 34, 35, 53, 58, 51],
  [16, 19, 15, 51, 58, 53, 35, 34, 37, 73, 70, 76, 67, 61, 62, 26, 28, 24, 42, 43, 49, 94, 91, 90, 9, 7, 8, 80, 82, 85],
  [51, 53, 58, 85, 82, 80, 8, 7, 9, 90, 94, 91, 19, 15, 16, 61, 62, 67, 76, 70, 73, 37, 35, 34, 43, 49, 42, 24, 26, 28],
  [90, 94, 91, 19, 16, 15, 51, 53, 58, 85, 82, 80, 8, 9, 7, 70, 76, 73, 37, 35, 34, 43, 49, 42, 24, 28, 26, 62, 67, 61],
  [34, 37, 35, 53, 51, 58, 85, 80, 82, 28, 26, 24, 42, 43, 49, 94, 91, 90, 9, 8, 7, 70, 73, 76, 67, 62, 61, 16, 19, 15],
  [7, 9, 8, 80, 85, 82, 28, 24, 26, 62, 61, 67, 76, 70, 73, 37, 35, 34, 43, 42, 49, 94, 90, 91, 19, 16, 15, 51, 53, 58],
  [49, 43, 42, 24, 28, 26, 62, 67, 61, 16, 15, 19, 91, 94, 90, 9, 8, 7, 70, 76, 73, 37, 34, 35, 53, 51, 58, 85, 80, 82],
  [73, 70, 76, 67, 62, 61, 16, 19, 15, 51, 58, 53, 35, 37, 34, 43, 42, 49, 94, 91, 90, 9, 7, 8, 80, 85, 82, 28, 24, 26],
  [34, 35, 37, 73, 76, 70, 7, 8, 9, 90, 91, 94, 49, 43, 42, 24, 26, 62, 67, 61, 16, 19, 15, 51, 53, 58, 85, 80, 82, 28],
  [7, 8, 9, 90, 91, 94, 49, 42, 43, 34, 35, 37, 73, 70, 76, 67, 61, 16, 19, 15, 51, 53, 58, 85, 80, 82, 28, 24, 26, 62],
  [49, 42, 43, 34, 35, 37, 73, 76, 70, 7, 8, 9, 90, 94, 91, 19, 15, 51, 53, 58, 85, 80, 82, 28, 24, 26, 62, 67, 61, 16],
  [73, 76, 70, 7, 8, 9, 90, 91, 94, 49, 42, 43, 34, 37, 35, 53, 58, 85, 80, 82, 28, 24, 26, 62, 67, 61, 16, 19, 15, 51],
  [90, 91, 94, 49, 42, 43, 34, 35, 37, 73, 76, 70, 7, 9, 8, 80, 82, 28, 24, 26, 62, 67, 61, 16, 19, 15, 51, 53, 58, 85],
  [91, 94, 90, 9, 8, 7, 70, 73, 76, 67, 62, 61, 16, 19, 15, 51, 58, 85, 80, 82, 28, 26, 24, 42, 49, 43, 34, 37, 35, 53],
  [35, 37, 34, 43, 42, 49, 94, 90, 91, 19, 16, 15, 51, 53, 58, 85, 82, 28, 24, 26, 62, 61, 67, 76, 73, 70, 7, 9, 8, 80],
  [8, 9, 7, 70, 76, 73, 37, 34, 35, 53, 51, 58, 85, 80, 82, 28, 26, 62, 67, 61, 16, 15, 19, 91, 90, 94, 49, 43, 42, 24],
  [42, 43, 49, 94, 91, 90, 9, 7, 8, 80, 85, 82, 28, 24, 26, 62, 61, 16, 19, 15, 51, 58, 53, 35, 34, 37, 73, 70, 76, 67],
  [76, 70, 73, 37, 35, 34, 43, 49, 42, 24, 28, 26, 62, 67, 61, 16, 15, 51, 53, 58, 85, 82, 80, 8, 7, 9, 90, 94, 91, 19],
  [34, 37, 35, 53, 58, 51, 15, 16, 19, 91, 90, 94, 49, 43, 42, 24, 28, 82, 85, 80, 8, 9, 7, 70, 73, 76, 67, 61, 62, 26],
  [7, 9, 8, 80, 82, 85, 58, 51, 53, 35, 34, 37, 73, 70, 76, 67, 62, 26, 28, 24, 42, 43, 49, 94, 90, 91, 19, 15, 16, 61],
  [49, 43, 42, 24, 26, 28, 82, 85, 80, 8, 7, 9, 90, 94, 91, 19, 16, 61, 62, 67, 76, 70, 73, 37, 34, 35, 53, 58, 51, 15],
  [73, 70, 76, 67, 61, 62, 26, 28, 24, 42, 49, 43, 34, 37, 35, 53, 51, 15, 16, 19, 91, 94, 90, 9, 7, 8, 80, 82, 85, 58],
  [90, 94, 91, 19, 15, 16, 61, 62, 67, 76, 73, 70, 7, 9, 8, 80, 85, 58, 51, 53, 35, 37, 34, 43, 49, 42, 24, 26, 28, 82],
  [37, 34, 35, 53, 58, 51, 15, 19, 16, 61, 62, 67, 76, 73, 70, 7, 8, 80, 85, 82, 28, 26, 24, 42, 43, 49, 94, 91, 90, 9],
  [9, 7, 8, 80, 82, 85, 58, 53, 51, 15, 16, 19, 91, 90, 94, 49, 42, 24, 28, 26, 62, 61, 67, 76, 70, 73, 37, 35, 34, 43],
  [43, 49, 42, 24, 26, 28, 82, 80, 85, 58, 51, 53, 35, 34, 37, 73, 76, 67, 62, 61, 16, 15, 19, 91, 94, 90, 9, 8, 7, 70],
  [70, 73, 76, 67, 61, 62, 26, 24, 28, 82, 85, 80, 8, 7, 9, 90, 91, 19, 16, 15, 51, 58, 53, 35, 37, 34, 43, 42, 49, 94],
  [94, 90, 91, 19, 15, 16, 61, 67, 62, 26, 28, 24, 42, 49, 43, 34, 35, 53, 51, 58, 85, 82, 80, 8, 9, 7, 70, 76, 73, 37],
  [37, 35, 34, 43, 49, 42, 24, 28, 26, 62, 61, 67, 76, 73, 70, 7, 9, 90, 94, 91, 19, 16, 15, 51, 53, 58, 85, 82, 80, 8],
  [9, 8, 7, 70, 73, 76, 67, 62, 61, 16, 15, 19, 91, 90, 94, 49, 43, 34, 37, 35, 53, 51, 58, 85, 80, 82, 28, 26, 24, 42],
  [43, 42, 49, 94, 90, 91, 19, 16, 15, 51, 58, 53, 35, 34, 37, 73, 70, 7, 9, 8, 80, 85, 82, 28, 24, 26, 62, 61, 67, 76],
  [70, 76, 73, 37, 34, 35, 53, 51, 58, 85, 82, 80, 8, 7, 9, 90, 94, 49, 43, 42, 24, 28, 26, 62, 67, 61, 16, 15, 19, 91],
  [94, 91, 90, 9, 7, 8, 80, 85, 82, 28, 26, 24, 42, 49, 43, 34, 37, 73, 70, 76, 67, 62, 61, 16, 19, 15, 51, 58, 53, 35],
  [80, 82, 85, 58, 53, 51, 15, 16, 19, 91, 94, 90, 9, 8, 7, 70, 73, 37, 35, 34, 43, 49, 42, 24, 28, 26, 62, 61, 67, 76],
  [24, 26, 28, 82, 80, 85, 58, 51, 53, 35, 37, 34, 43, 42, 49, 94, 90, 9, 8, 7, 70, 73, 76, 67, 62, 61, 16, 15, 19, 91],
  [67, 61, 62, 26, 24, 28, 82, 85, 80, 8, 9, 7, 70, 76, 73, 37, 34, 43, 42, 49, 94, 90, 91, 19, 16, 15, 51, 58, 53, 35],
  [19, 15, 16, 61, 67, 62, 26, 28, 24, 42, 43, 49, 94, 91, 90, 9, 7, 70, 76, 73, 37, 34, 35, 53, 51, 58, 85, 82, 80, 8],
  [53, 58, 51, 15, 19, 16, 61, 62, 67, 76, 70, 73, 37, 35, 34, 43, 49, 94, 91, 90, 9, 7, 8, 80, 85, 82, 28, 26, 24, 42]]
theorem ports_eq_table : ports = portTable := rfl
theorem edges_eq_table : edges = edgeTable := rfl
set_option maxRecDepth 10000 in
theorem certificate_eq_table : certificate = routeTable := rfl

private def unique [BEq α] : List α → Bool
  | [] => true
  | a :: as => !as.contains a && unique as

private theorem unique_correct [BEq α] [LawfulBEq α] (l : List α) :
    unique l = true ↔ l.Nodup := by
  induction l with
  | nil => simp [unique]
  | cons a l ih =>
    simp only [unique, Bool.and_eq_true, ih, List.nodup_cons]
    have h : (!l.contains a) = true ↔ ¬ a ∈ l := by
      rw [← List.contains_iff_mem]
      cases l.contains a <;> decide
    rw [h]

private def hCheck (ps : List Nat) (es : List Edge) (p : Path) : Bool :=
  p.length == ps.length && unique p && p.all ps.contains && ps.all p.contains &&
  (pathEdges p).all es.contains

private theorem hCheck_correct (p : Path) :
    hCheck ports edges p = true ↔ Hamiltonian p := by
  simp only [hCheck, Hamiltonian, Bool.and_eq_true, beq_iff_eq,
    unique_correct, List.all_eq_true, List.contains_iff_mem, and_assoc]

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
private theorem routesCheck : routeTable.all (hCheck portTable edgeTable) = true := by decide +kernel

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
private theorem usesCheck : edgeTable.all (fun e => (uses routeTable).count e == 29) = true := by decide +kernel

theorem certificate_fair : Fair certificate 29 := by
  constructor
  · intro p hp
    apply (hCheck_correct p).mp
    rw [ports_eq_table, edges_eq_table]
    exact List.all_eq_true.mp routesCheck p (certificate_eq_table ▸ hp)
  · intro e he
    rw [certificate_eq_table]
    exact beq_iff_eq.mp (List.all_eq_true.mp usesCheck e (edges_eq_table ▸ he))

/-- Each representative is canonicalized against reversal by list order. -/
def normalize (p : Path) : Path := if p < p.reverse then p else p.reverse

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
private theorem distinctCheck : unique (routeTable.map normalize) = true := by decide +kernel

theorem certificate_distinct : (certificate.map normalize).Nodup := by
  rw [certificate_eq_table]
  exact (unique_correct _).mp distinctCheck

theorem pathEdges_length (p : Path) :
    (pathEdges p).length = p.length - 1 := by
  match p with
  | [] => rfl
  | [_] => rfl
  | u :: v :: vs =>
    change (pathEdges (v :: vs)).length + 1 = (u :: v :: vs).length - 1
    rw [pathEdges_length (v :: vs)]
    simp

theorem uses_length (ps : List Path) (hp : ∀ p ∈ ps, Hamiltonian p) :
    (uses ps).length = 29 * ps.length := by
  induction ps with
  | nil => rfl
  | cons p ps ih =>
    have htail : ∀ q ∈ ps, Hamiltonian q := fun q hq => hp q (by simp [hq])
    have hlen := (hp p (by simp)).1
    rw [port_count] at hlen
    change (pathEdges p ++ uses ps).length = 29 * (p :: ps).length
    rw [List.length_append, pathEdges_length, hlen, ih htail, List.length_cons]
    omega

/-- Push the list membership check through all path edge lists. -/
theorem uses_valid (ps : List Path) (hp : ∀ p ∈ ps, Hamiltonian p) :
    ∀ e ∈ uses ps, e ∈ edges := by
  intro e he
  obtain ⟨p, hp', he'⟩ := List.mem_flatMap.mp he
  exact (hp p hp').2.2.2.2 e he'

theorem sum_add_maps {α : Type} (xs : List α) (f g : α → Nat) :
    (xs.map (fun x => f x + g x)).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega

theorem sum_constant {α : Type} (xs : List α) (c : Nat) :
    (xs.map (fun _ => c)).sum = xs.length * c := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp [ih, Nat.add_mul, Nat.add_comm]

theorem sum_indicator {α : Type} [DecidableEq α] {xs : List α} {a : α}
    (hn : xs.Nodup) (hm : a ∈ xs) :
    (xs.map (fun x => if a = x then 1 else 0)).sum = 1 := by
  induction xs with
  | nil => simp at hm
  | cons x xs ih =>
    have hd := List.nodup_cons.mp hn
    by_cases h : a = x
    · subst x
      have hz : ∀ y ∈ xs, (if a = y then 1 else 0) = 0 := by
        intro y hy
        apply if_neg
        intro eq
        exact hd.1 (eq ▸ hy)
      simp [List.map_congr_left hz, sum_constant]
    · have hm' : a ∈ xs := by simpa [h] using hm
      simp [h, ih hd.2 hm']

theorem sum_counts (xs es : List Edge) (hn : es.Nodup)
    (hm : ∀ x ∈ xs, x ∈ es) :
    (es.map (fun e => xs.count e)).sum = xs.length := by
  induction xs with
  | nil => simp [sum_constant]
  | cons x xs ih =>
    have hx : x ∈ es := hm x (by simp)
    have htail : ∀ a ∈ xs, a ∈ es := fun a ha => hm a (by simp [ha])
    have hs : ∀ e, (x :: xs).count e = (if x = e then 1 else 0) + xs.count e := by
      intro e
      by_cases he : x = e <;> simp [he, List.count_cons, Nat.add_comm]
    simp only [hs, sum_add_maps, sum_indicator hn hx, ih htail, List.length_cons, Nat.add_comm]

/-- The universal counting equation, allowing repetitions. -/
theorem uses_equation (ps : List Path) (c : Nat) (hf : Fair ps c) :
    29 * ps.length = 45 * c := by
  have hsum := sum_counts (uses ps) edges edges_nodup (uses_valid ps hf.1)
  rw [uses_length ps hf.1] at hsum
  have hmap : edges.map (fun e => (uses ps).count e) = edges.map (fun _ => c) :=
    List.map_congr_left hf.2
  rw [hmap, sum_constant, edge_count] at hsum
  exact hsum.symm

theorem fair_length_multiple (ps : List Path) (c : Nat) (hf : Fair ps c) :
    45 ∣ ps.length := by
  have h := uses_equation ps c hf
  omega

theorem lower_bound (ps : List Path) (c : Nat) (hf : Fair ps c) (hne : ps ≠ []) :
    45 ≤ ps.length := by
  obtain ⟨k, hk⟩ := fair_length_multiple ps c hf
  have hn : 0 < ps.length := List.length_pos_iff.mpr hne
  omega

theorem exact_minimum :
    (∃ ps : List Path, ps.length = 45 ∧ Fair ps 29 ∧ (ps.map normalize).Nodup) ∧
    (∀ (ps : List Path) (c : Nat), Fair ps c → ps ≠ [] → 45 ≤ ps.length) :=
  ⟨⟨certificate, certificate_length, certificate_fair, certificate_distinct⟩, lower_bound⟩

#print axioms certificate_fair
#print axioms certificate_distinct
#print axioms exact_minimum

end FairPetersen
