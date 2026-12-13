/-
Bermond maximum-degree-four case: local certificate arithmetic.
Credit: sparklesviii.
This file does not formalize the certificate checker or full theorem.
-/
import Std

namespace Bermond.Certificate

def edgeHigh (prefixSize lowSize rank : Nat) : Nat := lowSize + prefixSize + rank
def sharedHigh (prefixSize lowSize rank : Nat) : Nat := lowSize + prefixSize - 1 + rank
def low (lowSize rank : Nat) : Nat := lowSize - 1 - rank

/-- Attaching a block by a bridge adds this edge difference. -/
theorem bridge_difference (n d p : Nat) :
    edgeHigh n d p - (d+p) = n := by
  unfold edgeHigh
  omega

/-- An edge inside the new block has the old rank sum plus a constant. -/
theorem edge_block_difference (n d h l : Nat) (hl : l < d) :
    edgeHigh n d h - low d l = n + 1 + (h+l) := by
  unfold edgeHigh low
  omega

/-- Identify the first new vertex with the old terminal. -/
theorem shared_terminal (n d : Nat) (hn : 0 < n) :
    sharedHigh n d 0 = d + (n-1) := by
  unfold sharedHigh
  omega

theorem shared_block_difference (n d h l : Nat) (hn : 0 < n) (hl : l < d) :
    sharedHigh n d h - low d l = n + (h+l) := by
  unfold sharedHigh low
  omega

/-- Relabeling every vertex by its complement preserves edge differences. -/
theorem complement_difference (k u v : Nat) (uv : v ≤ u) (uk : u ≤ k) :
    (k-v)-(k-u) = u-v := by omega

def pathCondition (port len : Nat) : Prop :=
  len = 0 ∨ (2*port+1 ≤ len ∧ (port=0 ∨ len ≠ 4*port+1))

/-- The arithmetic condition used to end each bare-gap check. -/
theorem gap_saturation (port left right gap : Nat)
    (h : left + right + 4*port+2 ≤ gap) :
    pathCondition port (gap-left-right) := by
  right
  constructor
  · omega
  · right
    omega

end Bermond.Certificate
