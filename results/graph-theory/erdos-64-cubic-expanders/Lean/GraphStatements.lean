import Lean

/-!
# Statement-only companion for the graph theorems

This file declares the ordinary and avoidance targets in terms of finite
simple labelled graphs. It intentionally does not declare any theorem or
postulate either target. It needs no Mathlib dependency.
-/

namespace EG64.GraphStatements

/-- A simple undirected graph on vertices `0,...,n-1`. -/
structure Graph (n : Nat) where
  adj : Fin n → Fin n → Bool
  symmetric : ∀ u v, adj u v = adj v u
  loopless : ∀ u, adj u u = false

/-- A finite vertex subset as its indicator function. -/
abbrev VertexSet (n : Nat) := Fin n → Bool

def vertices (n : Nat) : List (Fin n) :=
  (List.range n).pmap (fun a ha => ⟨a,ha⟩) (fun _ ha => List.mem_range.mp ha)

def setSize {n : Nat} (S : VertexSet n) : Nat :=
  ((vertices n).filter S).length

def degree {n : Nat} (G : Graph n) (u : Fin n) : Nat :=
  ((vertices n).filter (G.adj u)).length

def Cubic {n : Nat} (G : Graph n) : Prop := ∀ u, degree G u = 3

/-- Check adjacency between every pair of consecutive listed vertices. -/
def links {n : Nat} (G : Graph n) : List (Fin n) → Prop
  | [] => True
  | [_] => True
  | u :: v :: vs => G.adj u v = true ∧ links G (v :: vs)

/-- Every two undeleted vertices are joined by a walk containing no
deleted vertex. The length-zero walk is permitted for a single vertex. -/
def ConnectedOff {n : Nat} (G : Graph n) (deleted : VertexSet n) : Prop :=
  ∀ u v, deleted u = false → deleted v = false →
    ∃ xs : List (Fin n), xs.head? = some u ∧ xs.getLast? = some v ∧
      links G xs ∧ (∀ x ∈ xs, deleted x = false)

/-- The conventional order condition rules out vacuous small graphs. -/
def ThreeVertexConnected {n : Nat} (G : Graph n) : Prop :=
  4 ≤ n ∧ ∀ deleted : VertexSet n, setSize deleted < 3 → ConnectedOff G deleted

/-- Each crossing edge is counted exactly once, with its tail in S. -/
def boundarySize {n : Nat} (G : Graph n) (S : VertexSet n) : Nat :=
  ((vertices n).filter S).foldl
    (fun count u => count + (((vertices n).filter (fun v => !S v && G.adj u v)).length)) 0

/-- Edge expansion at least the fixed positive rational p/q. Using rational
thresholds is equivalent to using real thresholds for the all-thresholds
asymptotic theorem. No spectral implication is asserted in this file. -/
def EdgeExpansionAtLeast {n : Nat} (G : Graph n) (p q : Nat) : Prop :=
  0 < p ∧ 0 < q ∧
    ∀ S : VertexSet n, 0 < setSize S → 2 * setSize S ≤ n →
      p * setSize S ≤ q * boundarySize G S

/-- A simple dyadic cycle, represented without repeating its first vertex,
and missing all specified vertices. -/
def HasDyadicCycleAvoiding {n : Nat} (G : Graph n) (deleted : VertexSet n) : Prop :=
  ∃ (k : Nat) (xs : List (Fin n)) (start last : Fin n),
    2 ≤ k ∧ xs.length = 2^k ∧ xs.Nodup ∧
    xs.head? = some start ∧ xs.getLast? = some last ∧
    links G xs ∧ G.adj last start = true ∧ (∀ x ∈ xs, deleted x = false)

def HasDyadicCycle {n : Nat} (G : Graph n) : Prop :=
  HasDyadicCycleAvoiding G (fun _ => false)

/-- A function eventually bounded by a constant times a fixed power of
`1 + log₂ n`. This form also accommodates every fixed real log exponent
in the manuscript by taking a larger integer exponent and constant. -/
def PolylogBudget (budget : Nat → Nat) : Prop :=
  ∃ (C A N₀ : Nat), ∀ n : Nat, N₀ ≤ n → budget n ≤ C * (1 + Nat.log2 n)^A

/-- The conclusion of manuscript Theorem 1, as an unproved proposition. -/
def FixedExpansionTarget : Prop :=
  ∀ p q : Nat, 0 < p → 0 < q →
    ∃ N : Nat, ∀ n : Nat, N ≤ n → ∀ G : Graph n,
      Cubic G → ThreeVertexConnected G → EdgeExpansionAtLeast G p q →
      HasDyadicCycle G

/-- The conclusion of manuscript Theorem 2, as an unproved proposition. -/
def AvoidanceTarget : Prop :=
  ∀ (p q : Nat) (budget : Nat → Nat), 0 < p → 0 < q → PolylogBudget budget →
    ∃ N : Nat, ∀ n : Nat, N ≤ n → ∀ G : Graph n,
      Cubic G → ThreeVertexConnected G → EdgeExpansionAtLeast G p q →
      ∀ deleted : VertexSet n, setSize deleted ≤ budget n →
      HasDyadicCycleAvoiding G deleted

end EG64.GraphStatements
