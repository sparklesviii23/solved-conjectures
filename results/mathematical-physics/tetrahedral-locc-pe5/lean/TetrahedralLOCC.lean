import Mathlib

/-!
# Exact integer certificate for the tetrahedral LOCC protocol

If T, X, Y below are the integer vectors, their unit Bloch normalizations
are T/√3, X/(2√2), Y/(2√6). The initial Bob Bloch vectors are T/√6.

This file checks the finite geometric identities used in the handwritten proof.
It does not model quantum instruments, complex POVM composition, or the
separable upper bound. No native_decide or externally supplied certificates.
-/

namespace TetrahedralLOCC

structure Vec where
  a : ℤ
  b : ℤ
  c : ℤ
  deriving DecidableEq

def zero : Vec := ⟨0, 0, 0⟩

def add (x y : Vec) : Vec := ⟨x.a + y.a, x.b + y.b, x.c + y.c⟩

def scale (s : ℤ) (x : Vec) : Vec := ⟨s * x.a, s * x.b, s * x.c⟩

def dot (x y : Vec) : ℤ := x.a * y.a + x.b * y.b + x.c * y.c

def cross (x y : Vec) : Vec :=
  ⟨x.b*y.c-x.c*y.b, x.c*y.a-x.a*y.c, x.a*y.b-x.b*y.a⟩

def tet : Fin 4 → Vec
  | 0 => ⟨1, 1, 1⟩
  | 1 => ⟨1, -1, -1⟩
  | 2 => ⟨-1, 1, -1⟩
  | _ => ⟨-1, -1, 1⟩

def sumFour (f : Fin 4 → Vec) : Vec :=
  add (add (f 0) (f 1)) (add (f 2) (f 3))

def alice (i j : Fin 4) : Vec := cross (tet j) (tet i)

def bob (i j k : Fin 4) : Vec := scale (-1) (cross (tet k) (alice i j))

theorem initialBalance : sumFour tet = zero := by decide

theorem axisNorm (i : Fin 4) : dot (tet i) (tet i) = 3 := by
  fin_cases i <;> decide

theorem axesDot (i j : Fin 4) : i ≠ j → dot (tet i) (tet j) = -1 := by
  fin_cases i <;> fin_cases j <;> decide

theorem aliceDiagonal (i : Fin 4) : alice i i = zero := by
  fin_cases i <;> decide

theorem aliceBalance (i : Fin 4) : sumFour (alice i) = zero := by
  fin_cases i <;> decide

theorem aliceNorm (i j : Fin 4) : i ≠ j → dot (alice i j) (alice i j) = 8 := by
  fin_cases i <;> fin_cases j <;> decide

theorem bobNorm (i j k : Fin 4) :
    i ≠ j → (k = i ∨ k = j) → dot (bob i j k) (bob i j k) = 24 := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;> decide

theorem bobMix (i j : Fin 4) :
    i ≠ j → add (bob i j i) (scale 3 (bob i j j)) = scale 8 (tet i) := by
  fin_cases i <;> fin_cases j <;> decide

theorem aliceAxisOrthogonal (i j k : Fin 4) :
    (k = i ∨ k = j) → dot (tet k) (alice i j) = 0 := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;> decide

theorem aliceBobOrthogonal (i j k : Fin 4) :
    dot (alice i j) (bob i j k) = 0 := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;> decide

theorem chosenCrossDot (i j k : Fin 4) :
    i ≠ j → (k = i ∨ k = j) →
    dot (cross (tet k) (alice i j)) (bob i j k) = -24 := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;> decide

#print axioms initialBalance
#print axioms aliceBalance
#print axioms bobMix
#print axioms chosenCrossDot

end TetrahedralLOCC
